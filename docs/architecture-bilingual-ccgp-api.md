# Architecture Notes: Building a Bilingual China Public Procurement (CCGP) Alternative-Data API & Remote MCP Server

China operates one of the world's largest statutory public procurement systems (`ccgp.gov.cn`), publishing tens of thousands of central-ministry, state-hospital, university-lab, and provincial notices every month. For **macro alternative-data researchers**, **OSINT analysts** tracking AI compute / semiconductor / healthcare fiscal capex, and **multinational distributor BD teams**, CCGP is a primary ground-truth dataset.

Yet consuming CCGP programmatically outside China typically fails on three fronts:
1. **Overseas datacenter `HTTP 403` blocks** on `ccgp.gov.cn` and `search.ccgp.gov.cn`.
2. **Unstructured Mandarin HTML tables** mixing units (`万元`, `亿元`, `元`) across 34 provincial templates.
3. **Embedded personal contact phones** in raw statutory HTML that create compliance headaches if ingested unredacted.

## Three Design Patterns Behind `penryrix/china-tenders-monitor`

### 1. Stateless Watermark Cursors (`sinceHours` & `SUMMARY.watermark`)
Most B2B teams and AI agents do not want a static archive dump — they want *"tell me only what is newly published since our last daily run"*. Instead of maintaining fragile server-side per-tenant cursors, each notice receives an immutable UTC `ingestedAt` timestamp at first ingestion, and every run emits `SUMMARY.watermark` (even when `0` new items match, returning `0` errors). Any number of downstream `n8n` schedules or MCP agents can poll concurrently with `"sinceHours": 26` or exact `"since": "<previous_watermark>"`.

### 2. Parse-Time Zero-PII Stripping + Bilingual Normalization
Personal contact names and phone numbers are dropped during HTML table extraction before persistence. Incremental batch LLM translation enriches every record with `titleEn`, `agencyEn`, and `sectorEn` (`Healthcare & Medical`, `IT, AI & Software`, `Energy & Utilities`, etc.), enabling English keyword queries (`"MRI"`, `"computing"`, `"solar"`) directly against Mandarin procurement notices while converting `万元` / `亿元` amounts into numeric `budgetCny` and `budgetUsdEst`.

### 3. Remote Streamable HTTP MCP Without Local Runtime
Registered in the **Official MCP Registry** as `io.github.Penrix/china-tenders-monitor`, the feed runs natively behind Apify's managed Streamable HTTP MCP endpoint (`https://mcp.apify.com/?actors=penryrix/china-tenders-monitor`), supporting standard MCP OAuth 2.1 and `Authorization: Bearer <APIFY_TOKEN>` with pay-per-event metering (`$3.50–$5.00 / 1,000` records, `$0` monthly subscription).
