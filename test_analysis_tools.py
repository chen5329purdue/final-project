import numpy as np
import pandas as pd
import pytest
import xarray as xr
from analysis_tools import area_mean, decade_trend, period_change, regional_series


def test_area_weighting():
    sst = xr.DataArray([[0.], [3.]], coords={"lat": [0., 60.], "lon": [0.]}, dims=("lat", "lon"))
    assert float(area_mean(sst)) == pytest.approx(1.0)


def test_invalid_input():
    with pytest.raises(ValueError, match="lat and lon"):
        area_mean(xr.DataArray([1, 2], dims="time"))


def test_vectorized_trend():
    annual = xr.DataArray([[1, 2, 3], [3, 3, 3]], dims=("band", "year"),
                          coords={"year": [2000, 2001, 2002]})
    np.testing.assert_allclose(decade_trend(annual), [10, 0], atol=1e-10)


def test_period_change():
    dates = pd.to_datetime(["1982-01-01", "2025-01-01"])
    monthly = xr.DataArray([3., 5.], dims="time", coords={"time": dates})
    assert float(period_change(monthly)) == 2.


def test_regional_slices():
    data = xr.DataArray([[3.], [5.], [7.]], dims=("lat", "lon"),
                        coords={"lat": [10, 30, 46], "lon": [320]})
    np.testing.assert_allclose(regional_series(data), [3, 5, 7])
