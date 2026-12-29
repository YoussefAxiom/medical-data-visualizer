# Medical Data Visualizer

Cleans the medical examination dataset, adds a BMI-based overweight flag, and draws a categorical plot of cholesterol, glucose, smoking, alcohol, activity and weight against cardiovascular disease, plus a correlation heat map.

This is project 3 of the four freeCodeCamp **Data Analysis with Python** certification projects. The notebook holds the solution and the official freeCodeCamp unit tests that grade it.

## What it does

- Body mass index is computed from height and weight, and `overweight` is set when BMI is above 25
- Cholesterol and glucose are collapsed to binary normal/above-normal values
- The categorical plot counts each value of cholesterol, glucose, smoking, alcohol, activity and overweight, split by cardiovascular disease
- The heat map shows the correlation matrix after removing impossible blood-pressure and height/weight outliers
- The lower triangle of the heat map is masked so the matrix is readable

## Data

medical_examination.csv, loaded from the freeCodeCamp boilerplate repository

## Files

| File | What it is |
| --- | --- |
| `3-Medical-Data-Visualizer.ipynb` | The notebook: solution cells plus the official freeCodeCamp test suite |
| `requirements.txt` | The packages the notebook imports |

## Run it

```bash
pip install -r requirements.txt
jupyter notebook 3-Medical-Data-Visualizer.ipynb
```

The notebook reads its data over HTTP from the freeCodeCamp boilerplate repository, so the first run needs an internet connection. After that the data is cached by pandas in the kernel only; nothing is written to disk.

## Notebook

The same notebook is also on Google Colab: https://colab.research.google.com/drive/1X37Mdq9pooYVtabNherQbLiHp7OveY3a

## Notes

- The tests in the last cell are the ones freeCodeCamp ships with the project, unmodified.
- The data is the freeCodeCamp boilerplate data set, not personal data.

## The working module and the plots

`medical_data_visualizer.py` does the cleaning and draws both figures; the data is committed (`medical_examination.csv`, 70,000 rows):

```bash
pip install -r requirements.txt
python medical_data_visualizer.py    # writes catplot.png and heatmap.png
MPLBACKEND=Agg python -m unittest -v # the official freeCodeCamp test module, 4 tests
```

Real run: 70,000 rows read, **43,546** flagged overweight, **63,259** rows survive the blood-pressure and outlier cleaning that the heat map uses. `catplot.png` is checked by eye as well as by the tests: two panels (`cardio = 0` and `cardio = 1`), six variables on the x axis in alphabetical order, `total` on the y axis, a `value` legend.

![Categorical plot](catplot.png)

![Correlation heat map](heatmap.png)

The official test module asserts the tick labels, the bar count and all 91 heat map values, so a change in the cleaning step shows up as a failed test rather than a plot that looks fine.

## Interview question

**You drop the top and bottom 2.5% of heights and weights before the heat map but keep them in the bar plot. Is that a contradiction?**

No, it is two different questions. The bar plot counts categories, where an extreme value is a real person with a real cholesterol reading, so dropping it would misreport the population. A correlation coefficient, on the other hand, is not robust: one 250 cm entry drags it. The cleaning is applied only where the statistic is sensitive to outliers, and the README says which figure uses which data.
