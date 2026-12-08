-- SPDX-License-Identifier: GPL-3.0-only
local dir=arg[0]:match('^(.*[/\\])') or './'
package.path=dir..'?.lua;'..dir..'vendor/lunajson/?.lua;'..package.path
local json=require 'json_adapter'; local sds=require 'sds'
if arg[1]=='--json-roundtrip' and not arg[2] then
  for line in io.lines() do print(json.encode(json.decode(line))) end
  return
end
if arg[1]=='--help' and not arg[2] then print('SDS NDJSON: {verse:...,sidecar:...}; --inventory prints closed tables'); return end
if arg[1]=='--inventory' and not arg[2] then print(json.encode(sds.inventory())); return end
assert(not arg[1],'invalid arguments')
local function equal(a,b)
  if type(a)~=type(b) then return false end
  if type(a)~='table' or a==json.null or b==json.null then return a==b end
  for k,v in pairs(a) do if not equal(v,b[k]) then return false end end
  for k in pairs(b) do if a[k]==nil then return false end end; return true
end
local function disturb(v)
  if type(v)~='table' or v==json.null then return end
  for _,child in pairs(v) do disturb(child) end
  v.__ownership__=json.null
end
for line in io.lines() do
  local r=json.decode(line); assert(json.is_object(r) and r.verse~=nil and r.sidecar~=nil,'invalid transport')
  for k in pairs(r) do assert(k=='verse' or k=='sidecar','invalid transport field') end
  local before=json.copy(r); local ok,result=pcall(sds.apply_sds,r.verse,r.sidecar); local output
  if ok then local detached=json.copy(result); disturb(result); assert(equal(r,before),'input aliases output'); output={ok=true,result=detached}
  else assert(type(result)=='table' and result.kind=='SDSError',tostring(result)); disturb(result); output={ok=false,error={kind='SDSError',message=result.message}} end
  assert(equal(r,before),'input mutated'); print(json.encode(output)); io.stdout:flush()
end
