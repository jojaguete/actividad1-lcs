run:
	python main.py

test:
	python -m unittest test_lcs.py

clean:
	Remove-Item -Recurse -Force results, __pycache__
