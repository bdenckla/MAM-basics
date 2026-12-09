# SPDX-License-Identifier: GPL-3.0-only
BUILD_DIR ?= .novc/sds-build
PYTHON ?= python3
YYJSON_DIR ?= .novc/sds-deps/yyjson-0.12.0
YYJSON_PIN = native/sds/yyjson-pin.json
YYJSON_INCLUDE = -I"$(YYJSON_DIR)"
CC = gcc
CXX = g++
WARN = -Wall -Wextra -Werror
FLAGS ?= -O2
SANITIZE ?=
all: $(BUILD_DIR)/sds-c-cli $(BUILD_DIR)/sds-c-as-cpp-cli $(BUILD_DIR)/cpp-consumer $(BUILD_DIR)/lua-runner

$(BUILD_DIR):
	mkdir -p $@
verify-yyjson:
	$(PYTHON) py/main_sds_yyjson.py verify --directory "$(YYJSON_DIR)"
$(BUILD_DIR)/yyjson.o: $(YYJSON_DIR)/yyjson.c $(YYJSON_DIR)/yyjson.h $(YYJSON_PIN) | $(BUILD_DIR) verify-yyjson
	$(CC) -std=c17 $(YYJSON_INCLUDE) $(FLAGS) $(SANITIZE) -c $< -o $@
$(BUILD_DIR)/sds.o: c/sds.c c/sds.h c/sds_tables.h $(YYJSON_DIR)/yyjson.h $(YYJSON_PIN) | $(BUILD_DIR) verify-yyjson
	$(CC) -std=c17 $(YYJSON_INCLUDE) $(WARN) $(FLAGS) $(SANITIZE) -c $< -o $@
$(BUILD_DIR)/sds-cpp.o: c/sds.c c/sds.h c/sds_tables.h $(YYJSON_DIR)/yyjson.h $(YYJSON_PIN) | $(BUILD_DIR) verify-yyjson
	$(CXX) -x c++ -std=c++20 $(YYJSON_INCLUDE) $(WARN) $(FLAGS) $(SANITIZE) -c $< -o $@
$(BUILD_DIR)/sds-c-cli: c/sds_cli.c $(BUILD_DIR)/sds.o $(BUILD_DIR)/yyjson.o
	$(CC) -std=c17 $(YYJSON_INCLUDE) $(WARN) $(FLAGS) $(SANITIZE) $^ -o $@
$(BUILD_DIR)/sds-c-as-cpp-cli: c/sds_cli.c $(BUILD_DIR)/sds-cpp.o $(BUILD_DIR)/yyjson.o
	$(CXX) -std=c++20 $(YYJSON_INCLUDE) $(WARN) $(FLAGS) $(SANITIZE) -x c++ $< -x none $(BUILD_DIR)/sds-cpp.o $(BUILD_DIR)/yyjson.o -o $@
$(BUILD_DIR)/cpp-consumer: c/cpp_consumer.cpp $(BUILD_DIR)/sds.o $(BUILD_DIR)/yyjson.o
	$(CXX) -std=c++20 $(YYJSON_INCLUDE) $(WARN) $(FLAGS) $(SANITIZE) $^ -o $@
$(BUILD_DIR)/lua-runner: lua/cloud-lua.c lua/vendor/lua/lua.h lua/vendor/lua/luaconf.h lua/vendor/lua/lauxlib.h lua/vendor/lua/lualib.h | $(BUILD_DIR)
	$(CC) -std=c17 $(WARN) $(FLAGS) $(SANITIZE) $< -Wl,-l:liblua5.4.so.0 -o $@
.PHONY: all verify-yyjson
