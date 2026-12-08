/* SPDX-License-Identifier: GPL-3.0-only */
#define _POSIX_C_SOURCE 200809L
#include "sds.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int write_doc(yyjson_mut_doc *doc) {
    size_t length=0; char *data=yyjson_mut_write(doc,0,&length);
    if (!data) return 0;
    int ok=fwrite(data,1,length,stdout)==length && fputc('\n',stdout)!=EOF && fflush(stdout)==0;
    free(data); return ok;
}
static int disturb(yyjson_mut_doc *doc,yyjson_mut_val *v) {
    if (yyjson_mut_is_arr(v)) {
        size_t i,max; yyjson_mut_val *child;
        yyjson_mut_arr_foreach(v,i,max,child) { if (!disturb(doc,child)) return 0; }
        return yyjson_mut_arr_add_null(doc,v);
    }
    if (yyjson_mut_is_obj(v)) {
        size_t i,max; yyjson_mut_val *k,*child;
        yyjson_mut_obj_foreach(v,i,max,k,child) { (void)k; if (!disturb(doc,child)) return 0; }
        return yyjson_mut_obj_add_null(doc,v,"__ownership__");
    }
    return 1;
}
int main(int argc,char **argv) {
    if (argc==2 && !strcmp(argv[1],"--help")) { puts("SDS NDJSON: {verse:...,sidecar:...}; --inventory prints closed tables"); return 0; }
    if (argc==2 && !strcmp(argv[1],"--inventory")) { yyjson_mut_doc *doc=sds_inventory(); if (!doc) return 2; int ok=write_doc(doc); yyjson_mut_doc_free(doc); return ok ? 0 : 2; }
    if (argc!=1) return 2;
    char *line=NULL; size_t capacity=0; ssize_t length; int exit_status=0;
    while ((length=getline(&line,&capacity,stdin))>=0) {
        yyjson_doc *input=yyjson_read(line,(size_t)length,0);
        if (!input) { fputs("invalid JSON transport\n",stderr); exit_status=2; break; }
        yyjson_val *root=yyjson_doc_get_root(input), *verse=yyjson_obj_get(root,"verse"), *sidecar=yyjson_obj_get(root,"sidecar");
        if (!yyjson_is_obj(root) || yyjson_obj_size(root)!=2 || !verse || !sidecar) { yyjson_doc_free(input); fputs("invalid transport envelope\n",stderr); exit_status=2; break; }
        size_t before_len=0,after_len=0; char *before=yyjson_write(input,0,&before_len);
        yyjson_mut_doc *result=NULL; sds_error error; sds_status status=sds_apply(verse,sidecar,&result,&error);
        if (status==SDS_OK && !disturb(result,yyjson_mut_doc_get_root(result))) status=SDS_ALLOCATION_ERROR;
        char *after=yyjson_write(input,0,&after_len);
        int unchanged=before && after && before_len==after_len && !memcmp(before,after,before_len);
        free(before); free(after); yyjson_mut_doc_free(result); result=NULL;
        if (!unchanged) { yyjson_doc_free(input); fputs("input mutated\n",stderr); exit_status=2; break; }
        if (status==SDS_OK) status=sds_apply(verse,sidecar,&result,&error);
        yyjson_doc_free(input); /* Result must survive freeing both borrowed inputs. */
        if (status!=SDS_OK && status!=SDS_INPUT_ERROR) { yyjson_mut_doc_free(result); fputs("SDS infrastructure failure\n",stderr); exit_status=2; break; }
        yyjson_mut_doc *response=status==SDS_OK ? result : yyjson_mut_doc_new(NULL);
        if (!response) { exit_status=2; break; }
        yyjson_mut_val *envelope=yyjson_mut_obj(response);
        int ok=envelope && yyjson_mut_obj_add_bool(response,envelope,"ok",status==SDS_OK);
        if (status==SDS_OK) ok=ok && yyjson_mut_obj_add_val(response,envelope,"result",yyjson_mut_doc_get_root(result));
        else {
            yyjson_mut_val *e=yyjson_mut_obj(response);
            ok=ok && e && yyjson_mut_obj_add_str(response,e,"kind","SDSError") && yyjson_mut_obj_add_strcpy(response,e,"message",error.message) && yyjson_mut_obj_add_val(response,envelope,"error",e);
        }
        yyjson_mut_doc_set_root(response,envelope);
        if (!ok || !write_doc(response)) exit_status=2;
        yyjson_mut_doc_free(response); if (exit_status) break;
    }
    if (ferror(stdin)) exit_status=2;
    free(line); return exit_status;
}
