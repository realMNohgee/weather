# weather
![CI](https://github.com/realMNohgee/weather/actions/workflows/ci.yml/badge.svg) ![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg) ![License](https://img.shields.io/badge/license-MIT-blue.svg)

Terminal weather from wttr.in. Get current conditions and multi-day forecasts with ANSI-colored output. Temperature color coding makes it easy to read at a glance. Zero dependencies, pure Python stdlib.

## Features

- **Current conditions** — temperature, feels-like, humidity, wind, visibility, pressure, UV index
- **3-day forecast** — highs, lows, conditions, sunrise/sunset
- **ANSI color coding** — temperatures colored by range (red=hot, orange=warm, yellow=mild, cyan=cool, blue=cold)
- **Auto-detect location** — omit `--location` to detect by IP
- **Unit switching** — `--units metric` or `--units imperial`
- **JSON output** — raw wttr.in JSON with `--json`

## Install

```bash
git clone git@github.com:realMNohgee/weather.git
cd weather
python3 weather.py
```

## Usage

```bash
# Auto-detect location
python3 weather.py

# Specific city
python3 weather.py --location "London"

# With state/country
python3 weather.py --location "San Francisco, CA"

# ZIP code
python3 weather.py --location 90210

# Fahrenheit
python3 weather.py --location "New York" --units imperial

# Extended forecast
python3 weather.py --location "Tokyo" --forecast

# Raw JSON
python3 weather.py --location "Berlin" --json

# One-liner (current only)
python3 weather.py --location "Paris" --detail 0
```

## Example Output

```
  🌤  Weather for San Francisco, United States of America
  ──────────────────────────────────────────────────
  Currently:  18°C  (feels like 17°C)
             Partly cloudy
             💧 Humidity: 72%   🌬 Wind: 15 km/h WNW
             👁 Visibility: 16 km   🔽 Pressure: 1018 mb   ☀ UV: 5
  ──────────────────────────────────────────────────
  2025-07-22  21°C / 14°C  Partly cloudy
             🌅 Sunrise: 06:05 AM  🌇 Sunset: 08:28 PM
  2025-07-23  23°C / 15°C  Sunny
             🌅 Sunrise: 06:06 AM  🌇 Sunset: 08:27 PM
  2025-07-24  20°C / 13°C  Overcast
             🌅 Sunrise: 06:07 AM  🌇 Sunset: 08:26 PM
  ──────────────────────────────────────────────────
  Data: wttr.in
```

## Requirements

- Python 3.9+
- No external dependencies (stdlib only)
- Internet connection (queries wttr.in)

## License

MIT

---

🔗 [Find more tools on Hermtica](https://hermtica.com/tools/weather)
