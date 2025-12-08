# FIRMS Fire Analytics 🔥🌍

A Python tool for downloading and analyzing **NASA FIRMS Active Fire Data**.

This script:
- Checks your FIRMS MAP_KEY validity  
- Fetches dataset availability  
- Lets the user choose a satellite sensor  
- Lets the user enter a custom geographic bounding box  
- Lets the user enter a custom day range  
- Downloads fire detections for the selected area  
- Filters **high-confidence** fire points  
- Saves all results to CSV

Built for learning APIs, geospatial data handling, and practical Python data processing.

---

## ✨ Features

- ✔ Check FIRMS MAP_KEY status  
- ✔ Download dataset availability (`data_availability`)  
- ✔ Interactive user input (sensor, coordinates, day range)  
- ✔ Download active fires for any region  
- ✔ Filter high-confidence fires (`confidence = 'h'`)  
- ✔ Save results as CSV (UTF-8-SIG for Excel support)  
- ✔ Default sensors included:
  - VIIRS_SNPP_NRT  
  - VIIRS_NOAA20_NRT  
  - MODIS_NRT  

---

## 📦 Project Structure

.
├── firms_program.py
├── README.md
└── (generated CSV files)

---

## 🔧 Installation

Install the required Python modules:

```bash
pip install requests pandas
🔑 Get Your MAP_KEY
You must obtain a MAP_KEY from NASA FIRMS:

👉 https://firms.modaps.eosdis.nasa.gov/api/map_key

After logging in, copy your MAP_KEY and put it in the script:

python
Copy code
map_key = "YOUR_MAP_KEY_HERE"
⚠️ IMPORTANT:
Before uploading to GitHub, replace your real MAP_KEY with "YOUR_MAP_KEY_HERE".

🌍 Geographic Area Input
The script will ask you to enter:

Satellite sensor number

Coordinates in bounding box format:

Copy code
west,south,east,north
Example (Iran):

Copy code
44,25,63,40
Day range (e.g. 3 for last 3 days)

Example run:

rust
Copy code
Available Satellite Sensors:
1 -> VIIRS_SNPP_NRT
2 -> VIIRS_NOAA20_NRT
3 -> MODIS_NRT
Select the desired sensor number: 1

Enter coordinates (example: "44.0,25.0,63.0,40.0"): 44,25,63,40

Enter day range (example: 3): 3
▶️ Running the Program
Simply run:

bash
Copy code
python firms_program.py
If MAP_KEY is valid, the script will:

Fetch data availability

Ask for user inputs

Download fire detections

Filter high-confidence fires

Save the results

📊 Output Files
After running, these CSV files will be created:

File	Description
availability_data.csv	Available FIRMS datasets and date ranges
area_fires_data.csv	All fire points for selected region
fires_high_confidence.csv	Only high-confidence detections (confidence = 'h')

All files are saved with:

ini
Copy code
encoding="utf-8-sig"
so they open correctly in Excel.

🧠 Function Overview
check_map_key_status(map_key)
Checks if MAP_KEY is valid.
Returns API usage info (limit, current usage, interval).

get_data_availability(map_key)
Fetches dataset min/max dates from FIRMS.
Returns a DataFrame.

get_area_fires(map_key, source, area_coords, day_range)
Downloads active fire points for the selected bounding box and days.
Returns a DataFrame.

ask_user_inputs()
Interactively collects:

Satellite sensor

Coordinates

Day range

Validates all inputs and returns them safely.

High Confidence Filter
The script keeps only reliable fire detections:

python
Copy code
filtered_df = area_df[area_df['confidence'] == 'h']
Saved as:

Copy code
fires_high_confidence.csv
📈 Possible Improvements
Add map visualization (Folium, Matplotlib, Kepler.gl)

Add GUI or web interface

Extend filtering options

Multi-sensor analysis

Automation (daily cron jobs)

📄 License
MIT License – Free to use, modify and distribute