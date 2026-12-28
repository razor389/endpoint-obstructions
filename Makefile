.PHONY: all check audit pdf bundle
PYTHON ?= python
all: check pdf
check audit pdf bundle:
	"$(PYTHON)" scripts/dev.py $@
