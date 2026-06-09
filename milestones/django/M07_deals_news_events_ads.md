# Milestone 7 — Deals, News, Events & Advertisements Apps

**Depends on:** M02, M03  
**Goal:** Four remaining content apps — merchant deals with redemption tracking, news articles with newsletter, events with venue info, and the banner ad management system.

---

## Part A — Deals (`apps/deals/`)

### Models

- [ ] `DealCategory` — `TranslatableModel`; translations.name, slug, icon, order
- [ ] `Merchant` — `TranslatableModel`; translations.name + description; OneToOne to User; logo, FK to DealCategory, FK to Location, phone, WhatsApp, website, instagram, is_verified, is_featured, avg_rating
- [ ] `Deal` — `TranslatableModel`; translations.title + description + terms
  - deal_type: buy1get1 / discount / bundle / free_trial / cashback
  - discount_value, original_price, deal_price, currency
  - image, start_date, end_date, is_active, is_deal_of_day, is_featured
  - views_count, redemptions_count
  - Ordering: `-is_deal_of_day, -is_featured, -created_at`
- [ ] `DealRedemption` — FK to Deal, FK to User; redeemed_at, code (generated coupon); unique on (deal, user)

### URLs

- [ ] `GET /api/v1/deals/`
- [ ] `GET /api/v1/deals/<pk>/`
- [ ] `POST /api/v1/deals/<pk>/redeem/` — generates coupon code, records redemption, bumps `redemptions_count`
- [ ] `GET /api/v1/deals/categories/`
- [ ] `GET /api/v1/deals/deal-of-day/`
- [ ] `GET /api/v1/deals/nearby/?lat=33.5&lon=36.3`
- [ ] `GET /api/v1/deals/merchants/`
- [ ] `GET /api/v1/deals/merchants/<pk>/`
- [ ] `GET /api/v1/deals/merchants/<pk>/deals/`

### Feed (`apps/deals/feeds.py`)

- [ ] `LatestDealsFeed` — Atom1Feed; last 50 active deals; registered at `/feeds/deals/`

---

## Part B — News (`apps/news/`)

### Models

- [ ] `NewsCategory` — `TranslatableModel`; translations.name, slug, order
  - Slugs: syria, world, middle_east, health_education, law, community, sports, business, lifestyle
- [ ] `NewsTag` — `TranslatableModel`; translations.name, slug
- [ ] `NewsArticle` — `TranslatableModel`
  - translations: title, slug (unique per language), summary, content, meta_title, meta_description
  - FK to NewsCategory, M2M to NewsTag, FK to User (author)
  - cover_image, source, source_url
  - is_published, is_featured, is_breaking, views_count
  - published_at (nullable — set when published), created_at, updated_at
  - DB index on (category, is_published, published_at)
- [ ] `NewsletterSubscriber` — email (unique), is_active, created_at

### URLs

- [ ] `GET /api/v1/news/`
- [ ] `GET /api/v1/news/<slug>/` — increments `views_count`
- [ ] `GET /api/v1/news/categories/`
- [ ] `GET /api/v1/news/categories/<slug>/`
- [ ] `GET /api/v1/news/tags/<slug>/`
- [ ] `GET /api/v1/news/breaking/`
- [ ] `GET /api/v1/news/featured/`
- [ ] `POST /api/v1/news/newsletter/subscribe/`
- [ ] `POST /api/v1/news/newsletter/unsubscribe/`

### Sitemap & Feed

- [ ] `NewsSitemap` — published articles, priority 1.0, changefreq hourly; only last 2 days for Google News sitemap
- [ ] `LatestNewsFeed` — Atom1Feed; last 50 articles; registered at `/feeds/news/`
- [ ] News sitemap registered at `/sitemap-news.xml`
- [ ] Both feeds linked via `<link rel="alternate">` in `llms.txt`

---

## Part C — Events (`apps/events/`)

### Models

- [ ] `EventCategory` — `TranslatableModel`; translations.name, slug
- [ ] `Event` — `TranslatableModel`; translations.title + description
  - FK to User (organizer), FK to EventCategory, FK to Location (nullable)
  - cover_image, venue_name, latitude, longitude
  - start_date, end_date (DateTimeField)
  - price_type: free / paid / donation; price, currency, ticket_url
  - capacity, is_online, online_url
  - is_active, is_featured, views_count
  - Ordering: `start_date`
  - DB index on (category, start_date, is_active)
- [ ] `EventImage` — FK to Event, image, order

### URLs

- [ ] `GET|POST /api/v1/events/`
- [ ] `GET|PUT|PATCH|DELETE /api/v1/events/<pk>/`
- [ ] `GET /api/v1/events/categories/`
- [ ] `GET /api/v1/events/categories/<slug>/`
- [ ] `GET /api/v1/events/free/`
- [ ] `GET /api/v1/events/featured/`
- [ ] `GET /api/v1/events/upcoming/` — start_date >= today, ordered by start_date

---

## Part D — Advertisements (`apps/advertisements/`)

### Models

- [ ] `AdPlacement` — named ad slots; key (unique), description, width px, height px, max_ads
  - Slots: home_top, home_middle, properties_list, properties_detail, vehicles_list, vehicles_detail, classifieds_list, jobs_list, news_sidebar, deals_page
- [ ] `AdBanner` — FK to User (advertiser), FK to AdPlacement, title, image, url, status (pending/active/paused/expired), start_date, end_date, impressions, clicks, budget, currency
- [ ] `AdImpression` — FK to AdBanner, ip_address, FK to User (nullable), recorded_at
- [ ] `AdClick` — FK to AdBanner, ip_address, FK to User (nullable), clicked_at

### URLs

- [ ] `GET /api/v1/ads/placements/`
- [ ] `GET /api/v1/ads/placements/<key>/active/` — returns active banners for a named slot (Angular calls this per page)
- [ ] `GET|POST /api/v1/ads/banners/`
- [ ] `GET|PUT|PATCH|DELETE /api/v1/ads/banners/<pk>/`
- [ ] `POST /api/v1/ads/banners/<pk>/impression/` — records impression, bumps counter
- [ ] `POST /api/v1/ads/banners/<pk>/click/` — records click, bumps counter, returns redirect URL

### Admin

- [ ] `AdPlacement` with inline `AdBanner`
- [ ] Dashboard showing CTR = clicks / impressions per banner

---

## Acceptance Criteria

- `POST /api/v1/deals/<pk>/redeem/` returns a coupon code and returns 400 on duplicate redemption
- `GET /api/v1/deals/deal-of-day/` returns only `is_deal_of_day=True` and active deals
- `GET /api/v1/news/<slug>/` returns article in both languages
- `GET /feeds/news/` returns valid Atom XML with at least `<title>` and `<updated>` per entry
- `GET /api/v1/events/upcoming/` returns only future events ordered by date
- `GET /api/v1/ads/placements/home_top/active/` returns active banners for that slot
- `POST /api/v1/ads/banners/<pk>/impression/` increments the banner's impression counter
