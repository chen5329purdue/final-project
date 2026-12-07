# Central North Atlantic sea surface warming, 1982–2025

Which of three latitude bands between 50°W and 20°W warmed fastest? The middle band (30–44°N) had the largest estimated trend, 0.262 °C per decade.

The included `central_atlantic.nc` contains monthly NOAA ERSSTv6 sea surface temperatures (°C) for January 1982–December 2025 and grid centers from 10°N to 60°N and 50°W to 20°W. [NOAA PSL source data](https://downloads.psl.noaa.gov/Datasets/noaa.ersst.v6/sst.mnmean.nc)

Using Python 3.12, run these commands from this folder:

    python -m pip install -r requirements.txt
    python -m pytest -q
    python -m jupyter notebook final_analysis.ipynb

Run all cells to reproduce the analysis and figures.
