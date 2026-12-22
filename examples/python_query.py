"""Minimal Python example for querying China Government Tenders (CCGP Bilingual API)."""

import os
from apify_client import ApifyClient


def main() -> None:
    token = os.environ["APIFY_TOKEN"]
    client = ApifyClient(token)

    run_input = {
        "scopes": ["central", "provincial"],
        "noticeTypes": ["open_tender", "award"],
        "keywords": ["hospital", "medical"],
        "provinces": [],
        "minBudgetCny": 500000,
        "maxNotices": 20,
        "includeDetails": True,
    }

    run = client.actor("penryrix/china-tenders-monitor").call(run_input=run_input)
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        print(
            f"[{item.get('publishedAt')}] ({item.get('provinceEn')}) "
            f"${item.get('budgetUsdEst') or 0:,.0f} | {item.get('sectorEn')} | "
            f"{item.get('titleEn') or item.get('title')}"
        )


if __name__ == "__main__":
    main()
