# display_case
Client-server app for my display case

## Running separate instances

The server reads [endpoints.json](server/endpoints.json) at startup. The
default file keeps the original device addresses. For local simulators,
save the following example as `dev.json` outside the client directory.

```json
{
  "neopixel_url": "http://127.0.0.1:8080",
  "dcc_host": "127.0.0.1",
  "dcc_port": 12560,
  "origins": ["http://localhost:3000"]
}
```

With the [client built](client/README.md) and copied into `server/client`,
start the server from `server/` using your file's path.

```sh
DISPLAY_CASE_CONFIG=/path/to/dev.json uvicorn main:app --port 8001
```

In Docker, mount the file at `/server/endpoints.json` (read-only) to reuse
the same image. Use addresses reachable from inside the container.

The built client at `/client/index.html` calls its own origin by default.
For `npm start`, [client/.env.development](client/.env.development) points
to `http://localhost:8001`. To target a different API, set
`REACT_APP_API_URL` in `client/.env.development.local` or
`client/.env.production.local` before starting or building the client.
For cross-origin requests, include the browser's exact origin in `origins`.
Check the selected endpoints before opening the page, which sends DCC
commands on load.

Run the server tests from the repository root with
`python -m unittest discover -s server` and the client tests from `client/`
with `npm test`. Both suites mock device requests.
