.DEFAULT_GOAL := run
BUILD_DIR := build

.PHONY: install build run runall new

define MAIN_TEMPLATE
#include <aoclib/lib.h>
#include "../load.h"

using namespace aoc;

int solve(const vec<str>& data) {
    return 0;
}

int main() {
    std::cout << solve(load(IN_PATH)) << '\n';
}
endef
export MAIN_TEMPLATE

define LOAD_TEMPLATE
#pragma once
#include <aoclib/lib.h>

using namespace aoc;

inline vec<str> load(const str& path) {
	vec<str> lines = File(path).readlines();
	return lines;
}
endef
export LOAD_TEMPLATE

# Configure the project and fetch the latest aoclib
install:
	cmake -S . -B $(BUILD_DIR) -DFETCHCONTENT_UPDATES_DISCONNECTED=OFF

# Compile the current code (configures first if needed)
build: $(BUILD_DIR)/CMakeCache.txt
	cmake --build $(BUILD_DIR) -j

$(BUILD_DIR)/CMakeCache.txt:
	$(MAKE) install

run: $(BUILD_DIR)/CMakeCache.txt
	$(if $(and $(d),$(p)),,$(error usage: make run d=<day> p=<part>))
	cmake --build $(BUILD_DIR) --target day_$(d)_p$(p) -j
	@echo "----------------------------------------"
	@./$(BUILD_DIR)/day_$(d)_p$(p)

runall: build
	$(if $(d),,$(error usage: make runall d=<day>))
	@for i in 1 2; do \
		printf "part %s: " "$$i"; \
		./$(BUILD_DIR)/day_$(d)_p$$i; \
	done

new:
	$(if $(d),,$(error usage: make new d=<day>))
	mkdir -p days
	mkdir days/day_$(d)
	@for i in 1 2; do \
		mkdir days/day_$(d)/p$$i; \
		touch days/day_$(d)/p$$i/in.txt; \
		printf '%s\n' "$$MAIN_TEMPLATE" | sed "s#IN_PATH#\"days/day_$(d)/p$$i/in.txt\"#" > days/day_$(d)/p$$i/main.cpp; \
	done
	printf '%s\n' "$$LOAD_TEMPLATE" > days/day_$(d)/load.h
	touch days/day_$(d)/common.h days/day_$(d)/types.h
	cmake -S . -B $(BUILD_DIR)


define run
	build

endef
