# Capterra Scraper API

Scrape Capterra with a JSON API. This repo has working Python examples for DataGuru's Capterra scraper APIs: Capterra Software Details and Capterra Software Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0022 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Capterra APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Capterra Software Details](#capterra-software-details) | Get a software product's Capterra profile from its URL, including ratings and rating breakdown, review sentiment, pricing plans, pros and cons, features, integrations, alternatives, support and deployment options, reviewer demographics, FAQs and recent reviews. | $0.0022 | [https://dataguru.cc/apis/capterra-software-details/](https://dataguru.cc/apis/capterra-software-details/) |
| [Capterra Software Search](#capterra-software-search) | Search Capterra by keyword or category URL and get the ranked software in the best matching category with ratings, review counts, rating breakdowns, vendors, descriptions, pricing and free trial flags, and related categories. | $0.0022 | [https://dataguru.cc/apis/capterra-software-search/](https://dataguru.cc/apis/capterra-software-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/capterra-scraper-api.git
cd capterra-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py capterra-software-details
```

## Examples

Every example covers all 2 Capterra APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O capterra.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Capterra Software Details

Get a software product's Capterra profile from its URL, including ratings and rating breakdown, review sentiment, pricing plans, pros and cons, features, integrations, alternatives, support and deployment options, reviewer demographics, FAQs and recent reviews.

- Endpoint: `POST https://api.dataguru.cc/api/v1/capterra/software/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/capterra-software-details/
- Documentation: https://dataguru.cc/documentation/capterra-software-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |
| `product_url` | string | yes | Full Capterra product URL (e.g. https://www.capterra.com/p/61368/Salesforce/). |

**Response fields:** `product_id`, `product_uuid`, `name`, `url`, `reviews_url`, `logo`, `description`, `application_category`, `categories`, `rating`, `review_count`, `ratings`, `rating_breakdown`, `review_sentiment`, `pricing`, `used_for`, `shortlist_badges`, `pros`, `cons`, `top_features`, `features`, `integrations_count`, `integrations`, `alternatives`, `support_options`, `training_options`, `deployment_options`, `target_company_sizes`, `reviewer_company_sizes`, `reviewer_industries`, `faqs`, `recent_reviews`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/capterra/software/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.capterra.com/p/61368/Salesforce/"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "product_id": "1234567890",
  "product_uuid": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "reviews_url": "https://example.com/...",
  "logo": "string",
  "description": "string",
  "application_category": "string",
  "categories": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "rating": 0.0,
  "review_count": 0,
  "ratings": {
    "ease_of_use": 0.0,
    "customer_service": 0.0,
    "features": 0.0,
    "value_for_money": 0.0
  },
  "rating_breakdown": {},
  "review_sentiment": {
    "positive": 0,
    "neutral": 0,
    "negative": 0
  },
  "pricing": {
    "starting_price": 0.0,
    "starting_price_unit": "string",
    "currency": "USD",
    "has_free_trial": false,
    "has_free_version": false,
    "credit_card_required": false,
    "plans": [
      {
        "name": "string",
        "price": 0.0,
        "custom_price": "string",
        "pricing_model": "string",
        "payment_frequency": "string",
        "description": "string",
        "features": [
          "string"
        ]
      }
    ]
  },
  "used_for": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "shortlist_badges": [
    {
      "category": "string",
      "year": "string",
      "url": "https://example.com/..."
    }
  ],
  "pros": [
    {
      "title": "string",
      "summary": "string",
      "sentiment_percent": 0,
      "review_mentions": 0,
      "example_quote": "string",
      "example_reviewer": "string"
    }
  ],
  "cons": [
    {
      "title": "string",
      "summary": "string",
      "sentiment_percent": 0,
      "review_mentions": 0,
      "example_quote": "string",
      "example_reviewer": "string"
    }
  ],
  "top_features": [
    {
      "name": "string",
      "rating": 0.0,
      "review_count": 0,
      "description": "string"
    }
  ],
  "features": [
    "string"
  ],
  "integrations_count": 0,
  "integrations": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "alternatives": [
    {
      "product_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "rating": 0.0,
      "review_count": 0,
      "starting_price": 0.0,
      "pricing_model": "string",
      "payment_frequency": "string",
      "has_free_trial": false,
      "has_free_version": false
    }
  ],
  "support_options": [
    "string"
  ],
  "training_options": [
    "string"
  ],
  "deployment_options": [
    "string"
  ],
  "target_company_sizes": [
    "string"
  ],
  "reviewer_company_sizes": [
    {
      "name": "string",
      "percent": 0
    }
  ],
  "reviewer_industries": [
    {
      "name": "string",
      "percent": 0
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "recent_reviews": [
    {
      "id": "1234567890",
      "title": "string",
      "rating": 0.0,
      "date": "2026-01-01T12:00:00Z",
      "reviewer_name": "string",
      "reviewer_job_title": "string",
      "reviewer_industry": "string",
      "time_used": "string",
      "comments": "string",
      "pros": "string",
      "cons": "string",
      "ease_of_use": 0.0,
      "features": 0.0,
      "customer_service": 0.0,
      "value_for_money": 0.0,
      "likelihood_to_recommend": 0
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Capterra Software Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Capterra Software Search

Search Capterra by keyword or category URL and get the ranked software in the best matching category with ratings, review counts, rating breakdowns, vendors, descriptions, pricing and free trial flags, and related categories.

- Endpoint: `POST https://api.dataguru.cc/api/v1/capterra/software/search`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/capterra-software-search/
- Documentation: https://dataguru.cc/documentation/capterra-software-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of products to return (1-25). Default: `25`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `page` | integer | no | Category results page (25 products per page). Default: `1`. |
| `query` | string | yes | Software keywords, e.g. "crm" or "project management", or a Capterra category URL (e.g. https://www.capterra.com/project-management-software/). |

**Response fields:** `query`, `source`, `category`, `related_categories`, `result_count`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/capterra/software/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "https://www.capterra.com/project-management-software/"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "source": "category",
  "category": {
    "name": "string",
    "url": "https://example.com/...",
    "total_products": 0,
    "page": 0
  },
  "related_categories": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "result_count": 0,
  "results": [
    {
      "position": 0,
      "product_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "reviews_url": "https://example.com/...",
      "vendor": "string",
      "logo": "string",
      "short_description": "string",
      "description": "string",
      "rating": 0.0,
      "review_count": 0,
      "ratings": {
        "ease_of_use": 0.0,
        "customer_service": 0.0,
        "features": 0.0,
        "value_for_money": 0.0
      },
      "rating_breakdown": {},
      "recommend_percent": 0,
      "has_free_trial": false,
      "has_free_version": false,
      "starting_price": 0.0,
      "integrations_count": 0,
      "top_features": [
        "string"
      ],
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Capterra Software Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
