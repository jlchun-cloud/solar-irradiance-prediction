# Predicting solar irradiance across California cities

Julia Chun · Independent senior research · Occidental College · Fall 2024

How well can a model estimate solar irradiance in San Francisco when all its training observations come from other cities?

I compared linear regression, a decision tree, and a stacked ensemble using 2022 observations from the National Solar Radiation Database (NSRDB). The ensemble combines the predictions of the first two models using linear regression. The target is global horizontal irradiance (GHI), the solar power received per unit area on a horizontal surface.

[Senior research report](report.pdf) · [Original analysis notebook](analysis.ipynb)

## Geographic transfer

Both rows evaluate the ensemble in San Francisco. Lower mean absolute error (MAE) and root mean squared error (RMSE) indicate closer agreement with the reference values.

| Training cities | MAE (W/m²) | RMSE (W/m²) | R² |
|---|---:|---:|---:|
| San Mateo and Berkeley | 28.30 | 54.07 | 0.967 |
| Los Angeles and San Diego | 39.53 | 74.52 | 0.938 |

The Bay Area model made smaller errors on this test. With only two training regions, the comparison cannot isolate the effect of distance from differences in weather or the distribution of the observations. These experiments estimate irradiance from contemporaneous features. They do not establish future forecasting performance.

## Using the code

The table comes from the original report. The original CSVs are unavailable here, so the historical scores have not been independently reproduced.

* **analysis.ipynb** preserves the original exploratory code with outputs and machine metadata removed. It assumes intermediate files and notebook state. Some cells overwrite local CSVs. Use copies of your data if exploring the archive.
* **compare_regions.py** is a later reconstruction of the geographic comparison. It uses a common feature set across all five cities, keeps the rows supplied by the user, and leaves input files untouched. Differences in filtering, source data, and feature selection can change the scores.

For the comparison script, prepare five numeric CSVs from [NSRDB](https://nsrdb.nrel.gov/) for 2022. Remove metadata and units rows. Use the first row for column names. Include GHI and matching meteorological predictors with no missing values. Exclude other radiation measurements, derived targets, and index columns. Check the printed predictor list before interpreting results.

Save the files under `data/` as `SanFrancisco.csv`, `SanMateo.csv`, `Berkeley.csv`, `LosAngeles.csv`, and `SanDiego.csv`.

```sh
python -m pip install -r requirements.txt
python compare_regions.py data
```

The script fits each ensemble on an 80% random subset of its two training cities and evaluates it on the supplied San Francisco rows. San Francisco observations are excluded from fitting.
