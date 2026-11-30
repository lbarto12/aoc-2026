.DEFAULT_GOAL := run

.PHONY: run runall new

define MAIN_TEMPLATE
from ..load import load


def solve(data) -> int:
    return 0


if __name__ == "__main__":
    print(solve(load(IN_PATH)))
endef
export MAIN_TEMPLATE

define LOAD_TEMPLATE
def load(path: str) -> list[str]:
    with open(path) as file:
        return file.readlines()
endef
export LOAD_TEMPLATE

run:
	$(if $(and $(d),$(p)),,$(error usage: make run d=<day> p=<part>))
	@echo "----------------------------------------"
	@uv run python -m days.day_$(d).p$(p).main

runall:
	$(if $(d),,$(error usage: make runall d=<day>))
	@for i in 1 2; do \
		printf "part %s: " "$$i"; \
		uv run python -m days.day_$(d).p$$i.main; \
	done

new:
	$(if $(d),,$(error usage: make new d=<day>))
	mkdir -p days
	mkdir days/day_$(d)
	@for i in 1 2; do \
		mkdir days/day_$(d)/p$$i; \
		touch days/day_$(d)/p$$i/in.txt; \
		printf '%s\n' "$$MAIN_TEMPLATE" | sed "s#IN_PATH#\"days/day_$(d)/p$$i/in.txt\"#" > days/day_$(d)/p$$i/main.py; \
	done
	printf '%s\n' "$$LOAD_TEMPLATE" > days/day_$(d)/load.py
	touch days/day_$(d)/common.py days/day_$(d)/types.py
