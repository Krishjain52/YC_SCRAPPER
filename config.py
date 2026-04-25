ALGOLIA_URL = "https://45bwzj1sgc-dsn.algolia.net/1/indexes/*/queries"

ALGOLIA_HEADERS = {
    "x-algolia-agent": "Algolia for JavaScript (3.35.1); Browser; JS Helper (3.16.1)",
    "x-algolia-application-id": "45BWZJ1SGC",
    "x-algolia-api-key": "NzllNTY5MzJiZGM2OTY2ZTQwMDEzOTNhYWZiZGRjODlhYzVkNjBmOGRjNzJiMWM4ZTU0ZDlhYTZjOTJiMjlhMWFuYWx5dGljc1RhZ3M9eWNkYyZyZXN0cmljdEluZGljZXM9WUNDb21wYW55X3Byb2R1Y3Rpb24lMkNZQ0NvbXBhbnlfQnlfTGF1bmNoX0RhdGVfcHJvZHVjdGlvbiZ0YWdGaWx0ZXJzPSU1QiUyMnljZGNfcHVibGljJTIyJTVE",
}

ALGOLIA_BODY = {
    "requests": [
        {
            "indexName": "YCCompany_production",
            "params": (
                "facets=%5B%22batch%22%2C%22industries%22%5D"
                "&hitsPerPage=1000"
                "&query="
                "&tagFilters=%5B%22ycdc_public%22%5D"
            ),
        }
    ]
}

FIELDS = [
    "name",
    "batch",
    "industry",
    "team_size",
]

OUTPUT_CSV = "output/companies.csv"
OUTPUT_JSON = "output/companies.json"

BATCHES = [
    *[f"Summer {y}" for y in range(2005, 2027)],
    *[f"Winter {y}" for y in range(2006, 2027)],
    "Fall 2024", "Fall 2025",
    "Spring 2025", "Spring 2026",
    "Unspecified",
]