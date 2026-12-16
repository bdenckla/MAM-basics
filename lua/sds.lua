-- SPDX-License-Identifier: GPL-3.0-only
local json = require 'json_adapter'
local M = {SOURCE_SIDECAR_SCHEMA = 'mam-sheva-dagesh-sidecar-v2'}
local file = assert(io.open((debug.getinfo(1, 'S').source:sub(2):match('^(.*[/\\])') or '') .. 'tables.json', 'rb'))
local tables = json.decode(file:read('*a')); file:close()
local wrappers = {['מ:אות-ג']=true, ['מ:אות-ק']=true, ['מ:אות תלויה']=true}
local punctuation = {['מ:לגרמיה-2']=utf8.char(0x5c0), ['מ:פסק']=utf8.char(0x2016)}
local function need(ok, message, path) if not ok then error({kind='SDSError', message=message, path=json.copy(path)}, 0) end end
local function has(t, v) for _,x in ipairs(t) do if x==v then return true end end; return false end
local function size(t) local n=0; for _ in pairs(t) do n=n+1 end; return n end
local function keys(v, names)
  need(json.is_object(v) and size(v)==#names, 'unknown or missing fields')
  for _,k in ipairs(names) do need(v[k]~=nil, 'missing field '..k) end
end
local function position(v, min) return type(v)=='number' and v==math.floor(v) and v>=min and v<=9007199254740991 end
local function plus(p,k) local r={table.unpack(p)}; r[#r+1]=k; return r end
local function letter(c) return c and c>=0x5d0 and c<=0x5ea end
local function point(c) return c==0x5b0 or c==0x5bc end
local function dependency(c) return c>=0x5b0 and c<=0x5bd or c==0x5c1 or c==0x5c2 or c>=0x5c7 and c<=0x5c9 or c==0xfb1e end
local function other(c) return c>=0x591 and c<=0x5af or c>=0x5be and c<=0x5c0 or c>=0x5c3 and c<=0x5c6 or c==0x34f or c==32 or c==126 end
local function silluq_mark(c) return c>=0x591 and c<=0x5bd or has({0x5bf,0x5c1,0x5c2,0x5c4,0x5c5,0x5c7,0x5c8,0x5c9,0xfb1e},c) end
local function priority(c) return c==0x5c1 and 0 or c==0x5c2 and 1 or (c==0x5bc or c==0x5c9) and 2 or 3 end
local function chars(text) local r={}; for _,c in utf8.codes(text) do r[#r+1]=c end; return r end
local function text(cs) local r={}; for i,c in ipairs(cs) do r[i]=utf8.char(c) end; return table.concat(r) end
local function fold(s) return (s:gsub(utf8.char(0x5c8),utf8.char(0x5b0)):gsub(utf8.char(0x5c9),utf8.char(0x5bc))) end
local function clusters(s)
  local r={}; for _,c in ipairs(chars(s)) do if letter(c) or #r==0 then r[#r+1]={} end; local last=r[#r]; last[#last+1]=c end; return r
end
local function characters(s,p)
  local r=chars(s); for _,c in ipairs(r) do need(letter(c) or dependency(c) or other(c),'unclassified Scripture character',p) end; return r
end
local function reduce(s,p)
  local kept={}; for _,c in ipairs(characters(s,p)) do if letter(c) or dependency(c) then kept[#kept+1]=c end end
  local result={}; for _,part in ipairs(clusters(text(kept))) do
    if letter(part[1]) then
      local sorted={}; for i=2,#part do sorted[#sorted+1]={part[i],i} end
      table.sort(sorted,function(a,b) if priority(a[1])==priority(b[1]) then return a[2]<b[2] end; return priority(a[1])<priority(b[1]) end)
      result[#result+1]=part[1]; for _,c in ipairs(sorted) do result[#result+1]=c[1] end
    else for _,c in ipairs(part) do result[#result+1]=c end end
  end; return text(result)
end
local begad=chars('בגדכךפףת'); local excluded=chars('ואה')
local function rules(s)
  local parts=clusters(s); local letters={}; for _,part in ipairs(parts) do if letter(part[1]) then letters[#letters+1]=part[1] end end
  local tetra=text(letters):sub(-#'יהוה')=='יהוה'; local previous=false; local index=0; local r={}
  for _,part in ipairs(parts) do
    if not letter(part[1]) then for _,c in ipairs(part) do r[#r+1]=c end
    else
      local vocal=has(part,0xfb1e) or (not tetra and (index==0 or index<#letters-1 and (previous or has(part,0x5bc))))
      local strong; if has(begad,part[1]) then strong=index>0 and not previous else strong=not has(excluded,part[1]) end
      previous=has(part,0x5b0); index=index+1
      for _,c in ipairs(part) do r[#r+1]=c==0x5b0 and vocal and 0x5c8 or c==0x5bc and strong and 0x5c9 or c end
    end
  end; return text(r)
end
local function validate_form(f,p)
  need(type(f)=='string' and letter(chars(f)[1]) and reduce(f,p)==f,'invalid reduced form',p)
  local predicted=rules(fold(f)); need(predicted~=f,'redundant sidecar entry',p)
  local pred=clusters(predicted)
  for i,part in ipairs(clusters(f)) do
    local sw,dt=0,0; for _,c in ipairs(part) do if c==0x5b0 or c==0x5c8 then sw=sw+1 end; if c==0x5bc or c==0x5c9 then dt=dt+1 end end
    need(sw<=1 and dt<=1,'duplicate shewa or dot',p)
    need(not has(pred[i],0x5c9) or has(part,0x5c9) or has(begad,part[1]),'invalid generic dot',p)
  end
end
local function template(node,p)
  need(json.is_object(node) and type(node.tmpl_name)=='string','invalid template',p)
  for k in pairs(node) do need(k=='tmpl_name' or k=='tmpl_params','unknown template field',p) end
  local name=node.tmpl_name:gsub('"','״'); local policy=tables.templates[name]; need(policy,'unknown template '..name,p)
  local params=node.tmpl_params; if params==nil then params={} end; need(json.is_object(params),'invalid parameters',p)
  for _,k in ipairs(policy.required) do need(params[k]~=nil,'missing parameter',p) end
  for k in pairs(params) do need(has(policy.required,k) or has(policy.optional,k),'unknown parameter',p) end
  return name,policy,params,plus(p,'tmpl_params')
end
local function single(value,p)
  if json.is_array(value) and value[0]==1 then value=value[1]; p=plus(p,0) end
  need(type(value)=='string','expected single string',p); return {text=value,path=p}
end
local function qere(params,p)
  local plain=single(params['2'],plus(p,'2')); local bracket=single(params['1'],plus(p,'1'))
  need(bracket.text=='['..plain.text..']','bracketed qere differs',p); return plain,bracket
end
local function special(params,p)
  local continuous=single(params['2'],plus(p,'2')); local interrupted=params['1']; local pieces={}
  local nodes=json.is_array(interrupted) and interrupted or {interrupted}
  for i,node in ipairs(nodes) do
    local pp=plus(p,'1'); if json.is_array(interrupted) then pp=plus(pp,i-1) end
    if type(node)=='string' then pieces[#pieces+1]={text=node,path=pp}
    else local name,_,child,cp=template(node,pp)
      if wrappers[name] then pieces[#pieces+1]=single(child['1'],plus(cp,'1'))
      else need(punctuation[name],'unknown special-letter content',pp); pieces[#pieces+1]={text=punctuation[name]} end
    end
  end
  local texts={}; for _,piece in ipairs(pieces) do texts[#texts+1]=piece.text end
  need(table.concat(texts)==continuous.text,'special-letter copies differ',p); return pieces,continuous
end
local function validate_tree(node,p)
  if type(node)=='string' then return end
  if json.is_array(node) then for i,child in ipairs(node) do validate_tree(child,plus(p,i-1)) end; return end
  local name,_,params,pp=template(node,p)
  if name=='קרי ולא כתיב' then qere(params,pp) end
  if name=='מ:אות-מיוחדת-במילה' then special(params,pp) end
  if name=='מ:סילוק לפני געיה' then
    local cs=chars(single(params['1'],plus(pp,'1')).text); local pos=chars(single(params['2'],plus(pp,'2')).text)
    local letters,scaffold={},{}; local index,count=0,0
    for _,c in ipairs(cs) do need(letter(c) or silluq_mark(c),'invalid silluq character',pp); if letter(c) then letters[#letters+1]=c end end
    for i,c in ipairs(pos) do if c==0x5bd then index=i-1; count=count+1 else scaffold[#scaffold+1]=c end end
    need(letter(cs[1]) and count==1 and index>0 and text(letters)==text(scaffold),'invalid silluq position',pp)
    local marks={}; for i,part in ipairs(clusters(text(cs))) do local n=0; for _,c in ipairs(part) do if c==0x5bd then n=n+1 end end; need(n<=1,'duplicate silluq mark',pp); marks[i]=n end
    local later=false; for i=index+1,#marks do if marks[i]==1 then later=true end end
    need(marks[index]==1 and later,'silluq scaffold disagrees',pp)
  end
  for k,child in pairs(params) do validate_tree(child,plus(pp,k)) end
end
local function address(p,o) return json.encode(json.array({json.array({table.unpack(p)}),o})) end
local function close(pending,atoms) for _,atom in ipairs(pending) do if #atom>0 then atoms[#atoms+1]=atom end end; return {{}} end
local function append(s,p,pending,atoms)
  need(fold(s)==s,'expected generic Scripture',p); local cs=characters(s,p); local start=1
  for offset=1,#cs+1 do
    local boundary=cs[offset]==32 or cs[offset]==0x5be or cs[offset]==126
    if boundary or offset>#cs then
      if offset>start then local sub={}; for i=start,offset-1 do sub[#sub+1]=cs[i] end; local fragment={path=p,offset=start-1,chars=sub}; local nextp={}
        for _,atom in ipairs(pending) do local copy={table.unpack(atom)}; copy[#copy+1]=fragment; nextp[#nextp+1]=copy end; pending=nextp
      end
      if boundary then pending=close(pending,atoms) end; start=offset+1
    end
  end; return pending
end
local function add_aliases(aliases,source,target,start)
  for i,c in ipairs(chars(source.text)) do if point(c) then local key=address(source.path,i-1); aliases[key]=aliases[key] or {}; table.insert(aliases[key],{path=target,offset=start+i-1}) end end
end
local function walk(node,p,pending,atoms,aliases)
  if node=='__' then return pending end
  if node==utf8.char(0x5c6)..'__' then return close(pending,atoms) end
  if type(node)=='string' then return append(node,p,pending,atoms) end
  if json.is_array(node) then for i,child in ipairs(node) do pending=walk(child,plus(p,i-1),pending,atoms,aliases) end; return pending end
  local _,policy,params,pp=template(node,p)
  local function field(k) return walk(params[k],plus(pp,k),pending,atoms,aliases) end
  if policy.role=='text' then return field(policy.fields[1]) end
  if policy.role=='copy' then return pending end
  if policy.role=='boundary' then return close(pending,atoms) end
  if policy.role=='choice' then
    local suffixes,seen={},{}; for _,k in ipairs(policy.fields) do for _,atom in ipairs(field(k)) do
      local ids={}; for _,f in ipairs(atom) do ids[#ids+1]=address(f.path,f.offset) end; local key=json.encode(json.array(ids))
      if not seen[key] then suffixes[#suffixes+1]=atom; seen[key]=true end
    end end; return suffixes
  end
  if policy.role=='qere-only' then local plain,bracket=qere(params,pp); add_aliases(aliases,plain,bracket.path,1); return append(plain.text,plain.path,pending,atoms) end
  if policy.role=='special-letter' then local pieces,continuous=special(params,pp); local offset=0
    for _,piece in ipairs(pieces) do if piece.path then add_aliases(aliases,piece,continuous.path,offset) end; offset=offset+#chars(piece.text) end; return field('1')
  end
  need(false,'unclassified template',p)
end
function M.apply_sds(verse,sidecar)
  keys(verse,{'book','chapter','verse','row'}); keys(sidecar,{'schema','book','chapter','verse','entries'})
  need(has(tables.books,verse.book) and position(verse.chapter,1) and position(verse.verse,1),'invalid verse identity')
  need(sidecar.schema==M.SOURCE_SIDECAR_SCHEMA and sidecar.book==verse.book and sidecar.chapter==verse.chapter and sidecar.verse==verse.verse,'sidecar schema or identity differs')
  need(json.is_array(sidecar.entries),'entries must be an array'); local entries={}
  for _,e in ipairs(sidecar.entries) do
    keys(e,{'path','offset','form'}); need(json.is_array(e.path) and e.path[0]>=2 and e.path[1]==2 and position(e.offset,0),'invalid address')
    for _,k in ipairs(e.path) do need(type(k)=='string' or position(k,0),'invalid path component') end
    local key=address(e.path,e.offset); need(not entries[key],'duplicate address'); validate_form(e.form,e.path); entries[key]=e.form
  end
  local row=verse.row; need(json.is_array(row) and row[0]==3,'row must contain three arrays'); for _,cell in ipairs(row) do need(json.is_array(cell),'cell must be an array') end
  validate_tree(row,{}); local atoms,aliases,votes,seen={},{},{},{}; close(walk(row[3],{2},{{}},atoms,aliases),atoms)
  for _,atom in ipairs(atoms) do
    local cs,anchor={},nil
    for _,f in ipairs(atom) do for i,c in ipairs(f.chars) do cs[#cs+1]=c; if not anchor and letter(c) then anchor=address(f.path,f.offset+i-1) end end end
    if not anchor then for _,c in ipairs(cs) do need(not point(c),'point outside Hebrew atom') end
    else local s=text(cs); local form=entries[anchor]; local marked
      if not form then marked=chars(rules(s))
      else seen[anchor]=true; need(reduce(s,anchor)==fold(form),'form mismatch'); local selected=clusters(form); local index=0; marked={}
        for _,part in ipairs(clusters(s)) do
          local supplied={}; if letter(part[1]) then index=index+1; supplied=selected[index] end
          for _,c in ipairs(part) do marked[#marked+1]=c==0x5b0 and has(supplied,0x5c8) and 0x5c8 or c==0x5bc and has(supplied,0x5c9) and 0x5c9 or c end
        end
      end
      local cursor=0; for _,f in ipairs(atom) do for i,c in ipairs(f.chars) do if point(c) then
        local key=address(f.path,f.offset+i-1); local mark=marked[cursor+i]; need(not votes[key] or votes[key].mark==mark,'competing distinctions',f.path); votes[key]={path=f.path,offset=f.offset+i-1,mark=mark}
      end end; cursor=cursor+#f.chars end
    end
  end
  for key in pairs(entries) do need(seen[key],'absent or ineligible address') end
  local result=json.copy(verse)
  local function replace(p,o,mark)
    local parent=result.row; for i=1,#p-1 do local k=p[i]; if type(k)=='number' then k=k+1 end; parent=parent[k] end
    local k=p[#p]; if type(k)=='number' then k=k+1 end; local cs=chars(parent[k]); cs[o+1]=mark; parent[k]=text(cs)
  end
  for key,vote in pairs(votes) do if vote.mark==0x5c8 or vote.mark==0x5c9 then
    replace(vote.path,vote.offset,vote.mark); for _,alias in ipairs(aliases[key] or {}) do replace(alias.path,alias.offset,vote.mark) end
  end end; return result
end
function M.inventory()
  local result=json.copy(tables); local cs={}
  for c=0,0xfb1e do if letter(c) or dependency(c) or other(c) or silluq_mark(c) then cs[#cs+1]=json.array({c,not not letter(c),dependency(c),other(c),silluq_mark(c),priority(c)}) end end
  result.characters=json.array(cs); return result
end
return M
