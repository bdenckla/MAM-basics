-- SPDX-License-Identifier: GPL-3.0-only
local json = require 'lunajson'
-- An identity sentinel with no mutable descendants.
local M = {null = function() end}
function M.decode(text) return json.decode(text, nil, M.null, true) end
function M.encode(value) return json.encode(value, M.null) end
function M.array(values) values[0] = #values; return values end
function M.is_array(value) return type(value) == 'table' and value ~= M.null and type(value[0]) == 'number' end
function M.is_object(value) return type(value) == 'table' and value ~= M.null and value[0] == nil end
function M.copy(value)
  if type(value) ~= 'table' or value == M.null then return value end
  local result = {}; for k,v in pairs(value) do result[k] = M.copy(v) end; return result
end
return M
