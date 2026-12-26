.PHONY: pdf example clean clean-example

pdf:
	latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

example:
	cd example && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

clean:
	latexmk -C

clean-example:
	cd example && latexmk -C
