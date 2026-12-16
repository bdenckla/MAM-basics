/* SPDX-License-Identifier: GPL-3.0-only */
#include "sds.h"
#include "sds_tables.h"
#include <setjmp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef yyjson_val V;
typedef struct Allocation { void *data; struct Allocation *next; } Allocation;
typedef struct Path { struct Path *parent; const char *key; size_t len, index; int is_index; } Path;
typedef struct { int *data; size_t n; } Points;
typedef struct { void **data; size_t n, capacity; } Vec;
typedef struct Fragment { Path *path; size_t offset; Points chars; struct Fragment *previous; } Fragment;
typedef struct { Path *path; size_t offset; } Address;
typedef struct { Address from, to; } Alias;
typedef struct { Address address; int mark; } Vote;
typedef struct { Address address; V *form; int seen; } Entry;
typedef struct { Points text; Path *path; } Piece;
typedef struct { const char *name; V *policy, *params; Path *path; } Template;
typedef struct {
    Allocation *allocations; jmp_buf jump; sds_status status; sds_error *error;
    yyjson_doc *tables; yyjson_mut_doc *output; Vec atoms, aliases, votes, entries;
} Context;

static V *get(const V *v, const char *key) { return yyjson_obj_get((V *)v,key); }
static int str(V *v) { return yyjson_is_str(v); }
static int eqs(V *v,const char *s) { return str(v) && yyjson_get_len(v)==strlen(s) && memcmp(yyjson_get_str(v),s,strlen(s))==0; }
static int letter(int c) { return c>=0x5d0 && c<=0x5ea; }
static int point(int c) { return c==0x5b0 || c==0x5bc; }
static int dependency(int c) { return (c>=0x5b0 && c<=0x5bd) || c==0x5c1 || c==0x5c2 || (c>=0x5c7 && c<=0x5c9) || c==0xfb1e; }
static int other(int c) { return (c>=0x591 && c<=0x5af) || (c>=0x5be && c<=0x5c0) || (c>=0x5c3 && c<=0x5c6) || c==0x34f || c==32 || c==126; }
static int silluq_mark(int c) { return (c>=0x591 && c<=0x5bd) || c==0x5bf || c==0x5c1 || c==0x5c2 || c==0x5c4 || c==0x5c5 || (c>=0x5c7 && c<=0x5c9) || c==0xfb1e; }
static int priority(int c) { return c==0x5c1 ? 0 : c==0x5c2 ? 1 : c==0x5bc || c==0x5c9 ? 2 : 3; }
static void fail(Context *c,sds_status status,const char *message,Path *p) {
    c->status=status;
    if (c->error) {
        snprintf(c->error->message,sizeof(c->error->message),"%s",message);
        if (p && !p->is_index) snprintf(c->error->path,sizeof(c->error->path),"field %.*s",(int)(p->len>400 ? 400 : p->len),p->key);
        else if (p) snprintf(c->error->path,sizeof(c->error->path),"array index %zu",p->index);
        else snprintf(c->error->path,sizeof(c->error->path),"row");
    }
    longjmp(c->jump,1);
}
static void need(Context *c,int ok,const char *message,Path *p) { if (!ok) fail(c,SDS_INPUT_ERROR,message,p); }
static void *alloc(Context *c,size_t n) {
    void *data=calloc(n ? n : 1,1); Allocation *a=(Allocation *)malloc(sizeof(*a));
    if (!data || !a) { free(data); free(a); fail(c,SDS_ALLOCATION_ERROR,"allocation failed",NULL); }
    a->data=data; a->next=c->allocations; c->allocations=a; return data;
}
static void push(Context *c,Vec *v,void *p) {
    if (v->n==v->capacity) {
        size_t capacity=v->capacity ? v->capacity*2 : 8;
        if (capacity>SIZE_MAX/sizeof(void *)) fail(c,SDS_ALLOCATION_ERROR,"size overflow",NULL);
        void **data=(void **)alloc(c,capacity*sizeof(void *));
        if (v->n) memcpy(data,v->data,v->n*sizeof(void *));
        v->data=data; v->capacity=capacity;
    }
    v->data[v->n++]=p;
}
static Path *path(Context *c,Path *parent,const char *key,size_t len,size_t index,int is_index) {
    Path *p=(Path *)alloc(c,sizeof(*p)); p->parent=parent; p->key=key; p->len=len; p->index=index; p->is_index=is_index; return p;
}
static Path *idx(Context *c,Path *p,size_t i) { return path(c,p,NULL,0,i,1); }
static Path *key(Context *c,Path *p,const char *k) { return path(c,p,k,strlen(k),0,0); }
static int same_path(Path *a,Path *b) {
    while (a && b) {
        if (a->is_index!=b->is_index || (a->is_index ? a->index!=b->index : a->len!=b->len || memcmp(a->key,b->key,a->len)!=0)) return 0;
        a=a->parent; b=b->parent;
    }
    return !a && !b;
}
static int same_address(Address a,Address b) { return a.offset==b.offset && same_path(a.path,b.path); }
static int position(V *v,size_t min) {
    if (!yyjson_is_num(v)) return 0;
    double n=yyjson_get_num(v);
    return n>=(double)min && n<=9007199254740991.0 && n==(double)(uint64_t)n;
}
static int contains(Points p,int c) { for (size_t i=0;i<p.n;i++) if (p.data[i]==c) return 1; return 0; }
static int same_points(Points a,Points b) { return a.n==b.n && (!a.n || memcmp(a.data,b.data,a.n*sizeof(int))==0); }
static Points points(Context *c,const char *s,size_t n) {
    Points p; p.data=(int *)alloc(c,(n+1)*sizeof(int)); p.n=0;
    size_t i=0;
    while (i<n) {
        unsigned char first=(unsigned char)s[i++]; int cp=first; size_t count=0;
        if (first>=0xf0) { cp=first&7; count=3; }
        else if (first>=0xe0) { cp=first&15; count=2; }
        else if (first>=0xc0) { cp=first&31; count=1; }
        else need(c,first<0x80,"invalid UTF-8",NULL);
        need(c,count<=n-i,"truncated UTF-8",NULL);
        for (size_t j=0;j<count;j++) { unsigned char b=(unsigned char)s[i++]; need(c,(b&0xc0)==0x80,"invalid UTF-8",NULL); cp=(cp<<6)|(b&63); }
        need(c,cp<=0x10ffff && !(cp>=0xd800 && cp<=0xdfff) && (count==0 || (count==1 ? cp>=0x80 : count==2 ? cp>=0x800 : cp>=0x10000)),"invalid UTF-8 scalar",NULL);
        p.data[p.n++]=cp;
    }
    return p;
}
static Points value_points(Context *c,V *v,Path *p) { need(c,str(v),"expected string",p); return points(c,yyjson_get_str(v),yyjson_get_len(v)); }
static Points literal(Context *c,const char *s) { return points(c,s,strlen(s)); }
static Points slice(Points p,size_t start,size_t end) { Points r; r.data=p.data+start; r.n=end-start; return r; }
static Points copy_points(Context *c,Points p) { Points r; r.n=p.n; r.data=(int *)alloc(c,(p.n+1)*sizeof(int)); if (p.n) memcpy(r.data,p.data,p.n*sizeof(int)); return r; }
static Points fold(Context *c,Points p) { p=copy_points(c,p); for (size_t i=0;i<p.n;i++) { if (p.data[i]==0x5c8) p.data[i]=0x5b0; if (p.data[i]==0x5c9) p.data[i]=0x5bc; } return p; }
static size_t end_cluster(Points p,size_t start) { size_t end=start+1; while (end<p.n && !letter(p.data[end])) end++; return end; }
static void characters(Context *c,Points p,Path *path_value) { for (size_t i=0;i<p.n;i++) need(c,letter(p.data[i]) || dependency(p.data[i]) || other(p.data[i]),"unclassified Scripture character",path_value); }
static Points reduce(Context *c,Points p,Path *where) {
    characters(c,p,where); Points r=copy_points(c,p); r.n=0;
    for (size_t i=0;i<p.n;i++) if (letter(p.data[i]) || dependency(p.data[i])) r.data[r.n++]=p.data[i];
    for (size_t start=0;start<r.n;) {
        size_t end=end_cluster(r,start);
        if (letter(r.data[start])) for (size_t i=start+2;i<end;i++) {
            int v=r.data[i]; size_t j=i;
            while (j>start+1 && priority(r.data[j-1])>priority(v)) { r.data[j]=r.data[j-1]; j--; }
            r.data[j]=v;
        }
        start=end;
    }
    return r;
}
static int begad(int v) { return v==0x5d1 || v==0x5d2 || v==0x5d3 || v==0x5db || v==0x5da || v==0x5e4 || v==0x5e3 || v==0x5ea; }
static Points rules(Context *c,Points p) {
    Points r=copy_points(c,p); size_t count=0; int last[4]={0,0,0,0};
    for (size_t i=0;i<p.n;i++) if (letter(p.data[i])) { last[0]=last[1]; last[1]=last[2]; last[2]=last[3]; last[3]=p.data[i]; count++; }
    int tetra=last[0]==0x5d9 && last[1]==0x5d4 && last[2]==0x5d5 && last[3]==0x5d4;
    size_t index=0; int previous=0;
    for (size_t start=0;start<p.n;) {
        size_t end=end_cluster(p,start); int first=p.data[start];
        if (letter(first)) {
            Points part=slice(p,start,end);
            int vocal=contains(part,0xfb1e) || (!tetra && (index==0 || (index<count-1 && (previous || contains(part,0x5bc)))));
            int strong=begad(first) ? index>0 && !previous : first!=0x5d5 && first!=0x5d4 && first!=0x5d0;
            previous=contains(part,0x5b0); index++;
            for (size_t i=start+1;i<end;i++) { if (p.data[i]==0x5b0 && vocal) r.data[i]=0x5c8; if (p.data[i]==0x5bc && strong) r.data[i]=0x5c9; }
        }
        start=end;
    }
    return r;
}
static void validate_form(Context *c,V *v,Path *where) {
    Points f=value_points(c,v,where);
    need(c,f.n && letter(f.data[0]) && same_points(f,reduce(c,f,where)),"invalid reduced form",where);
    Points predicted=rules(c,fold(c,f)); need(c,!same_points(f,predicted),"redundant sidecar entry",where);
    for (size_t start=0;start<f.n;) {
        size_t end=end_cluster(f,start), sw=0,dt=0;
        for (size_t i=start;i<end;i++) { if (f.data[i]==0x5b0 || f.data[i]==0x5c8) sw++; if (f.data[i]==0x5bc || f.data[i]==0x5c9) dt++; }
        need(c,sw<=1 && dt<=1,"duplicate shewa or dot",where);
        need(c,!contains(slice(predicted,start,end),0x5c9) || contains(slice(f,start,end),0x5c9) || begad(f.data[start]),"invalid generic dot",where);
        start=end;
    }
}
static void keys(Context *c,V *v,const char **names,size_t count,Path *p) {
    need(c,yyjson_is_obj(v) && yyjson_obj_size(v)==count,"unknown or missing fields",p);
    for (size_t i=0;i<count;i++) need(c,get(v,names[i])!=NULL,"missing field",p);
}
static int array_has(V *v,V *needle) { size_t i,max; V *item; yyjson_arr_foreach(v,i,max,item) { if (yyjson_equals(item,needle)) return 1; } return 0; }
static Template template_read(Context *c,V *node,Path *p) {
    need(c,yyjson_is_obj(node) && str(get(node,"tmpl_name")),"invalid template",p);
    size_t i,max; V *k,*v;
    yyjson_obj_foreach(node,i,max,k,v) { need(c,eqs(k,"tmpl_name") || eqs(k,"tmpl_params"),"unknown template field",p); }
    Points name=fold(c,value_points(c,get(node,"tmpl_name"),p));
    /* Dispatch alone maps ASCII double quote to gershayim. */
    size_t bytes=0; char *encoded=(char *)alloc(c,name.n*4+1);
    for (size_t n=0;n<name.n;n++) {
        int cp=name.data[n]=='"' ? 0x5f4 : name.data[n];
        if (cp<128) encoded[bytes++]=(char)cp;
        else if (cp<0x800) { encoded[bytes++]=(char)(0xc0|(cp>>6)); encoded[bytes++]=(char)(0x80|(cp&63)); }
        else if (cp<0x10000) { encoded[bytes++]=(char)(0xe0|(cp>>12)); encoded[bytes++]=(char)(0x80|((cp>>6)&63)); encoded[bytes++]=(char)(0x80|(cp&63)); }
        else { encoded[bytes++]=(char)(0xf0|(cp>>18)); encoded[bytes++]=(char)(0x80|((cp>>12)&63)); encoded[bytes++]=(char)(0x80|((cp>>6)&63)); encoded[bytes++]=(char)(0x80|(cp&63)); }
    }
    V *policy=yyjson_obj_getn(get(yyjson_doc_get_root(c->tables),"templates"),encoded,bytes);
    need(c,policy!=NULL,"unknown template",p); V *params=get(node,"tmpl_params");
    if (!params) {
        /* Empty parameters use a stable empty object from a separately parsed table. */
        params=get(yyjson_doc_get_root(c->tables),"empty");
    }
    need(c,yyjson_is_obj(params),"invalid parameters",p);
    yyjson_arr_foreach(get(policy,"required"),i,max,v) { need(c,yyjson_obj_getn(params,yyjson_get_str(v),yyjson_get_len(v))!=NULL,"missing parameter",p); }
    yyjson_obj_foreach(params,i,max,k,v) { need(c,array_has(get(policy,"required"),k) || array_has(get(policy,"optional"),k),"unknown parameter",p); }
    Template t; t.name=encoded; t.policy=policy; t.params=params; t.path=key(c,p,"tmpl_params"); return t;
}
static Piece single(Context *c,V *v,Path *p) {
    if (yyjson_is_arr(v) && yyjson_arr_size(v)==1) { v=yyjson_arr_get(v,0); p=idx(c,p,0); }
    Piece r; r.text=value_points(c,v,p); r.path=p; return r;
}
static void qere(Context *c,Template t,Piece *plain,Piece *bracket) {
    *plain=single(c,get(t.params,"2"),key(c,t.path,"2")); *bracket=single(c,get(t.params,"1"),key(c,t.path,"1"));
    need(c,bracket->text.n==plain->text.n+2 && bracket->text.data[0]=='[' && bracket->text.data[bracket->text.n-1]==']' && same_points(slice(bracket->text,1,bracket->text.n-1),plain->text),"bracketed qere differs",t.path);
}
static Vec special(Context *c,Template t,Piece *continuous) {
    *continuous=single(c,get(t.params,"2"),key(c,t.path,"2")); V *interrupted=get(t.params,"1"); Vec pieces={NULL,0,0};
    size_t count=yyjson_is_arr(interrupted) ? yyjson_arr_size(interrupted) : 1, total=0;
    for (size_t i=0;i<count;i++) {
        V *node=yyjson_is_arr(interrupted) ? yyjson_arr_get(interrupted,i) : interrupted; Path *p=key(c,t.path,"1");
        if (yyjson_is_arr(interrupted)) p=idx(c,p,i);
        Piece *piece=(Piece *)alloc(c,sizeof(*piece));
        if (str(node)) { piece->text=value_points(c,node,p); piece->path=p; }
        else {
            Template child=template_read(c,node,p);
            if (!strcmp(child.name,"מ:אות-ג") || !strcmp(child.name,"מ:אות-ק") || !strcmp(child.name,"מ:אות תלויה")) *piece=single(c,get(child.params,"1"),key(c,child.path,"1"));
            else { need(c,!strcmp(child.name,"מ:לגרמיה-2") || !strcmp(child.name,"מ:פסק"),"unknown special-letter content",p); piece->text=literal(c,!strcmp(child.name,"מ:פסק") ? "‖" : "׀"); piece->path=NULL; }
        }
        need(c,total<=continuous->text.n && piece->text.n<=continuous->text.n-total && same_points(piece->text,slice(continuous->text,total,total+piece->text.n)),"special-letter copies differ",t.path);
        total+=piece->text.n; push(c,&pieces,piece);
    }
    need(c,total==continuous->text.n,"special-letter copies differ",t.path); return pieces;
}
static void validate_tree(Context *c,V *node,Path *p) {
    if (str(node)) return;
    if (yyjson_is_arr(node)) { size_t i,max; V *child; yyjson_arr_foreach(node,i,max,child) validate_tree(c,child,idx(c,p,i)); return; }
    Template t=template_read(c,node,p);
    if (!strcmp(t.name,"קרי ולא כתיב")) { Piece a,b; qere(c,t,&a,&b); }
    if (!strcmp(t.name,"מ:אות-מיוחדת-במילה")) { Piece continuous; (void)special(c,t,&continuous); }
    if (!strcmp(t.name,"מ:סילוק לפני געיה")) {
        Points text=single(c,get(t.params,"1"),key(c,t.path,"1")).text;
        Points pos=single(c,get(t.params,"2"),key(c,t.path,"2")).text;
        Points letters=copy_points(c,text); letters.n=0; size_t index=0,count=0;
        for (size_t i=0;i<text.n;i++) { need(c,letter(text.data[i]) || silluq_mark(text.data[i]),"invalid silluq character",t.path); if (letter(text.data[i])) letters.data[letters.n++]=text.data[i]; }
        Points scaffold=copy_points(c,pos); scaffold.n=0;
        for (size_t i=0;i<pos.n;i++) { if (pos.data[i]==0x5bd) { index=i; count++; } else scaffold.data[scaffold.n++]=pos.data[i]; }
        need(c,text.n && letter(text.data[0]) && count==1 && index>0 && same_points(letters,scaffold),"invalid silluq position",t.path);
        size_t cluster=0; int at=0,later=0;
        for (size_t start=0;start<text.n;) { size_t end=end_cluster(text,start), marks=0; for (size_t i=start;i<end;i++) if (text.data[i]==0x5bd) marks++;
            need(c,marks<=1,"duplicate silluq mark",t.path); if (cluster==index-1 && marks==1) at=1; if (cluster>=index && marks==1) later=1; cluster++; start=end;
        }
        need(c,at && later,"silluq scaffold disagrees",t.path);
    }
    size_t i,max; V *k,*v; yyjson_obj_foreach(t.params,i,max,k,v) validate_tree(c,v,path(c,t.path,yyjson_get_str(k),yyjson_get_len(k),0,0));
}
static Vec empty_pending(Context *c) { Vec p={NULL,0,0}; push(c,&p,NULL); return p; }
static Vec close_atoms(Context *c,Vec pending) { for (size_t i=0;i<pending.n;i++) if (pending.data[i]) push(c,&c->atoms,pending.data[i]); return empty_pending(c); }
static Vec append(Context *c,Points text,Path *p,Vec pending) {
    need(c,same_points(text,fold(c,text)),"expected generic Scripture",p); characters(c,text,p); size_t start=0;
    for (size_t offset=0;offset<=text.n;offset++) {
        int boundary=offset<text.n && (text.data[offset]==32 || text.data[offset]==0x5be || text.data[offset]==126);
        if (!boundary && offset<text.n) continue;
        if (offset>start) {
            Vec next={NULL,0,0};
            for (size_t i=0;i<pending.n;i++) { Fragment *f=(Fragment *)alloc(c,sizeof(*f)); f->path=p; f->offset=start; f->chars=slice(text,start,offset); f->previous=(Fragment *)pending.data[i]; push(c,&next,f); }
            pending=next;
        }
        if (boundary) pending=close_atoms(c,pending);
        start=offset+1;
    }
    return pending;
}
static void aliases(Context *c,Piece source,Path *target,size_t start) {
    for (size_t i=0;i<source.text.n;i++) if (point(source.text.data[i])) { Alias *a=(Alias *)alloc(c,sizeof(*a)); a->from.path=source.path; a->from.offset=i; a->to.path=target; a->to.offset=start+i; push(c,&c->aliases,a); }
}
static int same_atom(Fragment *a,Fragment *b) {
    while (a && b) { if (a->offset!=b->offset || !same_path(a->path,b->path)) return 0; a=a->previous; b=b->previous; } return !a && !b;
}
static Vec walk(Context *c,V *node,Path *p,Vec pending) {
    if (eqs(node,"__")) return pending;
    if (eqs(node,"׆__")) return close_atoms(c,pending);
    if (str(node)) return append(c,value_points(c,node,p),p,pending);
    if (yyjson_is_arr(node)) { size_t i,max; V *child; yyjson_arr_foreach(node,i,max,child) pending=walk(c,child,idx(c,p,i),pending); return pending; }
    Template t=template_read(c,node,p); V *role=get(t.policy,"role");
    if (eqs(role,"copy")) return pending;
    if (eqs(role,"boundary")) return close_atoms(c,pending);
    if (eqs(role,"text")) { V *f=yyjson_arr_get(get(t.policy,"fields"),0); return walk(c,yyjson_obj_getn(t.params,yyjson_get_str(f),yyjson_get_len(f)),key(c,t.path,yyjson_get_str(f)),pending); }
    if (eqs(role,"choice")) {
        Vec suffixes={NULL,0,0}; size_t i,max; V *f;
        yyjson_arr_foreach(get(t.policy,"fields"),i,max,f) {
            Vec branch=walk(c,yyjson_obj_getn(t.params,yyjson_get_str(f),yyjson_get_len(f)),key(c,t.path,yyjson_get_str(f)),pending);
            for (size_t j=0;j<branch.n;j++) { int seen=0; for (size_t k=0;k<suffixes.n;k++) if (same_atom((Fragment *)branch.data[j],(Fragment *)suffixes.data[k])) seen=1; if (!seen) push(c,&suffixes,branch.data[j]); }
        }
        return suffixes;
    }
    if (eqs(role,"qere-only")) { Piece plain,bracket; qere(c,t,&plain,&bracket); aliases(c,plain,bracket.path,1); return append(c,plain.text,plain.path,pending); }
    if (eqs(role,"special-letter")) {
        Piece continuous; Vec pieces=special(c,t,&continuous); size_t offset=0;
        for (size_t i=0;i<pieces.n;i++) { Piece *piece=(Piece *)pieces.data[i]; if (piece->path) aliases(c,*piece,continuous.path,offset); offset+=piece->text.n; }
        return walk(c,get(t.params,"1"),key(c,t.path,"1"),pending);
    }
    fail(c,SDS_INPUT_ERROR,"unclassified template",p); return pending;
}
static Points atom_text(Context *c,Fragment *f,Vec *fragments) {
    size_t n=0; for (Fragment *p=f;p;p=p->previous) { push(c,fragments,p); n+=p->chars.n; }
    Points r; r.n=n; r.data=(int *)alloc(c,(n+1)*sizeof(int)); size_t cursor=0;
    for (size_t i=fragments->n;i>0;i--) { Fragment *p=(Fragment *)fragments->data[i-1]; if (p->chars.n) memcpy(r.data+cursor,p->chars.data,p->chars.n*sizeof(int)); cursor+=p->chars.n; }
    return r;
}
static yyjson_mut_val *at_path(yyjson_mut_val *row,Path *p) {
    if (!p) return row;
    yyjson_mut_val *parent=at_path(row,p->parent);
    return p->is_index ? yyjson_mut_arr_get(parent,p->index) : yyjson_mut_obj_getn(parent,p->key,p->len);
}
static void replace(Context *c,Address a,int mark) {
    yyjson_mut_val *v=at_path(yyjson_mut_obj_get(yyjson_mut_doc_get_root(c->output),"row"),a.path);
    Points p=points(c,yyjson_mut_get_str(v),yyjson_mut_get_len(v)); need(c,a.offset<p.n,"invalid replacement offset",a.path); p.data[a.offset]=mark;
    char *s=(char *)alloc(c,p.n*4+1); size_t n=0;
    for (size_t i=0;i<p.n;i++) { int cp=p.data[i];
        if (cp<128) s[n++]=(char)cp;
        else if (cp<0x800) { s[n++]=(char)(0xc0|(cp>>6)); s[n++]=(char)(0x80|(cp&63)); }
        else if (cp<0x10000) { s[n++]=(char)(0xe0|(cp>>12)); s[n++]=(char)(0x80|((cp>>6)&63)); s[n++]=(char)(0x80|(cp&63)); }
        else { s[n++]=(char)(0xf0|(cp>>18)); s[n++]=(char)(0x80|((cp>>12)&63)); s[n++]=(char)(0x80|((cp>>6)&63)); s[n++]=(char)(0x80|(cp&63)); }
    }
    yyjson_mut_val *copy=yyjson_mut_strncpy(c->output,s,n); if (!copy) fail(c,SDS_ALLOCATION_ERROR,"output string allocation failed",a.path);
    yyjson_mut_set_strn(v,yyjson_mut_get_str(copy),n);
}
static void apply(Context *c,V *verse,V *sidecar) {
    const char *vkeys[]={"book","chapter","verse","row"}, *skeys[]={"schema","book","chapter","verse","entries"};
    keys(c,verse,vkeys,4,NULL); keys(c,sidecar,skeys,5,NULL);
    need(c,str(get(verse,"book")) && array_has(get(yyjson_doc_get_root(c->tables),"books"),get(verse,"book")) && position(get(verse,"chapter"),1) && position(get(verse,"verse"),1),"invalid verse identity",NULL);
    need(c,eqs(get(sidecar,"schema"),"mam-sheva-dagesh-sidecar-v2"),"unknown sidecar schema",NULL);
    for (size_t i=0;i<3;i++) need(c,yyjson_equals(get(verse,vkeys[i]),get(sidecar,vkeys[i])),"sidecar identity differs",NULL);
    V *entries=get(sidecar,"entries"); need(c,yyjson_is_arr(entries),"entries must be an array",NULL);
    size_t i,max; V *e;
    yyjson_arr_foreach(entries,i,max,e) {
        const char *names[]={"path","offset","form"}; keys(c,e,names,3,NULL); V *p=get(e,"path"), *o=get(e,"offset");
        need(c,yyjson_is_arr(p) && yyjson_arr_size(p)>=2 && position(o,0) && position(yyjson_arr_get(p,0),0) && yyjson_get_num(yyjson_arr_get(p,0))==2,"invalid address",NULL);
        Path *where=NULL; size_t j,count; V *part;
        yyjson_arr_foreach(p,j,count,part) { need(c,str(part) || position(part,0),"invalid path component",where); where=str(part) ? path(c,where,yyjson_get_str(part),yyjson_get_len(part),0,0) : idx(c,where,(size_t)yyjson_get_num(part)); }
        Entry *entry=(Entry *)alloc(c,sizeof(*entry)); entry->address.path=where; entry->address.offset=(size_t)yyjson_get_num(o); entry->form=get(e,"form");
        for (size_t j=0;j<c->entries.n;j++) need(c,!same_address(entry->address,((Entry *)c->entries.data[j])->address),"duplicate address",where);
        validate_form(c,entry->form,where); push(c,&c->entries,entry);
    }
    V *row=get(verse,"row"); need(c,yyjson_is_arr(row) && yyjson_arr_size(row)==3,"row must contain three arrays",NULL);
    for (size_t j=0;j<3;j++) need(c,yyjson_is_arr(yyjson_arr_get(row,j)),"cell must be an array",NULL);
    validate_tree(c,row,NULL); (void)close_atoms(c,walk(c,yyjson_arr_get(row,2),idx(c,NULL,2),empty_pending(c)));
    for (size_t j=0;j<c->atoms.n;j++) {
        Vec fragments={NULL,0,0}; Points text=atom_text(c,(Fragment *)c->atoms.data[j],&fragments); Address anchor; anchor.path=NULL; anchor.offset=0;
        for (size_t k=fragments.n;k>0 && !anchor.path;k--) { Fragment *f=(Fragment *)fragments.data[k-1]; for (size_t n=0;n<f->chars.n;n++) if (letter(f->chars.data[n])) { anchor.path=f->path; anchor.offset=f->offset+n; break; } }
        if (!anchor.path) { for (size_t n=0;n<text.n;n++) need(c,!point(text.data[n]),"point outside Hebrew atom",NULL); continue; }
        Entry *entry=NULL; for (size_t k=0;k<c->entries.n;k++) if (same_address(anchor,((Entry *)c->entries.data[k])->address)) entry=(Entry *)c->entries.data[k];
        Points marked;
        if (!entry) marked=rules(c,text);
        else {
            entry->seen=1; Points form=value_points(c,entry->form,anchor.path);
            need(c,same_points(reduce(c,text,anchor.path),fold(c,form)),"form mismatch",anchor.path); marked=copy_points(c,text); size_t selected=0;
            for (size_t start=0;start<text.n;) { size_t end=end_cluster(text,start);
                if (letter(text.data[start])) { size_t next=end_cluster(form,selected); Points supplied=slice(form,selected,next);
                    for (size_t n=start+1;n<end;n++) { if (text.data[n]==0x5b0 && contains(supplied,0x5c8)) marked.data[n]=0x5c8; if (text.data[n]==0x5bc && contains(supplied,0x5c9)) marked.data[n]=0x5c9; } selected=next;
                }
                start=end;
            }
        }
        size_t cursor=0;
        for (size_t k=fragments.n;k>0;k--) { Fragment *f=(Fragment *)fragments.data[k-1];
            for (size_t n=0;n<f->chars.n;n++) if (point(f->chars.data[n])) {
                Vote *v=(Vote *)alloc(c,sizeof(*v)); v->address.path=f->path; v->address.offset=f->offset+n; v->mark=marked.data[cursor+n]; Vote *previous=NULL;
                for (size_t q=0;q<c->votes.n;q++) if (same_address(v->address,((Vote *)c->votes.data[q])->address)) previous=(Vote *)c->votes.data[q];
                need(c,!previous || previous->mark==v->mark,"competing distinctions",f->path); if (!previous) push(c,&c->votes,v);
            }
            cursor+=f->chars.n;
        }
    }
    for (size_t j=0;j<c->entries.n;j++) need(c,((Entry *)c->entries.data[j])->seen,"absent or ineligible address",((Entry *)c->entries.data[j])->address.path);
    c->output=yyjson_mut_doc_new(NULL); if (!c->output) fail(c,SDS_ALLOCATION_ERROR,"output allocation failed",NULL);
    yyjson_mut_val *root=yyjson_val_mut_copy(c->output,verse); if (!root) fail(c,SDS_ALLOCATION_ERROR,"copy allocation failed",NULL); yyjson_mut_doc_set_root(c->output,root);
    for (size_t j=0;j<c->votes.n;j++) { Vote *v=(Vote *)c->votes.data[j]; if (v->mark!=0x5c8 && v->mark!=0x5c9) continue; replace(c,v->address,v->mark);
        for (size_t k=0;k<c->aliases.n;k++) { Alias *a=(Alias *)c->aliases.data[k]; if (same_address(v->address,a->from)) replace(c,a->to,v->mark); }
    }
}
sds_status sds_apply(const yyjson_val *verse,const yyjson_val *sidecar,yyjson_mut_doc **out,sds_error *error) {
    if (out) *out=NULL;
    if (error) { error->message[0]=0; error->path[0]=0; }
    if (!out) { if (error) snprintf(error->message,sizeof(error->message),"out is required"); return SDS_INPUT_ERROR; }
    Context *c=(Context *)calloc(1,sizeof(*c)); if (!c) return SDS_ALLOCATION_ERROR; c->error=error;
    /* Keep the rule traversal outside setjmp's automatic-variable frame at every
     * optimization level. The context owns everything used during unwinding. */
    void (*volatile apply_call)(Context *,V *,V *)=apply;
    if (!setjmp(c->jump)) {
        /* The extra empty object is infrastructure for absent tmpl_params. */
        size_t n=strlen(SDS_TABLES); char *data=(char *)alloc(c,n+12); memcpy(data,SDS_TABLES,n-1); memcpy(data+n-1,",\"empty\":{}}",13);
        c->tables=yyjson_read(data,n+11,0); if (!c->tables) fail(c,SDS_ALLOCATION_ERROR,"table allocation failed",NULL);
        apply_call(c,(V *)verse,(V *)sidecar);
    }
    sds_status status=c->status;
    if (status==SDS_OK) *out=c->output; else yyjson_mut_doc_free(c->output);
    yyjson_doc_free(c->tables); Allocation *a=c->allocations;
    while (a) { Allocation *next=a->next; free(a->data); free(a); a=next; }
    free(c); return status;
}
yyjson_mut_doc *sds_inventory(void) {
    yyjson_doc *source=yyjson_read(SDS_TABLES,strlen(SDS_TABLES),0); if (!source) return NULL;
    yyjson_mut_doc *doc=yyjson_doc_mut_copy(source,NULL); yyjson_doc_free(source); if (!doc) return NULL;
    yyjson_mut_val *cs=yyjson_mut_arr(doc); if (!cs) { yyjson_mut_doc_free(doc); return NULL; }
    for (int c=0;c<=0xfb1e;c++) if (letter(c)||dependency(c)||other(c)||silluq_mark(c)) {
        yyjson_mut_val *a=yyjson_mut_arr(doc);
        if (!a || !yyjson_mut_arr_add_int(doc,a,c) || !yyjson_mut_arr_add_bool(doc,a,letter(c)!=0) || !yyjson_mut_arr_add_bool(doc,a,dependency(c)!=0) || !yyjson_mut_arr_add_bool(doc,a,other(c)!=0) || !yyjson_mut_arr_add_bool(doc,a,silluq_mark(c)!=0) || !yyjson_mut_arr_add_int(doc,a,priority(c)) || !yyjson_mut_arr_append(cs,a)) { yyjson_mut_doc_free(doc); return NULL; }
    }
    if (!yyjson_mut_obj_add_val(doc,yyjson_mut_doc_get_root(doc),"characters",cs)) { yyjson_mut_doc_free(doc); return NULL; } return doc;
}
