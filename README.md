# Scientific Graph Gallery
**Pankaj Mahanta · PhD Research Scholar, IIT Kharagpur**

Fifteen examples of scientific figure design in Python. All measurements are synthetic. These examples illustrate visualisation methods and make no empirical claims.

![Overview of all fifteen figures](gallery.png)

## Explore the figures
Open a title for the full-resolution PNG. Each figure also includes a vector PDF and the input data.

| Figure | Reading guide | Files |
| --- | --- | --- |
| [01 · Deep-ocean isotope records](plots/01.png) | Aligned records with younger ages on the left. The band marks an illustrative interval. | [PDF](plots/01.pdf) · [CSV](data/01.csv) |
| [02 · Sensor calibration](plots/02.png) | Least-squares line with a pointwise 95% confidence interval for the mean response. | [PDF](plots/02.pdf) · [CSV](data/02.csv) |
| [03 · Frequency content](plots/03.png) | One-sided FFT of a two-second signal sampled at 512 Hz. Peaks at 35 and 92 Hz. | [PDF](plots/03.pdf) · [CSV](data/03.csv) |
| [04 · Raman spectra](plots/04.png) | Simulated peaks shift between samples. Traces are offset vertically by 1.2 units. | [PDF](plots/04.pdf) · [CSV](data/04.csv) |
| [05 · Growth under three conditions](plots/05.png) | Three illustrative logistic growth curves. Points are noisy readings and lines are generating curves. | [PDF](plots/05.pdf) · [CSV](data/05.csv) |
| [06 · Tensile response](plots/06.png) | Illustrative stress–strain curves for three materials up to different terminal strains. | [PDF](plots/06.pdf) · [CSV](data/06.csv) |
| [07 · Variation across treatments](plots/07.png) | Violin densities with medians and individual observations. Each group has 50 measurements. | [PDF](plots/07.pdf) · [CSV](data/07.csv) |
| [08 · Sample separation](plots/08.png) | PCA scores from five standardised variables using singular value decomposition. Labels are excluded from fitting. | [PDF](plots/08.pdf) · [CSV](data/08.csv) |
| [09 · Variable correlations](plots/09.png) | Pearson correlations for the same five variables as the PCA example. | [PDF](plots/09.pdf) · [CSV](data/09.csv) |
| [10 · Community composition](plots/10.png) | Each station totals 100%. The four categories are simulated taxonomic groups. | [PDF](plots/10.pdf) · [CSV](data/10.csv) |
| [11 · Seasonal rainfall](plots/11.png) | Monthly totals comparing two synthetic years. | [PDF](plots/11.pdf) · [CSV](data/11.csv) |
| [12 · Classification performance](plots/12.png) | ROC curves from binary labels and continuous scores. AUC uses trapezoidal integration. | [PDF](plots/12.pdf) · [CSV](data/12.csv) |
| [13 · Effect estimates](plots/13.png) | Horizontal intervals show ±1.96 standard errors. The dashed line marks zero effect. | [PDF](plots/13.pdf) · [CSV](data/13.csv) |
| [14 · Wave interference](plots/14.png) | Snapshot of two radial waves. Colour and contours show combined displacement. | [PDF](plots/14.pdf) · [CSV](data/14.csv) |
| [15 · Response surface](plots/15.png) | A synthetic response landscape with two positive peaks and one trough. | [PDF](plots/15.pdf) · [CSV](data/15.csv) |

## Reproduce the gallery
Use Python 3.11 or newer in a virtual environment. Running the script replaces generated figures, tables and this README. The random seed is 709.

```sh
python -m pip install -r requirements.txt
python gallery.py
```

## Work with me
I prepare scientific figures, automate recurring data analysis and build reproducible Python workflows. [Discuss a project](https://github.com/Pmohanta962/Pmohanta962/issues/new?title=Figure%20enquiry) with a brief description and deadline. Issues are public. Keep confidential data and contact details private.
