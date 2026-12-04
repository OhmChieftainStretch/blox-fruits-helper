.PHONY: test run install

install:
	pip install -e .

test:
	PYTHONPATH=src python -m unittest discover -s checks -v

run:
	python -m blox_fruits_helper --list
# page-2pfu-ba36dd
