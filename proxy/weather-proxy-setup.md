# Sol Obscura Weather Proxy Setup

Run the local weather proxy before opening OBS weather panels.

## Why this exists

The weather gateway at `http://192.168.4.48/get_livedata_info` does not send CORS headers, so browser-based widgets cannot fetch it directly.

The proxy reads gateway data on your LAN and re-serves it on localhost with CORS enabled:

- Widget URL: `http://127.0.0.1:8787/weather`
- Gateway URL: `http://192.168.4.48/get_livedata_info`

## Start the proxy (Windows)

From the `Panels/proxy` folder:

```bat
start-weather-proxy.bat
```

Or:

```bat
python weather-proxy.py
```

You should see:

`Weather proxy listening on http://127.0.0.1:8787/weather`

## Quick test

In another terminal:

```bat
curl http://127.0.0.1:8787/weather
```

You should get JSON with `common_list`, `wh25`, etc.

## OBS usage

1. Start the proxy first.
2. Add weather widget HTML files as Browser Sources.
3. If any panel shows `Dades no disponibles`, verify:
   - proxy process is still running
   - gateway is reachable on your LAN
   - `http://127.0.0.1:8787/weather` opens in a browser on the OBS machine
