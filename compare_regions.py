"""Reimplementation of the senior project's two geographic transfer tests."""
import argparse
from pathlib import Path
import pandas as pd
from sklearn.ensemble import StackingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

DROP = ['Year','Month','Day','Minute','Cloud Fill Flag','Fill Flag','Ozone',
        'Asymmetry','Clearsky GHI','Clearsky DHI','Clearsky DNI','DHI','DNI']

def compare(folder):
    names = ['SanFrancisco','SanMateo','Berkeley','LosAngeles','SanDiego']
    data = {n: pd.read_csv(folder / (n + '.csv')).drop(columns=DROP, errors='ignore')
            for n in names}
    features = sorted(set.intersection(*(set(d.columns) for d in data.values())) - {'GHI'})
    if not features or any('GHI' not in d for d in data.values()):
        raise ValueError('All five files need GHI and shared numeric predictors.')
    print('Predictors used', features)
    test = data['SanFrancisco']
    for a, b in [('SanMateo','Berkeley'), ('LosAngeles','SanDiego')]:
        pool = pd.concat([data[a], data[b]], ignore_index=True)
        train, _ = train_test_split(pool, test_size=0.2, random_state=42)
        model = StackingRegressor(estimators=[
            ('linear', LinearRegression()),
            ('tree', DecisionTreeRegressor(max_depth=10, random_state=42))],
            final_estimator=LinearRegression())
        model.fit(train[features], train.GHI)
        pred = model.predict(test[features])
        print(a, b, 'MAE %.2f  RMSE %.2f  R2 %.3f' % (
            mean_absolute_error(test.GHI, pred),
            mean_squared_error(test.GHI, pred)**0.5, r2_score(test.GHI, pred)))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    compare(parser.parse_args().folder)
