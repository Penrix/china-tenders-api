# China Government Tenders API & MCP Server (CCGP Bilingual JSON)

Access official **Chinese Central & Provincial Government Procurement Tenders** (`ccgp.gov.cn`) as clean **bilingual English + Chinese JSON** — with parsed **CNY & USD budgets**, **English-translated titles, agencies & industry sectors**, **34 provinces**, and **bid deadlines** — without managing Chinese residential proxies or fighting overseas `HTTP 403` blocks.

> **Live Hosted API & Remote MCP Server (Pay-Per-Event, `$0` monthly commitment):**  
> - **Apify Store:** **https://apify.com/penryrix/china-tenders-monitor**  
> - **Official MCP Registry ID:** `io.github.Penrix/china-tenders-monitor` | **Docs & Badge:** **https://penrix.github.io/china-tenders-monitor/**

Built for **China macro / alternative-data & OSINT researchers** (quantifying real Chinese state, university & hospital capex across **AI compute clusters, semiconductors, medical equipment, and grid storage**), **multinational distributor BD teams**, and **n8n / Claude / Cursor MCP builders**.

---

## Why This Exists

If you try to query `http://www.ccgp.gov.cn` from AWS, GCP, Azure, or European/US cloud servers, CCGP returns **`HTTP 403 Forbidden`** (or anti-bot blocks on `search.ccgp.gov.cn`). On top of geo-blocking, raw notices are Chinese-only unstructured HTML tables using mixed units (`万元`, `亿元`, `元`).

**`penryrix/china-tenders-monitor`** solves this cleanly:
- **Zero Overseas 403 Geo-Blocks**: Continuously refreshed rolling snapshot across all 8 CCGP channels (`central` & `provincial` × `open_tender`, `award`, `transaction`, `correction`).
- **Bilingual English + Chinese**: Every record includes `titleEn`, `agencyEn`, and `sectorEn` alongside the original Chinese text — search directly using English keywords (`"medical"`, `"hospital"`, `"MRI"`, `"solar"`, `"battery"`, `"server"`, `"AI"`).
- **Normalized Budgets (`CNY` & `~USD`)**: Converts `￥256.28万元` → `budgetCny: 2562800.0`, `budgetUsdEst: 353489.66`.
- **Zero-PII Statutory Compliance**: Strictly parses publicly mandated procurement disclosures and omits personal contact names and phone numbers.
- **Pay-Per-Event**: `$5.00 → $3.50 / 1,000` normalized tenders (no `$49+/mo` SaaS subscription lock-in).

---

## Quick Start

### 1. Python (`apify-client`)
See [`examples/python_query.py`](examples/python_query.py):

```bash
pip install apify-client
export APIFY_TOKEN="your_apify_api_token"
python examples/python_query.py
```

### 2. Claude Desktop / Cursor / Windsurf MCP Server (Verified Live)
Tested end-to-end via Apify's official MCP server (`initialize` → `tools/list` → `tools/call` exposing `penryrix--china-tenders-monitor`):

**Option A — Remote Streamable HTTP MCP URL (Zero local install):**
```text
https://mcp.apify.com/?actors=penryrix/china-tenders-monitor
```
*(Authenticate with header `Authorization: Bearer YOUR_APIFY_TOKEN`.)*

**Option B — Local Stdio Config (`examples/mcp_config.json`):**
```json
{
  "mcpServers": {
    "china-tenders": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "penryrix/china-tenders-monitor"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### 3. Stateless Daily Incremental Monitor (`sinceHours` & `watermark`)
Schedule this Actor daily on Apify Schedules (or n8n/cron) with `"sinceHours": 24` to receive **only newly added tenders** without duplicate alerts or shared-state conflicts across parallel teams. Every run writes `SUMMARY.watermark` (ISO-8601 UTC) so exact cursor chaining (`"since": "<previous_watermark>"`) works cleanly even on quiet windows (`0` items, `0` errors):

```bash
curl -X POST "https://api.apify.com/v2/acts/penryrix~china-tenders-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "scopes": ["central", "provincial"],
    "noticeTypes": ["open_tender", "award"],
    "keywords": ["hospital", "medical"],
    "minBudgetCny": 500000,
    "sinceHours": 24,
    "maxNotices": 50
  }'
```

### 4. n8n / Make Automation (`examples/n8n_daily_china_tenders_slack.json`)
Import the ready-to-use workflow [`examples/n8n_daily_china_tenders_slack.json`](examples/n8n_daily_china_tenders_slack.json) into n8n (set `APIFY_TOKEN` and `SLACK_WEBHOOK_URL`) to pipe daily ¥1M+ Chinese AI, hospital, and energy tenders directly into Slack, Notion, HubSpot, or Google Sheets. See [`docs/architecture-bilingual-ccgp-api.md`](docs/architecture-bilingual-ccgp-api.md) for stateless watermark chaining details.

---

## Sample Output (Live Bilingual JSON)

See [`examples/sample_output.json`](examples/sample_output.json):

```json
{
  "tenderId": "t20261222_27922187",
  "scope": "provincial",
  "noticeType": "award",
  "titleEn": "Fourth Affiliated Hospital of Zhejiang University School of Medicine 2027 Operating Room Consumables Procurement - Award Announcement",
  "title": "浙江求是招标代理有限公司关于浙江大学医学院附属第四医院2027年度手术室辅料用品采购中标结果公告",
  "sectorEn": "Healthcare & Medical",
  "agencyEn": "Fourth Affiliated Hospital of Zhejiang University School of Medicine",
  "agency": "浙江大学医学院附属第四医院",
  "province": "浙江",
  "provinceEn": "Zhejiang",
  "budgetCny": 629845.0,
  "budgetUsdEst": 86875.17,
  "publishedAt": "2026-12-22 11:10",
  "sourceUrl": "http://www.ccgp.gov.cn/cggg/dfgg/zbgg/202612/t20261222_27922187.htm"
}
```

---

## Global Procurement & B2B Intelligence Suite

All endpoints share clean flat JSON schemas and Pay-Per-Event pricing on Apify Store:
- **China Government Tenders (CCGP Bilingual):** https://apify.com/penryrix/china-tenders-monitor
- **European Union Public Tenders (TED Europa v3):** https://apify.com/penryrix/eu-ted-tenders-monitor
- **US Federal Contracts & Grants (USASpending + Grants.gov):** https://apify.com/penryrix/us-federal-contracts-grants-monitor
- **US SEC Form D Startup Funding (EDGAR XML):** https://apify.com/penryrix/sec-form-d-funding-monitor
- **Prediction Markets Cross-Arb (Polymarket + Kalshi):** https://apify.com/penryrix/prediction-markets-cross-arb

## License

MIT (examples & integration templates). Public statutory procurement notices sourced from CCGP (`ccgp.gov.cn`) with personal contact fields excluded.
