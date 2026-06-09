# Milestone 6 — Classifieds, Services & Jobs Apps

**Depends on:** M02, M03  
**Goal:** Three content apps in one milestone — buy/sell classifieds with stores, service provider directory, and job board with freelancers and company profiles. All models use `django-parler` for EN/AR translations.

---

## Part A — Classifieds (`apps/classifieds/`)

### Models

- [ ] `ClassifiedCategory` — `TranslatableModel`; translations.name, slug, icon, parent (self-FK, nested subcategories), order, is_active
  - Slug choices: furniture, electronics, fashion, kids, pets, sports, books, mobiles, others
- [ ] `Store` — `TranslatableModel`; translations.name + description; OneToOne to User; logo, cover, location FK, phone, WhatsApp, instagram, is_verified, is_active
- [ ] `ClassifiedListing` — `TranslatableModel`; translations.title + description
  - listing_type: sell / buy
  - condition: new / used_like_new / used_good / used_fair
  - price, currency, negotiable
  - FK to Seller (User), FK to Store (nullable), FK to Category, FK to Location
  - Status: is_active, is_featured, is_promoted, is_preloved, views_count, expires_at
  - DB index on (category, is_active, created_at)
- [ ] `ClassifiedImage` — FK to listing, is_primary, order

### Serializers

- [ ] `ClassifiedCategorySerializer` (TranslatableModelSerializer with children)
- [ ] `ClassifiedImageSerializer`
- [ ] `StoreSerializer`
- [ ] `ClassifiedListSerializer` — lightweight: primary_image, location_name, seller_name
- [ ] `ClassifiedDetailSerializer` — adds images, store, expires_at

### URLs

- [ ] `GET|POST /api/v1/classifieds/`
- [ ] `GET|PUT|PATCH|DELETE /api/v1/classifieds/<pk>/`
- [ ] `GET /api/v1/classifieds/<pk>/similar/`
- [ ] `GET /api/v1/classifieds/categories/`
- [ ] `GET /api/v1/classifieds/categories/<slug>/`
- [ ] `GET /api/v1/classifieds/stores/`
- [ ] `GET /api/v1/classifieds/stores/<pk>/`
- [ ] `GET /api/v1/classifieds/stores/<pk>/listings/`
- [ ] `GET /api/v1/classifieds/preloved/`
- [ ] `GET /api/v1/classifieds/featured/`

---

## Part B — Services (`apps/services/`)

### Models

- [ ] `ServiceCategory` — `TranslatableModel`; translations.name, slug, icon, order
  - 13 categories: cleaning, maintenance, moving, beauty, tutoring, catering, photography, design, it_support, legal, medical, events_management, other
- [ ] `ServiceProvider` — `TranslatableModel`; translations.bio; OneToOne to User; M2M to ServiceCategory, location FK, phone, WhatsApp, portfolio (JSONField of image URLs), is_verified, is_featured, avg_rating, review_count
- [ ] `ServiceListing` — `TranslatableModel`; translations.title + description; FK to ServiceProvider, FK to Category, price, currency, price_type (fixed/hourly/daily/negotiable), location FK, is_active, is_featured, is_promoted, views_count

### URLs

- [ ] `GET|POST /api/v1/services/`
- [ ] `GET|PUT|PATCH|DELETE /api/v1/services/<pk>/`
- [ ] `GET /api/v1/services/categories/`
- [ ] `GET /api/v1/services/providers/`
- [ ] `GET /api/v1/services/providers/<pk>/`
- [ ] `GET /api/v1/services/providers/<pk>/listings/`
- [ ] `GET /api/v1/services/providers/<pk>/reviews/`
- [ ] `GET /api/v1/services/featured/`

---

## Part C — Jobs (`apps/jobs/`)

### Models

- [ ] `JobCategory` — `TranslatableModel`; translations.name, slug
- [ ] `CompanyProfile` — `TranslatableModel`; translations.name + description; OneToOne to User; logo, industry, size (1-10 / 11-50 / 51-200 / 200+), website, location FK, is_verified
- [ ] `JobListing` — `TranslatableModel`; translations.title + description + requirements
  - job_type: full_time / part_time / contract / internship / freelance
  - experience: entry / mid / senior / manager
  - gender: any / male / female
  - nationality, min_salary, max_salary, currency, salary_period, hide_salary
  - FK to CompanyProfile (nullable), FK to User (posted_by), FK to JobCategory, FK to Location
  - is_remote, is_active, is_featured, quick_apply, views_count, applications_count, expires_at
  - Ordering: `-is_featured, -created_at`
- [ ] `JobApplication` — FK to Job, FK to User (applicant); cover_letter, cv (FileField); status (pending/viewed/shortlisted/rejected); unique on (job, applicant)
- [ ] `FreelancerProfile` — `TranslatableModel`; translations.title + bio; OneToOne to User; skills (JSONField), hourly_rate, currency, portfolio_url, M2M to JobCategory, avg_rating, is_available
- [ ] `JobseekerProfile` — `TranslatableModel`; translations.headline; OneToOne to User; cv, skills (JSONField), experience_years, education, desired_salary, currency, is_open, M2M saved_jobs to JobListing

### URLs

- [ ] `GET|POST /api/v1/jobs/`
- [ ] `GET|PUT|PATCH|DELETE /api/v1/jobs/<pk>/`
- [ ] `POST /api/v1/jobs/<pk>/apply/`
- [ ] `GET /api/v1/jobs/<pk>/similar/`
- [ ] `GET /api/v1/jobs/categories/`
- [ ] `GET /api/v1/jobs/applications/` (own applications)
- [ ] `GET|PATCH /api/v1/jobs/applications/<pk>/`
- [ ] `GET /api/v1/jobs/companies/`
- [ ] `GET /api/v1/jobs/companies/<pk>/`
- [ ] `GET /api/v1/jobs/companies/<pk>/jobs/`
- [ ] `GET /api/v1/jobs/freelancers/`
- [ ] `GET /api/v1/jobs/freelancers/<pk>/`
- [ ] `GET /api/v1/jobs/jobseekers/`
- [ ] `GET /api/v1/jobs/jobseekers/<pk>/`
- [ ] `GET /api/v1/jobs/saved/`
- [ ] `POST /api/v1/jobs/saved/<job_id>/toggle/`

---

## Parler Pattern (applies to ALL models above)

All `TranslatableModel` classes follow this serializer pattern:
```python
class XSerializer(TranslatableModelSerializer):
    translations = TranslatedFieldsField(shared_model=X)
    class Meta:
        model  = X
        fields = ["id", "translations", ...]
```
API response includes both languages at once:
```json
{"id": 1, "translations": {"en": {"title": "..."}, "ar": {"title": "..."}}, ...}
```

---

## Acceptance Criteria

- All listings return `translations` dict with `en` and `ar` keys
- `GET /api/v1/classifieds/?category=electronics` filters by category
- `GET /api/v1/classifieds/preloved/` returns only `is_preloved=True` listings
- `POST /api/v1/jobs/<pk>/apply/` creates a `JobApplication`; second attempt returns 400
- `POST /api/v1/jobs/saved/<id>/toggle/` adds then removes the job from saved list
- `GET /api/v1/services/providers/<pk>/reviews/` returns reviews for that provider
- Job application status is updatable only by the job poster
