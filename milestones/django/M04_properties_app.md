# Milestone 4 — Properties App

**Depends on:** M02, M03  
**Goal:** Full real estate listings API — residential, commercial, international properties; agents; agencies; education directory; filtering; similar listings; contact/callback requests.

---

## Deliverables

### Models (`apps/properties/models.py`)

- [ ] `PropertyListing`
  - Purpose: For Rent / For Sale
  - Category: Residential / Commercial / International
  - Property type (CharField — residential or commercial sub-types)
  - FK to Location, FK to User (posted_by), FK to Agency (nullable), FK to Agent (nullable)
  - Price, currency (SYP/USD), price_period, negotiable
  - Specs: bedrooms, bathrooms, area_sqm, floor_number, total_floors, office_capacity
  - Furnishing, contract_type, deposit, no_commission
  - Utilities: kahramaa_included, internet_included
  - Amenities: JSONField (list of tags)
  - Status: is_active, is_featured, is_promoted, is_sold_rented
  - SEO mixin: meta_title, meta_description, og_image
  - DB indexes on (purpose, category, is_active), price, created_at
  - Default ordering: `-is_featured, -is_promoted, -created_at`

- [ ] `PropertyImage` — FK to listing, is_primary, order; ordered by `order`
- [ ] `NearbyAmenity` — FK to listing, amenity_type (metro/bus/school/hospital/mall/mosque), name, distance_m
- [ ] `EducationInstitution` — type (nursery/school/university/training), logo, FK to Location, contact info, is_featured

### Serializers (`apps/properties/serializers.py`)

- [ ] `PropertyImageSerializer`
- [ ] `NearbyAmenitySerializer`
- [ ] `PropertyListSerializer` — lightweight (card view); includes computed `primary_image`, `area_name`, `city_name`
- [ ] `PropertyDetailSerializer` — extends list; adds description, address_detail, price_per_sqm, nearby amenities, all images, agency, agent
- [ ] `EducationInstitutionSerializer`

### Filters (`apps/properties/filters.py`)

`PropertyFilter` via `django-filter`:
- [ ] `min_price` / `max_price` (price gte/lte)
- [ ] `min_area` / `max_area` (area_sqm gte/lte)
- [ ] `area` / `city` (icontains on location FK)
- [ ] `no_commission` (BooleanFilter)
- [ ] `kahramaa_included`, `internet_included` (BooleanFilter)
- [ ] Exact filters: `purpose`, `category`, `property_type`, `bedrooms`, `bathrooms`, `furnishing`, `contract_type`, `is_featured`, `is_active`

### Views & URLs (`apps/properties/urls.py`)

- [ ] `GET|POST /api/v1/properties/` — list & create
- [ ] `GET|PUT|PATCH|DELETE /api/v1/properties/<pk>/`
- [ ] `POST /api/v1/properties/<pk>/contact/` — logs contact request
- [ ] `POST /api/v1/properties/<pk>/request-callback/`
- [ ] `GET /api/v1/properties/<pk>/similar/` — same category/area, different ID
- [ ] `GET /api/v1/properties/residential/`
- [ ] `GET /api/v1/properties/commercial/`
- [ ] `GET /api/v1/properties/international/`
- [ ] `GET /api/v1/properties/agents/`
- [ ] `GET /api/v1/properties/agents/<pk>/`
- [ ] `GET /api/v1/properties/agents/<pk>/listings/`
- [ ] `GET /api/v1/properties/agencies/`
- [ ] `GET /api/v1/properties/agencies/<pk>/`
- [ ] `GET /api/v1/properties/agencies/<pk>/listings/`
- [ ] `GET /api/v1/properties/nurseries/`
- [ ] `GET /api/v1/properties/schools/`
- [ ] `GET /api/v1/properties/universities/`
- [ ] `GET /api/v1/properties/training/`
- [ ] `GET /api/v1/properties/locations/`
- [ ] `GET /api/v1/properties/popular-locations/`
- [ ] `GET /api/v1/properties/popular-searches/`
- [ ] `POST /api/v1/properties/saved-searches/`

### Sitemap (`apps/properties/sitemaps.py`)

- [ ] `PropertySitemap` — active listings, `changefreq=daily`, `priority=0.8`
- [ ] URL pattern: `/en/properties/<pk>/`
- [ ] Registered in `config/urls.py` under `sitemap.xml`

### Admin

- [ ] `PropertyListing` with inline `PropertyImage` and `NearbyAmenity`
- [ ] Filter by purpose, category, is_active, is_featured

---

## Property Types Reference

**Residential:** Apartment, Villa, Villa Apartment, Studio, Penthouse, Townhouse, Compound, Land

**Commercial:** Office, Retail, Warehouse, Showroom, Labour Camp, Industrial, Commercial Space

**Amenities list:** Security, Car Park, Shared Pool, Shared Gym, Balcony, Concierge, Near Metro, Pet-Friendly, Kitchen Appliances, BBQ Area, Private Pool, Lounge, Kids Play Area, Central A/C, Elevator, Maintenance Services

---

## Acceptance Criteria

- `GET /api/v1/properties/?purpose=for_rent&category=residential&min_price=100000` returns filtered, paginated results
- `GET /api/v1/properties/<pk>/` returns full detail including nested images and nearby amenities
- `GET /api/v1/properties/<pk>/similar/` returns listings with same category, excluding current
- `GET /api/v1/properties/residential/` returns only residential listings
- Posting a listing as `is_featured=True` places it at the top of the default ordering
- `GET /sitemap.xml` includes property URLs
- Only the listing owner or admin can update/delete a listing
