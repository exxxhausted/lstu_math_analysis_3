.PHONY: pdf preview example clean clean-preview clean-example

pdf:
	latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

preview:
	latexmk -pdf -interaction=nonstopmode -halt-on-error preview-03-multiple-integrals.tex
	latexmk -pdf -interaction=nonstopmode -halt-on-error preview-07-differential-equations.tex

example:
	cd example && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

clean:
	latexmk -C

clean-preview:
	latexmk -C preview-03-multiple-integrals.tex
	latexmk -C preview-07-differential-equations.tex

clean-example:
	cd example && latexmk -C
