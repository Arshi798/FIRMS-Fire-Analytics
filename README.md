# FIRMS Fire Data Downloader 🔥

This project is a Python tool for downloading **active fire data** from the NASA **FIRMS API**.  
It checks MAP_KEY status, retrieves dataset availability, fetches fire data for a geographic area (default: Iran), filters high-confidence detections, and saves everything as CSV.

---

## ✨ Features

- Check FIRMS MAP_KEY status  
- Retrieve dataset availability (`data_availability`)  
- Download fire points for a selected area  
- Filter high-confidence detections (`confidence = 'h'`)  
- Save all outputs as CSV (`utf-8-sig` encoding for Excel)  
- Default geographic bounding box: **Iran**

---

## 📂 Project Structure


---

## 🚀 Installation

Install required libraries:

```bash
pip install requests pandas
🔑 Get Your MAP_KEY

Go to:
https://firms.modaps.eosdis.nasa.gov/api/map_key
After login, copy your MAP_KEY and place it here in the script:
map_key = "YOUR_MAP_KEY_HERE"
## 🌍 Geographic Area (Default: Iran)

This script fetches fire data based on a geographic bounding box.

**Default region: Iran**

Bounding box:
▶️ How to Run

Simply execute:

python firms_program.py


If MAP_KEY is valid, the following CSV files will be generated:

File	Description
availability_data.csv	Dataset min/max dates
area_fires_data.csv	All detected fire points
iran_fires_high_conf.csv	Only high-confidence fires

All CSV files use UTF-8-SIG encoding for proper Excel display.

🧠 Function Overview
check_map_key_status(map_key)

Checks MAP_KEY health and prints:

Transaction limit

Current transaction count

Transaction interval

Returns a pandas.Series.

get_data_availability(map_key)

Downloads the availability CSV for all FIRMS datasets.
Returns a pandas.DataFrame.

get_area_fires(map_key, source, area_coords, day_range)

Downloads fire detections for the selected area.

Defaults:

source="VIIRS_SNPP_NRT"
area_coords="44,25,63,40"   # Iran
day_range=3                 # Last 3 days


Returns a pandas.DataFrame.

High-Confidence Filter

The script extracts only the reliable detections:

filtered_df = area_data_frame[
    area_data_frame['confidence'] == 'h'
]


And saves them as:

iran_fires_high_conf.csv

📈 Future Improvements

Add map visualization (heatmap, folium, matplotlib)

Add CLI or UI for selecting countries

Automate filtering & daily updates

Support multiple sensors (MODIS, VIIRS, NOAA20)
📄 License

MIT License – You are free to use, modify and improve this project.

