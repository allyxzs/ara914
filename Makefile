.PHONY: test demo grafico serve assets check clean

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara914 demo

grafico:
	./bin/ara914 grafico assets/grafico.svg

serve:
	./bin/ara914 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara914 grafico /tmp/ara914-grafico-check.svg
	diff assets/grafico.svg /tmp/ara914-grafico-check.svg
	./bin/ara914 demo > /dev/null

clean:
	find . -name __pycache__ -type d -exec rm -rf {} +
