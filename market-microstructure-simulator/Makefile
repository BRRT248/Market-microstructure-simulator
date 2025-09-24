PY?=python

simulate:
	$(PY) -m src.data.simulate --n 2000 --out data/quotes.csv

run:
	$(PY) -m src.exec.run --data data/quotes.csv --artifacts artifacts

figures:
	$(PY) -m src.analysis.plots --artifacts artifacts --outdir figures
