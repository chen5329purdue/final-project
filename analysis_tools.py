"""Tools for the ERSSTv6 central North Atlantic comparison."""
import numpy as np
import xarray as xr

BANDS = {"South": (10, 28), "Middle": (30, 44), "North": (46, 60)}


def area_mean(sst):
    """Average valid grid cells over lat and lon, accounting for grid-cell area."""
    if not {"lat", "lon"}.issubset(sst.dims):
        raise ValueError("Expected lat and lon dimensions")
    weights = np.cos(np.deg2rad(sst.lat))
    return sst.weighted(weights).mean(("lat", "lon"))


def regional_series(sst):
    """Return area-weighted monthly temperatures for each band on a sorted grid."""
    return xr.concat(
        [area_mean(sst.sel(lat=slice(lo, hi))) for lo, hi in BANDS.values()],
        dim=xr.IndexVariable("band", list(BANDS)),
    )


def decade_trend(annual):
    """Fit independent OLS slopes along numeric year and return degrees per decade."""
    if "year" not in annual.dims or annual.sizes["year"] < 2:
        raise ValueError("At least two annual values are required")
    fit = annual.polyfit(dim="year", deg=1)
    return 10 * fit.polyfit_coefficients.sel(degree=1, drop=True)


def period_change(monthly):
    """Subtract the first ten-year mean from the last ten-year mean."""
    return (monthly.sel(time=slice("2016", "2025")).mean("time")
            - monthly.sel(time=slice("1982", "1991")).mean("time"))
