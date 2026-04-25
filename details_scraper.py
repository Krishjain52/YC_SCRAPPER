from playwright.sync_api import sync_playwright
from utils import logger, polite_delay


def scrape_detail_page(url, page):
    logger.info(f"scraping -> {url}")

    try:
        page.goto(url, timeout=15000)
        page.wait_for_load_state("networkidle", timeout=15000)
    except Exception as err:
        logger.warning(f"page load failed: {err}")
        return {
            "company_website": None,
            "linkedin_url": None,
            "founders": None,
        }

    website = None
    try:
        website = page.locator(
            "div.inline-block.group-hover\\:underline"
        ).first.inner_text().strip() or None
    except:
        pass

    linkedin = None
    try:
        el = page.locator("a[href*='linkedin.com/company/']").first
        linkedin = el.get_attribute("href")
    except:
        pass

    founders = []
    try:
        names = page.locator("div.text-xl.font-bold").all()
        titles = page.locator("div.text-gray-600").all()

        skip = {"founders", "team", "people", "about"}

        for i, n in enumerate(names):
            name = n.inner_text().strip()
            if not name or name.lower() in skip:
                continue

            title = None
            if i < len(titles):
                title = titles[i].inner_text().strip()
                if title and title.lower() in skip:
                    title = None

            founders.append(f"{name} ({title})" if title else name)

    except Exception as err:
        logger.warning(f"founder parse failed -> {err}")

    founders_str = ", ".join(founders) if founders else None

    return {
        "company_website": website,
        "linkedin_url": linkedin,
        "founders": founders_str,
    }


def scrape_all_details(companies, limit=50):
    results = {}

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context()
        page = ctx.new_page()

        subset = companies[:limit]

        for i, c in enumerate(subset):
            slug = c.get("slug")
            if not slug:
                continue

            url = f"https://www.ycombinator.com/companies/{slug}"
            logger.info(f"{i+1}/{len(subset)} -> {c.get('name')}")

            results[slug] = scrape_detail_page(url, page)

            polite_delay(2, 4)

        browser.close()

    return results


def merge_details(companies, details):
    out = []

    for c in companies:
        slug = c.get("slug")
        d = details.get(slug, {})

        out.append({
            "name": c.get("name"),
            "company_website": d.get("company_website"),
            "industry": c.get("industry"),
            "linkedin_url": d.get("linkedin_url"),
            "team_size": c.get("team_size"),
            "batch": c.get("batch"),
            "founders": d.get("founders"),
        })

    return out