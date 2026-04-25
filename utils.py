import time
import random
import logging
import csv
import json
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)


def retry(max_retries=3, delay=2):
    def deco(func):
        def run(*args, **kwargs):
            for i in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as err:
                    logger.warning(f"retry {i+1}/{max_retries} failed -> {err}")

                    if i == max_retries - 1:
                        logger.error("giving up after retries")
                        return None

                    time.sleep(delay * (i + 1))
        return run
    return deco


def polite_delay(a=1.5, b=3.5):
    t = random.uniform(a, b)
    logger.info(f"sleeping {round(t,1)}s")
    time.sleep(t)


def convert_timestamp(ts):
    if not ts:
        return None
    try:
        return datetime.utcfromtimestamp(ts).strftime("%Y-%m-%d")
    except:
        return None


def clean_company(raw, fields):
    out = {}

    for f in fields:
        v = raw.get(f)

        if isinstance(v, list):
            v = ", ".join(map(str, v))

        if isinstance(v, str):
            v = v.strip() or None

        out[f] = v

    slug = raw.get("slug")
    out["slug"] = slug

    if slug:
        out["detail_url"] = f"https://www.ycombinator.com/companies/{slug}"
    else:
        out["detail_url"] = None

    return out


def save_results(data, csv_path, json_path):
    if not data:
        logger.warning("nothing to save")
        return

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    logger.info(f"saved {len(data)} -> {json_path}")

    cols = list(data[0].keys())
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=cols)
        writer.writeheader()
        writer.writerows(data)

    logger.info(f"saved {len(data)} -> {csv_path}")