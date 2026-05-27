# OpenGeo Data Visualization Project

This project reads location names from a text file, uses a geocoding API to retrieve location data, stores the results in a SQLite cache, and visualizes the locations on an OpenStreetMap map.

## Project Flow

where.data → geoload.py → geodata.sqlite → geodump.py → where.js → where.html

## Files

- `where.data` - input file containing location names
- `geoload.py` - reads locations, calls the API, and stores geodata in SQLite
- `geodump.py` - reads saved geodata and generates `where.js`
- `where.js` - generated JavaScript data used by the map
- `where.html` - displays the locations on a map using Leaflet and OpenStreetMap

## How to Run

1. Add locations to `where.data`
2. Run:

```bash
python geoload.py
Run:
python geodump.py
Open where.html in a browser

After creating `README.md`, run:

```bash
git status