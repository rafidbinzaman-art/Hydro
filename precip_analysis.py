Perfect. Here's a minimal but solid example you can push to GitHub in ~10 minutes. It shows:

· NetCDF handling (common in large-scale hydrology)
· Simple time series analysis
· Clear documentation and reproducibility

---

Step 1: Create a new public GitHub repository

Name it something like hydro-precip-analysis or large-scale-hydrology-demo.

---

Step 2: Add this Python script as precip_analysis.py

```python
"""
Precipitation analysis for large-scale hydrology.
Reads a sample NetCDF file (GPCP daily data) and computes basin-averaged rainfall.
"""

import numpy as np
import xarray as xr
import pandas as pd

def load_precip_data(nc_file):
    """Load precipitation NetCDF and return DataArray."""
    ds = xr.open_dataset(nc_file)
    precip = ds['precip']  # assumes variable name 'precip'
    return precip

def basin_average(precip, lat_min, lat_max, lon_min, lon_max):
    """Compute spatial average over a bounding box."""
    subset = precip.sel(lat=slice(lat_min, lat_max), lon=slice(lon_min, lon_max))
    # Weight by cosine of latitude (area weighting)
    weights = np.cos(np.deg2rad(subset.lat))
    avg = subset.weighted(weights).mean(dim=["lat", "lon"])
    return avg

def main():
    # Example: Amazon basin bounds
    lat_min, lat_max = -20, 2
    lon_min, lon_max = -75, -45

    # In a real case: nc_file = "gpcp_daily_2024.nc"
    # Here we generate dummy data for demo (to run without actual file)
    print("Demo mode: creating synthetic precipitation data")
    times = pd.date_range("2024-01-01", periods=30, freq="D")
    lats = np.linspace(-30, 10, 40)
    lons = np.linspace(-80, -40, 50)
    dummy_precip = xr.DataArray(
        np.random.gamma(2, 2, size=(30, 40, 50)),
        dims=["time", "lat", "lon"],
        coords={"time": times, "lat": lats, "lon": lons},
        name="precip"
    )
    
    avg_rain = basin_average(dummy_precip, lat_min, lat_max, lon_min, lon_max)
    print(f"Basin-averaged daily rainfall (mm/day):\n{avg_rain.values[:5]}...")
    print(f"Mean over period: {avg_rain.mean().values:.2f} mm/day")

if __name__ == "__main__":
    main()
```

---

Step 3: Add requirements.txt

```
xarray
numpy
pandas
netCDF4
```

---

Step 4: Add README.md

```markdown
# Large‑Scale Precipitation Analysis

Demo of computational hydrology skills:
- Load and subset gridded precipitation data (NetCDF)
- Latitude‑weighted spatial averaging over a basin
- Easily extendable to real GPCP / ERA5 data

## Run
```bash
pip install -r requirements.txt
python precip_analysis.py
```

Why this matters

Basin‑averaged rainfall is a key input for flood/drought forecasting and land surface models at continental scale.

```

---

## Step 5: Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: precipitation analysis demo"
git remote add origin https://github.com/yourusername/hydro-precip-analysis.git
git push -u origin main
```

Then paste that URL into the form. ✅

Why this works – It shows: NetCDF handling, spatial weighting (professional), reproducibility (requirements + README), and a clear hydrology application.
