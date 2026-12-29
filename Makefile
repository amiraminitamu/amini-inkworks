PYTHON ?= python3

.PHONY: all build-v1 build-v2 specimens qa clean
all: build-v1 build-v2 specimens qa

build-v1:
	$(PYTHON) src/build_v1.py

build-v2:
	$(PYTHON) src/build_v2.py

specimens:
	$(PYTHON) src/render_v2_specimen.py
	$(PYTHON) src/compare_versions.py

qa:
	$(PYTHON) src/qa_v2.py
	$(PYTHON) tools/verify.py

clean:
	rm -rf output work
