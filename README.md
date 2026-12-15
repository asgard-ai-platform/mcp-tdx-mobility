# MCP TDX Mobility

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdx-mobility)](https://pypi.org/project/mcp-tdx-mobility/)
[![Python versions](https://img.shields.io/pypi/pyversions/mcp-tdx-mobility)](https://pypi.org/project/mcp-tdx-mobility/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-tdx-mobility)](https://github.com/asgard-ai-platform/mcp-tdx-mobility/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-tdx-mobility)](https://github.com/asgard-ai-platform/mcp-tdx-mobility/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-tdx-mobility)](https://github.com/asgard-ai-platform/mcp-tdx-mobility/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-tdx-mobility)](https://github.com/asgard-ai-platform/mcp-tdx-mobility/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-tdx-mobility/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-tdx-mobility/actions/workflows/publish.yml)

[繁體中文](README.zh-TW.md)

MCP Server for [TDX (Transport Data eXchange, 運輸資料流通服務平臺)](https://tdx.transportdata.tw/) — **Last-Mile Mobility (Parking / Shared Bike / EV Charging)**.

Last-mile mobility infrastructure — parking lots and real-time availability, shared bike stations (YouBike etc.), EV charging stations. 32 tools.

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## What This Does

- **32 tools** exposed over MCP (stdio) that wrap the TDX (Transport Data eXchange) API
- Authenticates to TDX with OAuth2 client credentials (`TDX_CLIENT_ID` / `TDX_CLIENT_SECRET`)

### Use Cases

- **Find available parking** — `找停車位`
- **Find shared bikes** — `找 YouBike`
- **Find EV charger** — `找充電樁`

## Quick Start

### Install

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-tdx-mobility.git
```

Or clone and install locally:

```bash
git clone https://github.com/asgard-ai-platform/mcp-tdx-mobility.git
cd mcp-tdx-mobility
uv venv && source .venv/bin/activate
uv pip install -e .
```

### Configure

1. Register at [TDX Portal](https://tdx.transportdata.tw/register)
2. Go to **會員中心 → API 金鑰** to obtain your `Client ID` / `Client Secret`
3. Set environment variables:

```bash
cp .env.example .env
# Edit .env:
# TDX_CLIENT_ID=your_client_id
# TDX_CLIENT_SECRET=your_client_secret
```

### Run

```bash
python mcp_server.py
```

### Use with Claude Code

After installing, register the server with the entry point `mcp-tdx-mobility`:

```bash
claude mcp add --transport stdio tdx-mobility -e TDX_CLIENT_ID=your_client_id -e TDX_CLIENT_SECRET=your_client_secret -- mcp-tdx-mobility
```

### Use with Claude Desktop

Add to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "tdx-mobility": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-tdx-mobility.git", "mcp-tdx-mobility"],
      "env": {
        "TDX_CLIENT_ID": "your_client_id",
        "TDX_CLIENT_SECRET": "your_client_secret"
      }
    }
  }
}
```

## Tools (32)

This server exposes **32 tools** across the Last-Mile Mobility (Parking / Shared Bike / EV Charging) domain.

Run the server and use `tools/list` MCP method to enumerate them, or see [`mcp_server.py`](mcp_server.py) for the imported modules.

### Bike (4)

| Tool | Description |
|------|-------------|
| `get_bike_availability` | 取得公共自行車即時車位資料。支援附近查詢。 |
| `get_bike_station` | 取得公共自行車站點資料。支援附近查詢。 |
| `get_cycling_shape` | 取得自行車道線型 GIS 資料。 |
| `get_bike_historical` | 取得自行車歷史資料。Availability 需 date；Station 支援 date 或 s_date+e_date。 |

### Ev (9)

| Tool | Description |
|------|-------------|
| `get_ev_station` | 取得電動車充電站基本資料。 |
| `get_ev_charging_point` | 取得充電樁/充電點資料。 |
| `get_ev_charging_rate` | 取得充電費率。 |
| `get_ev_connector` | 取得充電接頭規格資料。 |
| `get_ev_connector_live_status` | 取得充電接頭即時狀態。 |
| `get_ev_operator` | 取得充電站營運業者。 |
| `get_ev_parking_rate` | 取得充電站停車費率。 |
| `get_ev_service_time` | 取得充電站服務時間。 |
| `get_ev_authority` | 取得電動車充電站業管機關。 |

### Parking (19)

| Tool | Description |
|------|-------------|
| `get_parking_car_park` | 取得路外停車場基本資料。支援依場域和附近查詢。 |
| `get_parking_car_park_to` | 取得場站周邊停車場（關聯停車場）。 |
| `get_parking_availability` | 取得路外停車場即時剩餘車位。 |
| `get_parking_rate` | 取得路外停車場費率。 |
| `get_parking_space` | 取得路外停車場車位資訊。 |
| `get_parking_entrance_exit` | 取得路外停車場出入口資料。 |
| `get_parking_facility` | 取得路外停車場設施資料。 |
| `get_parking_service_time` | 取得路外停車場服務時間。 |
| `get_parking_ticketing` | 取得路外停車場票證。 |
| `get_parking_operator` | 取得路外停車場業者資料。 |
| `get_parking_authority` | 取得停車業管機關。 |
| `get_parking_alert` | 取得停車場通阻資訊。 |
| `get_parking_news` | 取得停車場最新消息。 |
| `get_parking_offstreet_spot` | 取得路外停車格資料。 |
| `get_parking_offstreet_spot_availability` | 取得路外停車格即時狀態。 |
| `get_parking_onstreet_segment` | 取得路邊停車路段資料。resource: ParkingSegment(路段)/ParkingSegmentAvailability(即時)/ParkingSegmentRate(費率)/ParkingSegmentSpace(車位)/ParkingSegmentChargeTime(收費時段)。 |
| `get_parking_onstreet_spot` | 取得路邊停車格資料。支援附近查詢。 |
| `get_parking_onstreet_spot_availability` | 取得路邊停車格即時狀態。 |
| `get_parking_onstreet_spot_charge_time` | 取得路邊停車格收費時段。 |

## Testing

```bash
# E2E smoke test (requires real TDX credentials)
TDX_CLIENT_ID=xxx TDX_CLIENT_SECRET=yyy python tests/test_all_tools.py
```

## License

MIT — see [LICENSE](LICENSE)

## See Also

This server is one of several [scenario-focused TDX MCPs](https://github.com/asgard-ai-platform):

- [mcp-tdx-bus](https://github.com/asgard-ai-platform/mcp-tdx-bus) — 公車與客運
- [mcp-tdx-rail](https://github.com/asgard-ai-platform/mcp-tdx-rail) — 軌道運輸
- [mcp-tdx-tourism](https://github.com/asgard-ai-platform/mcp-tdx-tourism) — 觀光
- [mcp-tdx-traffic](https://github.com/asgard-ai-platform/mcp-tdx-traffic) — 路況與路網
- [mcp-tdx-mobility](https://github.com/asgard-ai-platform/mcp-tdx-mobility) — 停車/單車/充電
- [mcp-tdx-airport](https://github.com/asgard-ai-platform/mcp-tdx-airport) — 航空航運
- [mcp-tdx-meta](https://github.com/asgard-ai-platform/mcp-tdx-meta) — 綜合服務（GIS/MaaS/Geocoding 等）
