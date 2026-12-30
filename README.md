# Capterra Scraper API

Scrape Capterra with a JSON API. This repo has working Python examples for DataGuru's Capterra scraper APIs: Capterra Software Details and Capterra Software Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0031 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Capterra APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Capterra Software Details](#capterra-software-details) | Get a software product's Capterra profile from its URL, including ratings and rating breakdown, review sentiment, pricing plans, pros and cons, features, integrations, alternatives, support and deployment options, reviewer demographics, FAQs and recent reviews. | $0.0031 | [https://dataguru.cc/apis/capterra-software-details/](https://dataguru.cc/apis/capterra-software-details/) |
| [Capterra Software Search](#capterra-software-search) | Search Capterra by keyword or category URL and get the ranked software in the best matching category with ratings, review counts, rating breakdowns, vendors, descriptions, pricing and free trial flags, and related categories. | $0.0054 | [https://dataguru.cc/apis/capterra-software-search/](https://dataguru.cc/apis/capterra-software-search/) |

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
- Price: $0.0031 per successful request ($3.10 per 1,000)
- Rate limit: 100 requests/minute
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
  "product_id": "61368",
  "product_uuid": "8c7f8bf5-dbf6-47ee-9df7-a6d200b64092",
  "name": "Salesforce Sales Cloud",
  "url": "https://www.capterra.com/p/61368/Salesforce/",
  "reviews_url": "https://www.capterra.com/p/61368/Salesforce/reviews/",
  "logo": "https://gdm-catalog-fmapi-prod.imgix.net/ProductLogo/f11ea590-5812-4ce0-a108-3837d065513d.png",
  "description": "Salesforce Sales Cloud is a robust sales platform that streamlines processes, boosts productivity, and drives revenue growth. This AI-powered CRM integrates human sales efforts with intelligent agents to speed up the sales cycle. It offers visibility into the sales pipeline, providing insights for faster prospecting and opportunity management. Automation features reduce manual tasks, allowing…",
  "application_category": "BusinessApplication",
  "categories": [
    {
      "name": "Sales Force Automation Software",
      "url": "https://www.capterra.com/sales-force-automation-software/"
    }
  ],
  "rating": 4.4,
  "review_count": 19026,
  "ratings": {
    "ease_of_use": 4.0,
    "customer_service": 4.1,
    "features": 4.4,
    "value_for_money": 4.0
  },
  "rating_breakdown": {
    "1": 176,
    "2": 305,
    "3": 1738,
    "4": 6760,
    "5": 10046
  },
  "review_sentiment": {
    "positive": 90,
    "neutral": 8,
    "negative": 2
  },
  "pricing": {
    "starting_price": 25.0,
    "starting_price_unit": "Per User, Per Month",
    "currency": "USD",
    "has_free_trial": true,
    "has_free_version": false,
    "credit_card_required": false,
    "plans": [
      {
        "name": "Starter Suite",
        "price": 25.0,
        "custom_price": null,
        "pricing_model": "Per User",
        "payment_frequency": "Per Month",
        "description": "For up to 5 users",
        "features": [
          "Lead Management",
          "Account Management",
          "Contact Management",
          "Opportunity Management",
          "Email Integration"
        ]
      },
      {
        "name": "Enterprise",
        "price": 165.0,
        "custom_price": null,
        "pricing_model": "Per User",
        "payment_frequency": "Per Month",
        "description": "This plan is designed for any size team and is billed annually.",
        "features": [
          "Workflow Automation",
          "Advanced Pipeline Management",
          "Deal Insights",
          "Conversation Intelligence",
          "Approvals Automation"
        ]
      }
    ]
  },
  "used_for": [
    {
      "name": "CRM",
      "url": "https://www.capterra.com/customer-relationship-management-software/"
    },
    {
      "name": "Sales Tracking",
      "url": "https://www.capterra.com/sales-tracking-software/"
    },
    {
      "name": "Lead Management",
      "url": "https://www.capterra.com/lead-management-software/"
    }
  ],
  "shortlist_badges": [
    {
      "category": "Contact Management",
      "year": "2027",
      "url": "https://www.capterra.com/contact-management-software/shortlist/"
    },
    {
      "category": "CRM",
      "year": "2027",
      "url": "https://www.capterra.com/customer-relationship-management-software/shortlist/"
    },
    {
      "category": "Sales Enablement",
      "year": "2027",
      "url": "https://www.capterra.com/sales-enablement-software/shortlist/"
    }
  ],
  "pros": [
    {
      "title": "Sales pipeline and activity visibility",
      "summary": "Most reviewers find tracking opportunities and customer interactions provides visibility into progress and next steps.",
      "sentiment_percent": 94,
      "review_mentions": 1233,
      "example_quote": "everything was accessible and easy to find, very user-friendly, as a sales team lead it was perfect to keep track of sales and opportunities of the sales agents as well as great to track progress and forecasts.",
      "example_reviewer": "cid M."
    },
    {
      "title": "Shared client histories support service",
      "summary": "Reviewers appreciate client management that consolidates account histories, helping teams coordinate follow-ups and personalize service.",
      "sentiment_percent": 92,
      "review_mentions": 988,
      "example_quote": "Offers excellent CRM tools that help graphic designers keep track of client interactions and project history, streamlining communication for design projects.",
      "example_reviewer": "Anonymous User"
    },
    {
      "title": "Centralized records and tasks",
      "summary": "Users say organization brings customer records, contacts, and tasks together, making information accessible across teams.",
      "sentiment_percent": 93,
      "review_mentions": 555,
      "example_quote": "It was able to contain a lot of information and was able to organize it decently",
      "example_reviewer": "Savannah H."
    }
  ],
  "cons": [
    {
      "title": "Licensing and setup costs",
      "summary": "Some reviewers find pricing expensive, as user licenses, additional features, and implementation costs accumulate quickly.",
      "sentiment_percent": 63,
      "review_mentions": 1956,
      "example_quote": "Cost is little higher and maybe difficult to purchase new licenses and every add ons are additional cost.",
      "example_reviewer": "Akshya R."
    },
    {
      "title": "Crashes and slow loading",
      "summary": "Most users report bugs and issues cause slow loading, crashes, and lost work, disrupting operations.",
      "sentiment_percent": 79,
      "review_mentions": 1551,
      "example_quote": "Sometimes it glitches when you detach an article and you have to refresh the entire page and the content of a case comment goes lost if you don't save it first.",
      "example_reviewer": "Miguel R."
    },
    {
      "title": "Disruptive changes across versions",
      "summary": "Some users say updates and versions relocate features, introduce bugs, and complicate transitions between interfaces.",
      "sentiment_percent": 51,
      "review_mentions": 745,
      "example_quote": null,
      "example_reviewer": null
    }
  ],
  "top_features": [
    {
      "name": "Contact Management",
      "rating": 4.5,
      "review_count": 1915,
      "description": "Contact management lets you organize customer details and track interactions. Reviewers appreciate conversation histories, follow-up tasks, Gmail integration and collaboration through Chatter."
    },
    {
      "name": "Sales Pipeline Management",
      "rating": 4.5,
      "review_count": 1289,
      "description": "With pipeline management, you can track opportunities from lead to sale. Reviewers appreciate visualizing deal stages, prioritizing prospects and forecasting revenue."
    },
    {
      "name": "Reporting/Analytics",
      "rating": 4.4,
      "review_count": 1182,
      "description": "Reporting and analytics help you monitor performance and inform decisions. Reviewers value customizable reports and dashboards, though some find setup difficult. They also use Tableau for analysis and Accounting Seed for financial reporting."
    }
  ],
  "features": [
    "Contact Management",
    "Sales Pipeline Management",
    "Reporting/Analytics",
    "Contact Database",
    "Customer Database"
  ],
  "integrations_count": 168,
  "integrations": [
    {
      "name": "Box",
      "url": "https://www.capterra.com/p/148766/Box/"
    },
    {
      "name": "Dropbox",
      "url": "https://www.capterra.com/p/143068/Dropbox-Business/"
    },
    {
      "name": "Yesware",
      "url": "https://www.capterra.com/p/136698/Yesware/"
    }
  ],
  "alternatives": [
    {
      "product_id": "204998",
      "name": "Bigin by Zoho CRM",
      "url": "https://www.capterra.com/p/204998/Bigin-by-Zoho-CRM/",
      "rating": 4.7,
      "review_count": 745,
      "starting_price": 7.0,
      "pricing_model": "Per User",
      "payment_frequency": "Per Year",
      "has_free_trial": true,
      "has_free_version": true
    },
    {
      "product_id": "152373",
      "name": "HubSpot CRM",
      "url": "https://www.capterra.com/p/152373/HubSpot-CRM/",
      "rating": 4.5,
      "review_count": 4493,
      "starting_price": 20.0,
      "pricing_model": "Per User",
      "payment_frequency": "Per Month",
      "has_free_trial": false,
      "has_free_version": true
    },
    {
      "product_id": "155928",
      "name": "Zoho CRM",
      "url": "https://www.capterra.com/p/155928/Zoho-CRM/",
      "rating": 4.3,
      "review_count": 7010,
      "starting_price": 14.0,
      "pricing_model": "Per User",
      "payment_frequency": "Per Month",
      "has_free_trial": true,
      "has_free_version": true
    }
  ],
  "support_options": [
    "Email/Help Desk",
    "FAQs/Forum",
    "Knowledge Base",
    "Phone Support",
    "Chat"
  ],
  "training_options": [
    "In Person",
    "Live Online",
    "Webinars",
    "Documentation",
    "Videos"
  ],
  "deployment_options": [
    "Hosted Deployment (Cloud/SaaS/Web)"
  ],
  "target_company_sizes": [
    "Self-Employed",
    "2-10",
    "11-50",
    "51-200",
    "201-500"
  ],
  "reviewer_company_sizes": [
    {
      "name": "Small business",
      "percent": 55
    },
    {
      "name": "Midsize businesses",
      "percent": 19
    },
    {
      "name": "Enterprise",
      "percent": 27
    }
  ],
  "reviewer_industries": [
    {
      "name": "Computer Software",
      "percent": 11
    },
    {
      "name": "Information Technology and Services",
      "percent": 9
    },
    {
      "name": "Marketing and Advertising",
      "percent": 5
    }
  ],
  "faqs": [
    {
      "question": "What problems does Salesforce Sales Cloud solve?",
      "answer": "Salesforce Sales Cloud solves scattered customer records, missed follow-ups, and unclear deal ownership by centralizing leads, accounts, interactions, tasks, and contracts. Configurable pipelines, automated reminders, and dashboards address inconsistent sales processes and manual reporting. Sales representatives, sales managers, RevOps teams, and account managers benefit from clearer pipeline…"
    },
    {
      "question": "Which roles and teams benefit most from Salesforce Sales Cloud?",
      "answer": "Salesforce Sales Cloud is most used by sales representatives, account executives, account managers, and sales managers to track leads, manage opportunities, forecast revenue, and maintain customer records. Business owners, executives, and operations leaders monitor pipeline performance, while marketing, customer success, IT, and project teams coordinate campaigns, handoffs, reporting, and system…"
    },
    {
      "question": "What company size and industries is Salesforce Sales Cloud built for?",
      "answer": "Salesforce Sales Cloud is for small-business sales teams in computer software, with 57% of reviewers from small businesses and 14% in that industry. It also serves sales managers, marketing teams, and partner managers at enterprises (24%) and midsize businesses (19%), including IT services (8%) and marketing and advertising (6%)."
    }
  ],
  "recent_reviews": [
    {
      "id": "b8843490-efd8-4d80-9498-490c499e069f",
      "title": "Great pipeline visibility, steep initial learning curve",
      "rating": 5.0,
      "date": "2026-12-14T03:32:33Z",
      "reviewer_name": "Anokhi K.",
      "reviewer_job_title": "student",
      "reviewer_industry": null,
      "time_used": "I used a free trial",
      "comments": "Before Salesforce Sales Cloud, our lead tracking and deal updates were scattered across spreadsheets and email threads, so it was easy for follow-ups to slip through the cracks. Now we can keep every prospect interaction, task, and deal stage in one place, which has helped us respond faster and keep active opportunities moving without scrambling before check-ins.",
      "pros": "The biggest upside of Salesforce Sales Cloud is how customizable it is to fit our exact sales process. Using automated workflows and Flows to handle repetitive tasks—like assigning leads, sending follow-up reminders, and updating deal stages—has drastically cut down on manual data entry. Plus, the AppExchange integrations connect smoothly with our email and marketing tools so nothing slips…",
      "cons": "The biggest downside of Salesforce Sales Cloud is how steep the learning curve can be, especially when you are first getting set up or adjusting complex layouts and automations. Because there are so many settings and menus, simple tweaks sometimes take more clicks or admin support than expected, which can slow down new team members early on. Cleaner defaults and simpler guided setup flows for…",
      "ease_of_use": 5.0,
      "features": null,
      "customer_service": 4.3,
      "value_for_money": null,
      "likelihood_to_recommend": 10
    },
    {
      "id": "f3169ada-aa5a-42d5-afa5-0f24f9b73dcc",
      "title": "Salesforce Sales Cloud: Centralized CRM with Powerful Automation and Reporting",
      "rating": 4.5,
      "date": "2026-12-08T12:23:28Z",
      "reviewer_name": "Tearing T.",
      "reviewer_job_title": "Software Engineer",
      "reviewer_industry": null,
      "time_used": "I used a free trial",
      "comments": "Salesforce Sales Cloud addresses common business challenges such as scattered customer information, difficulty tracking leads, limited visibility into sales pipelines, and manual follow-ups. Its centralized CRM system helps businesses organize customer data, monitor opportunities, automate repetitive tasks, and generate useful sales reports. These capabilities can improve team coordination…",
      "pros": "What I like best about Salesforce Sales Cloud is its centralized approach to managing customer relationships and sales activities. It provides a clear view of leads, accounts, contacts, and opportunities in one place. Its automation features help reduce repetitive manual work, while customizable dashboards and reports make it easier to track sales performance and make informed decisions. Overall…",
      "cons": "One downside of Salesforce Sales Cloud is that it can take time for new users to understand all its features and workflows. Initial setup and customization can also be complex, especially for businesses with specific requirements. Some advanced features may increase the overall cost, and managing large amounts of data can require careful configuration. The user interface can also feel…",
      "ease_of_use": 4.3,
      "features": null,
      "customer_service": 4.3,
      "value_for_money": null,
      "likelihood_to_recommend": 9
    },
    {
      "id": "644585f9-9446-497f-835f-d94fde181b22",
      "title": "Keeps Every Customer Detail and Deal Update Organized in One Place",
      "rating": 5.0,
      "date": "2026-11-27T18:50:01Z",
      "reviewer_name": "Madhu K.",
      "reviewer_job_title": "Content creator",
      "reviewer_industry": null,
      "time_used": "3-5 years",
      "comments": "Salesforce Sales Cloud addresses the core issues of scattered customer data, manual administrative work, dropped leads, and inaccurate revenue forecasting. By tackling these problems directly, it saves time and helps increase the number of deals closed.",
      "pros": "The best part of Salesforce Sales Cloud is that it keeps every customer detail, note, and deal update all in one place, so everything is easy to find and stay on top of.",
      "cons": "The biggest drawbacks of Salesforce Sales Cloud are its high cost, the steep learning curve, and the complexity of the initial setup.",
      "ease_of_use": 5.0,
      "features": null,
      "customer_service": 5.0,
      "value_for_money": null,
      "likelihood_to_recommend": 10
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
- Price: $0.0054 per successful request ($5.40 per 1,000)
- Rate limit: 100 requests/minute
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
  "query": "crm",
  "source": "category",
  "category": {
    "name": "CRM Software",
    "url": "https://www.capterra.com/customer-relationship-management-software/",
    "total_products": 2080,
    "page": 1
  },
  "related_categories": [
    {
      "name": "CRM",
      "url": "https://www.capterra.com/customer-relationship-management-software/"
    },
    {
      "name": "Mac CRM",
      "url": "https://www.capterra.com/mac-crm-software/"
    },
    {
      "name": "Online CRM",
      "url": "https://www.capterra.com/online-crm-software/"
    }
  ],
  "result_count": 25,
  "results": [
    {
      "position": 2,
      "product_id": "245800",
      "name": "monday CRM",
      "url": "https://www.capterra.com/p/245800/Monday-CRM/",
      "reviews_url": "https://www.capterra.com/p/245800/Monday-CRM/reviews/",
      "vendor": "monday.com",
      "logo": "https://gdm-catalog-fmapi-prod.imgix.net/ProductLogo/89099d96-d149-4414-ae0d-25607ca4cd8a.png",
      "short_description": "monday CRM enables revenue teams to improve efficiency at every stage of the customer journey.",
      "description": "monday CRM enables revenue teams to improve efficiency at every stage of the customer journey. The intuitive interface combined with automations and AI, allows revenue leaders to adapt the CRM to their own sales process while cutting costs and saving time. With all customer information centralized in one place, powerful integrations, and custom dashboards and permissions, revenue leaders can…",
      "rating": 4.7,
      "review_count": 468,
      "ratings": {
        "ease_of_use": 4.7,
        "customer_service": null,
        "features": 4.5,
        "value_for_money": 4.5
      },
      "rating_breakdown": {
        "1": 0,
        "2": 5,
        "3": 8,
        "4": 116,
        "5": 339
      },
      "recommend_percent": 85,
      "has_free_trial": true,
      "has_free_version": false,
      "starting_price": 12.0,
      "integrations_count": 23,
      "top_features": [],
      "sponsored": true
    },
    {
      "position": 4,
      "product_id": "116272",
      "name": "Daylite",
      "url": "https://www.capterra.com/p/116272/Daylite-for-Mac/",
      "reviews_url": "https://www.capterra.com/p/116272/Daylite-for-Mac/reviews/",
      "vendor": "Marketcircle",
      "logo": "https://gdm-catalog-fmapi-prod.imgix.net/ProductLogo/ca07dfe8-c3e9-49db-8ee8-c8a73118c04b.png",
      "short_description": "Daylite helps service-based businesses manage clients, projects, and new client opportunities in one app — driving their growth.",
      "description": "Daylite is the all-in-one app built for service-based businesses to manage the entire client cycle in one place. From first meeting to repeat business, Daylite connects every step of the journey, eliminating wasted time and missed details from disconnected tools. It combines CRM, project management, calendars, tasks, notes, and email into one system designed for Apple users. Capture and track…",
      "rating": 4.6,
      "review_count": 362,
      "ratings": {
        "ease_of_use": 4.4,
        "customer_service": 4.6,
        "features": 4.5,
        "value_for_money": 4.4
      },
      "rating_breakdown": {
        "1": 2,
        "2": 6,
        "3": 20,
        "4": 85,
        "5": 249
      },
      "recommend_percent": 83,
      "has_free_trial": false,
      "has_free_version": false,
      "starting_price": null,
      "integrations_count": null,
      "top_features": [],
      "sponsored": true
    },
    {
      "position": 14,
      "product_id": "162588",
      "name": "HoneyBook",
      "url": "https://www.capterra.com/p/162588/HoneyBook/",
      "reviews_url": "https://www.capterra.com/p/162588/HoneyBook/reviews/",
      "vendor": "HoneyBook",
      "logo": "https://gdm-catalog-fmapi-prod.imgix.net/ProductLogo/8c70159d-32c2-43c6-87a7-f1f66d5d622b.png",
      "short_description": "Every CRM tool you need to manage clients, proposals, contracts, invoices, payments, and more. Start your 7 day free trial today.",
      "description": "The go-to CRM for independent professionals—that's HoneyBook. HoneyBook makes it easy to book more clients, manage projects, and get paid all in one place. With proposals, invoices, contracts, payments, and scheduling at your fingertips, you have everything you need to give clients a great experience. Start your 7 day free trial today.",
      "rating": 4.7,
      "review_count": 695,
      "ratings": {
        "ease_of_use": 4.6,
        "customer_service": null,
        "features": 4.5,
        "value_for_money": 4.6
      },
      "rating_breakdown": {
        "1": 10,
        "2": 9,
        "3": 25,
        "4": 77,
        "5": 574
      },
      "recommend_percent": 87,
      "has_free_trial": true,
      "has_free_version": false,
      "starting_price": 36.0,
      "integrations_count": 75,
      "top_features": [],
      "sponsored": true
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
