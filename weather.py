#!/usr/bin/env python3
"""
weather — Terminal weather from wttr.in.
Zero dependencies, stdlib only. ANSI-colored output.
"""
import argparse
import json
import sys
import urllib.request
import urllib.parse


# ── ANSI color codes ─────────────────────────────────────────────────────────

class Colors:
    RED = '\033[91m'
    ORANGE = '\033[38;5;208m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RESET = '\033[0m'

    @staticmethod
    def temp_f(temp_f: float) -> str:
        """Color temperature in Fahrenheit."""
        if temp_f > 90:
            return f"{Colors.RED}{temp_f}°F{Colors.RESET}"
        elif temp_f >= 70:
            return f"{Colors.ORANGE}{temp_f}°F{Colors.RESET}"
        elif temp_f >= 50:
            return f"{Colors.YELLOW}{temp_f}°F{Colors.RESET}"
        elif temp_f >= 32:
            return f"{Colors.CYAN}{temp_f}°F{Colors.RESET}"
        else:
            return f"{Colors.BLUE}{temp_f}°F{Colors.RESET}"

    @staticmethod
    def temp_c(temp_c: float) -> str:
        """Color temperature in Celsius."""
        if temp_c > 32:
            return f"{Colors.RED}{temp_c}°C{Colors.RESET}"
        elif temp_c >= 21:
            return f"{Colors.ORANGE}{temp_c}°C{Colors.RESET}"
        elif temp_c >= 10:
            return f"{Colors.YELLOW}{temp_c}°C{Colors.RESET}"
        elif temp_c >= 0:
            return f"{Colors.CYAN}{temp_c}°C{Colors.RESET}"
        else:
            return f"{Colors.BLUE}{temp_c}°C{Colors.RESET}"


# ── Shared argument parser ───────────────────────────────────────────────────

def add_format_arg(parser: argparse.ArgumentParser):
    parser.add_argument('--format', choices=['json', 'text'], default='text',
                        help='Output format (default: text)')


# ── Weather data fetching ────────────────────────────────────────────────────

def fetch_weather_json(location: str = '', units: str = 'metric') -> dict:
    """Fetch weather data from wttr.in in JSON format."""
    if location:
        loc = urllib.parse.quote(location)
    else:
        loc = ''

    url = f"https://wttr.in/{loc}?format=j1"

    req = urllib.request.Request(url, headers={'User-Agent': 'curl/7.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode('utf-8'))


def fetch_weather_text(location: str = '', detail: int = 2, units: str = 'metric') -> str:
    """Fetch weather data from wttr.in in text format."""
    if location:
        loc = urllib.parse.quote(location)
    else:
        loc = ''

    # wttr.in format: ?format=4 gives a one-liner
    # For detail levels: use ?0 (current only), ?1 (today), ?2 (today+tomorrow), ?3 (today+2 days), ?4 (today+3 days)
    url = f"https://wttr.in/{loc}?{units}&F"

    if detail == 0:
        url = f"https://wttr.in/{loc}?format=%l:+%c+%t+%w+%h&{units}"
    elif detail == 1:
        url = f"https://wttr.in/{loc}?1&{units}&F"
    else:
        url = f"https://wttr.in/{loc}?{units}&F"

    req = urllib.request.Request(url, headers={'User-Agent': 'curl/7.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode('utf-8')


# ── Output formatters ────────────────────────────────────────────────────────

def format_weather_text(data: dict, units: str) -> str:
    """Format weather data as colored text output."""
    lines = []

    current = data.get('current_condition', [{}])[0]
    nearest = data.get('nearest_area', [{}])[0]
    request_info = nearest.get('areaName', [{}])[0] if nearest.get('areaName') else {}

    location_name = request_info.get('value', 'Unknown')
    country = nearest.get('country', [{}])[0].get('value', '') if nearest.get('country') else ''

    # Header
    header = f"  {Colors.BOLD}🌤  Weather for {location_name}"
    if country:
        header += f", {country}"
    header += f"{Colors.RESET}"
    lines.append(header)

    # Current conditions
    temp_c = int(current.get('temp_C', 0)) if current.get('temp_C') else 0
    temp_f = int(current.get('temp_F', 0)) if current.get('temp_F') else 0
    feels_like_c = int(current.get('FeelsLikeC', 0)) if current.get('FeelsLikeC') else 0
    humidity = current.get('humidity', 'N/A')
    wind_speed = current.get('windspeedKmph', 'N/A')
    wind_dir = current.get('winddir16Point', 'N/A')
    weather_desc = current.get('weatherDesc', [{}])[0].get('value', 'N/A')
    visibility = current.get('visibility', 'N/A')
    pressure = current.get('pressure', 'N/A')
    uv_index = current.get('uvIndex', 'N/A')

    # Current temp line
    if units == 'imperial':
        temp_str = Colors.temp_f(temp_f)
        feels_str = Colors.temp_f(feels_like_c * 9 / 5 + 32)
    else:
        temp_str = Colors.temp_c(temp_c)
        feels_str = Colors.temp_c(feels_like_c)

    lines.append(f"  {'─' * 50}")
    lines.append(f"  {Colors.BOLD}Currently:{Colors.RESET}  {temp_str}  {Colors.DIM}(feels like {feels_str}){Colors.RESET}")
    lines.append(f"           {Colors.CYAN}{weather_desc}{Colors.RESET}")
    lines.append(f"           💧 Humidity: {humidity}%   🌬 Wind: {wind_speed} km/h {wind_dir}")
    lines.append(f"           👁 Visibility: {visibility} km   🔽 Pressure: {pressure} mb   ☀ UV: {uv_index}")
    lines.append(f"  {'─' * 50}")

    # Forecast
    forecast = data.get('weather', [])
    for day in forecast[:3]:
        date = day.get('date', '')
        max_c = int(day.get('maxtempC', 0))
        min_c = int(day.get('mintempC', 0))
        max_f = int(day.get('maxtempF', 0))
        min_f = int(day.get('mintempF', 0))
        sunrise = day.get('astronomy', [{}])[0].get('sunrise', '--:--')
        sunset = day.get('astronomy', [{}])[0].get('sunset', '--:--')
        hourly = day.get('hourly', [])

        # Get general condition for the day
        conditions = [h.get('weatherDesc', [{}])[0].get('value', '') for h in hourly]
        main_condition = max(set(conditions), key=conditions.count) if conditions else 'N/A'

        if units == 'imperial':
            temps = f"{Colors.temp_f(max_f)} / {Colors.temp_f(min_f)}"
        else:
            temps = f"{Colors.temp_c(max_c)} / {Colors.temp_c(min_c)}"

        lines.append(f"  {Colors.BOLD}{date}{Colors.RESET}  {temps}  {Colors.CYAN}{main_condition}{Colors.RESET}")
        lines.append(f"           🌅 Sunrise: {sunrise}  🌇 Sunset: {sunset}")

    lines.append(f"  {'─' * 50}")
    lines.append(f"  {Colors.DIM}Data: wttr.in{Colors.RESET}")

    return "\n".join(lines)


def format_json_output(data: dict) -> str:
    """Format weather as JSON."""
    return json.dumps(data, indent=2, default=str)


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description='weather — Terminal weather from wttr.in',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='Hermtica marketplace: https://hermtica.com/tools/weather'
    )
    parser.add_argument('--location', default='',
                        help='City name or ZIP code (omit for auto-detect by IP)')
    parser.add_argument('--detail', type=int, choices=[0, 1, 2, 3, 4], default=2,
                        help='wttr.in detail level: 0=current only, 1=today, 2=today+tomorrow, '
                             '3=today+2 days, 4=today+3 days (default: 2)')
    parser.add_argument('--forecast', action='store_true',
                        help='Show detailed forecast (equivalent to --detail 3)')
    parser.add_argument('--units', choices=['metric', 'imperial'], default='metric',
                        help='Temperature units (default: metric)')
    parser.add_argument('--json', action='store_true',
                        help='Output raw JSON from wttr.in')
    add_format_arg(parser)

    args = parser.parse_args()

    detail = args.detail
    if args.forecast:
        detail = max(detail, 3)

    try:
        if args.json or args.format == 'json':
            data = fetch_weather_json(args.location, args.units)
            print(format_json_output(data))
        else:
            data = fetch_weather_json(args.location, args.units)
            print(format_weather_text(data, args.units))
    except urllib.error.URLError as e:
        print(f"Error: Could not connect to wttr.in: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
