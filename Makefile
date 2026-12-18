.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1994 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1994 demo
grafico:
	./bin/ara1994 grafico assets/grafico.svg
serve:
	./bin/ara1994 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1994 grafico /tmp/ara1994-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1994-grafico-check.svg
	./bin/ara1994 demo > /dev/null
	./bin/ara1994 bath exemplo/bath.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
