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
