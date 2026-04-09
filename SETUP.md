# TradingView MCP Server — Local setup (NSE & BSE)

This project runs **on your laptop** as a [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server. It exposes tools for **Indian stock markets (NSE and BSE)**: screening, technical analysis, backtesting (Yahoo Finance), sentiment, and news.

**No GitHub or cloud hosting is required** to use the server—only Python, dependencies, and a client such as Claude Desktop.

---

## What you get

- **Exchanges:** NSE and BSE (TradingView market `india`).
- **Roughly 20 MCP tools** for screening, TA, volume, multi-timeframe and multi-agent analysis, backtests, Yahoo quotes, and market snapshot.
- **50+ technical indicators** (via TradingView TA + extended processing in code)—RSI, MACD, Bollinger Bands, moving averages, ADX, pivots, and more.
- **Resource:** `exchanges://list` lists supported exchanges.

---

## Prerequisites

| Requirement | Notes |
|-------------|--------|
| **Python** | 3.10 or newer |
| **uv** | Recommended for installing dependencies ([docs.astral.sh/uv](https://docs.astral.sh/uv/)) |
| **Claude Desktop** (or another MCP client) | To connect to the server over stdio |

---

## Step 1 — Install uv

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS / Linux:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verify:

```bash
uv --version
```

---

## Step 2 — Get the project on your machine

Copy or clone this repository into a folder on your PC, for example:

`C:\Users\YourName\tradingview-mcp-local` (Windows) or `~/tradingview-mcp-local` (macOS/Linux).

Open a terminal **in the project root** (the folder that contains `pyproject.toml` and `src/`).

---

## Step 3 — Install dependencies

From the project root:

```bash
uv sync
```

This creates a virtual environment (`.venv`) and installs packages from `pyproject.toml` / `uv.lock`.

**Optional editable install** (if you prefer invoking the package as `tradingview-mcp` from the venv):

```bash
uv pip install -e .
```

---

## Step 4 — Verify with test scripts

From the project root, with the venv active if you use one:

```bash
# NSE/BSE validators and coinlist checks
python test_bitget.py

# NSE wiring smoke test
python scripts/smoke_nse.py
```

You should see success output (smoke test may print a network warning if TradingView is unreachable—that is optional).

---

## Step 5 — Configure Claude Desktop

1. Quit Claude Desktop completely.
2. Open the config file:
   - **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`
   - **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
   - **Linux:** `~/.config/Claude/claude_desktop_config.json`
3. Add or merge an `mcpServers` entry. Replace paths with **your** project directory.

**Windows example** (direct Python + server script):

```json
{
  "mcpServers": {
    "tradingview-local": {
      "command": "C:\\Users\\YOUR_USERNAME\\tradingview-mcp-local\\.venv\\Scripts\\python.exe",
      "args": ["C:\\Users\\YOUR_USERNAME\\tradingview-mcp-local\\src\\tradingview_mcp\\server.py"],
      "cwd": "C:\\Users\\YOUR_USERNAME\\tradingview-mcp-local"
    }
  }
}
```

**macOS / Linux example:**

```json
{
  "mcpServers": {
    "tradingview-local": {
      "command": "/full/path/to/tradingview-mcp-local/.venv/bin/python",
      "args": ["/full/path/to/tradingview-mcp-local/src/tradingview_mcp/server.py"],
      "cwd": "/full/path/to/tradingview-mcp-local"
    }
  }
}
```

**Alternative:** use `uv run` so you do not hardcode the venv Python path:

```json
{
  "mcpServers": {
    "tradingview-local": {
      "command": "uv",
      "args": ["run", "python", "src/tradingview_mcp/server.py"],
      "cwd": "/full/path/to/tradingview-mcp-local"
    }
  }
}
```

On Windows, use the full path to `uv.exe` if Claude cannot find `uv` on `PATH`.

4. Save the file and start Claude Desktop again.
5. In a new chat, confirm the **tradingview-local** (or your chosen name) MCP server is connected.

---

## Step 6 — Run the server manually (optional)

For debugging, from the project root:

```bash
uv run python src/tradingview_mcp/server.py stdio
```

The default transport is stdio, which is what Claude Desktop uses.

---

## Usage examples (natural language in Claude)

Ask things like:

- "Show me the top 10 NSE gainers today."
- "Run `stock_analysis` for TCS on NSE, daily timeframe."
- "Multi-timeframe analysis for RELIANCE on BSE."
- "Backtest the RSI strategy on `TCS.NS` for one year."
- "Compare all strategies on `RELIANCE.NS` for two years."
- "What is Reddit sentiment for TCS?"
- "Get Yahoo price for INFY.NS."

**Symbols:**

- MCP tools: `exchange="nse"` or `"bse"`, symbols like `TCS` or `NSE:TCS`.
- Yahoo / backtests: `TCS.NS`, `RELIANCE.NS` (NSE); `TCS.BO` (BSE).

---

## MCP tools (reference)

| Tool | Purpose |
|------|---------|
| `top_gainers` | Top gainers by exchange and timeframe |
| `top_losers` | Top losers |
| `bollinger_scan` | Low BB width (squeeze) scan |
| `rating_filter` | Filter by Bollinger rating |
| `stock_analysis` | Full TA for one symbol |
| `consecutive_candles_scan` | Consecutive candle patterns |
| `advanced_candle_pattern` | Advanced candle patterns |
| `volume_breakout_scanner` | Volume + price breakout |
| `volume_confirmation_analysis` | Volume confirmation for one symbol |
| `smart_volume_scanner` | Volume + technical combo scan |
| `multi_agent_analysis` | Technical / sentiment / risk style debate |
| `multi_timeframe_analysis` | Multi-TF alignment |
| `market_sentiment` | Reddit sentiment |
| `financial_news` | RSS news |
| `combined_analysis` | TA + sentiment + news |
| `backtest_strategy` | Single-strategy backtest (Yahoo) |
| `compare_strategies` | Compare all strategies |
| `walk_forward_backtest_strategy` | Walk-forward / overfitting check |
| `yahoo_price` | Yahoo quote |
| `market_snapshot` | Market overview |

**Resource:** `exchanges://list` — supported exchanges (NSE, BSE).

---

## Troubleshooting

| Problem | What to try |
|---------|-------------|
| `uv` not found | Restart the terminal; add uv’s install directory to `PATH`. |
| Claude does not list tools | JSON syntax in config; correct `cwd`; full paths on Windows; restart Claude. |
| "No data" for a symbol | Check symbol and `exchange`; try another timeframe; confirm internet access. |
| Permission errors on Windows | Run Claude as normal user; ensure your user can read the project folder. |

---

## Environment variables

See `.env.example` for optional proxy or environment settings used by some services (e.g. HTTP clients).

---

## License

See `LICENSE` (MIT).
