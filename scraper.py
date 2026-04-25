import copy
import requests

from details_scraper import scrape_all_details, merge_details
from config import (
    ALGOLIA_URL,
    ALGOLIA_HEADERS,
    ALGOLIA_BODY,
    FIELDS,
    OUTPUT_CSV,
    OUTPUT_JSON,
    BATCHES,
)
from utils import logger, retry, clean_company, save_results, polite_delay


@retry(max_retries=3, delay=2)
def fetch_batch(batch):
    logger.info(f"fetching -> {batch}")

    body = copy.deepcopy(ALGOLIA_BODY)

    params = (
        "facets=%5B%22batch%22%2C%22industries%22%5D"
        "&hitsPerPage=1000"
        "&query="
        "&tagFilters=%5B%22ycdc_public%22%5D"
        f"&facetFilters=%5B%5B%22batch%3A{batch.replace(' ', '%20')}%22%5D%5D"
    )

    body["requests"][0]["params"] = params

    try:
        res = requests.post(
            ALGOLIA_URL,
            headers=ALGOLIA_HEADERS,   # ✅ correct
            json=body,
            timeout=10
)
        res.raise_for_status()
    except Exception as err:
        logger.warning(f"request failed for {batch}: {err}")
        raise

    data = res.json()
    hits = data["results"][0]["hits"]

    logger.info(f"{batch}: {len(hits)}")
    return hits


def fetch_all():
    all_hits = []
    seen = set()

    for batch in BATCHES:
        hits = fetch_batch(batch)

        if not hits:
            logger.warning(f"skip {batch}")
            continue

        for h in hits:
            cid = h.get("id")
            if cid and cid not in seen:
                seen.add(cid)
                all_hits.append(h)

        logger.info(f"total -> {len(all_hits)}")
        polite_delay(1, 2)

    return all_hits


def process(raw_hits):
    out = []
    for r in raw_hits:
        try:
            out.append(clean_company(r, FIELDS))
        except Exception as err:
            logger.warning(f"skip {r.get('name')} -> {err}")
    return out


def main():
    logger.info("starting scraper")

    raw_hits = fetch_all()
    if not raw_hits:
        logger.error("no data fetched")
        return

    companies = process(raw_hits)

    details = scrape_all_details(companies, limit=200)
    companies = merge_details(companies, details)

    save_results(companies, OUTPUT_CSV, OUTPUT_JSON)

    logger.info("done")


if __name__ == "__main__":
    main()