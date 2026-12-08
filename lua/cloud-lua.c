/* SPDX-License-Identifier: GPL-3.0-only */
/* Infrastructure only: the rule/traversal implementation is entirely Lua. */
#include "vendor/lua/lua.h"
#include "vendor/lua/lauxlib.h"
#include "vendor/lua/lualib.h"
#include <stdio.h>
int main(int argc, char **argv) {
    if (argc < 2) { fputs("usage: lua-runner SCRIPT [ARGS]\n", stderr); return 2; }
    lua_State *state = luaL_newstate();
    if (!state) return 2;
    luaL_openlibs(state);
    lua_createtable(state, argc - 2, 1);
    for (int i = 1; i < argc; i++) { lua_pushstring(state, argv[i]); lua_rawseti(state, -2, i - 1); }
    lua_setglobal(state, "arg");
    int status = luaL_loadfile(state, argv[1]);
    if (status == LUA_OK) status = lua_pcall(state, 0, LUA_MULTRET, 0);
    if (status != LUA_OK) fprintf(stderr, "Lua failure: %s\n", lua_tostring(state, -1));
    lua_close(state);
    return status == LUA_OK ? 0 : 2;
}
