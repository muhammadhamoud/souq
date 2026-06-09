# barmha.com — Full Clone Blueprint
**Backend:** Django REST Framework (DRF)  
**Frontend:** Angular 20+ (Standalone Components, Signals)  
**Architecture:** One Django App per domain feature, DRF serializers, JWT auth  
**Location:** Syria 🇸🇾 — 14 Governorates — Currency: SYP / USD  
**Scanned:** May 23, 2026 — https://www.barmha.com/en

---

## Table of Contents

1. [Project Overview & Features Matrix](#1-project-overview--features-matrix)
2. [Technology Stack](#2-technology-stack)
3. [Django Project Structure](#3-django-project-structure)
4. [App: accounts](#4-app-accounts)
5. [App: properties](#5-app-properties)
6. [App: vehicles](#6-app-vehicles)
7. [App: classifieds](#7-app-classifieds)
8. [App: services](#8-app-services)
9. [App: jobs](#9-app-jobs)
10. [App: deals](#10-app-deals)
11. [App: news](#11-app-news)
12. [App: events](#12-app-events)
13. [App: advertisements](#13-app-advertisements)
14. [App: core](#14-app-core)
15. [Full API Endpoints Reference](#15-full-api-endpoints-reference)
16. [Angular Project Structure](#16-angular-project-structure)
17. [Angular Feature Modules & Components](#17-angular-feature-modules--components)
18. [Angular Services & State](#18-angular-services--state)
19. [Angular Routing Table](#19-angular-routing-table)
20. [Database ERD Summary](#20-database-erd-summary)
21. [Authentication & Permissions](#21-authentication--permissions)
22. [Media & File Storage](#22-media--file-storage)
23. [Search & Filtering Strategy](#23-search--filtering-strategy)
24. [Deployment Notes](#24-deployment-notes)
25. [i18n & Translation Strategy (EN / AR)](#25-i18n--translation-strategy-en--ar)
26. [SEO Strategy — Backend vs Frontend](#26-seo-strategy--backend-vs-frontend)
27. [AI Crawler & AEO Strategy (GPT / Perplexity / Claude)](#27-ai-crawler--aeo-strategy-gpt--perplexity--claude)
28. [Social Authentication — Google, Facebook, Apple](#28-social-authentication--google-facebook-apple)
29. [Syria — 14 Governorates & Location Data](#29-syria--14-governorates--location-data)
30. [App: classifieds](#30-app-classifieds)
31. [App: services](#31-app-services)
32. [App: jobs](#32-app-jobs)
33. [App: deals](#33-app-deals)
34. [App: news](#34-app-news)
35. [App: events](#35-app-events)
36. [App: advertisements](#36-app-advertisements)
37. [App: core](#37-app-core)
38. [Messaging & Chat System](#38-messaging--chat-system)
39. [Phone OTP Verification](#39-phone-otp-verification)
40. [Notifications — Push & In-App](#40-notifications--push--in-app)
41. [Reviews & Ratings](#41-reviews--ratings)
42. [Reports, Spam Detection & IP/User Blocking](#42-reports-spam-detection--ipuser-blocking)
43. [Elasticsearch — Full-Text & Arabic Search](#43-elasticsearch--full-text--arabic-search)
44. [Payment Gateway — Subscriptions & Promoted Listings](#44-payment-gateway--subscriptions--promoted-listings)
45. [Listing Expiry & Celery Scheduled Tasks](#45-listing-expiry--celery-scheduled-tasks)
46. [Rate Limiting & Throttling](#46-rate-limiting--throttling)
47. [Standardized Error Responses](#47-standardized-error-responses)
48. [Caching Strategy — Redis](#48-caching-strategy--redis)
49. [Testing Strategy](#49-testing-strategy)
50. [Admin Panel Customisation](#50-admin-panel-customisation)
51. [Logging & Monitoring — Sentry](#51-logging--monitoring--sentry)
52. [Health Check Endpoint](#52-health-check-endpoint)
53. [Claude AI Skills — Listing Assistant, Search, Vision, Moderation & More](#53-claude-ai-skills--listing-assistant-search-vision-moderation--more)

---

## 1. Project Overview & Features Matrix

barmha.com is Syria's leading community/classifieds platform combining real estate,
automotive, general classifieds, services directory, job board, lifestyle deals, news, and events.
Covers all **14 Syrian governorates**. Primary currency: **SYP** (Syrian Pound); USD accepted on many listings.

| Section | Key Features |
|---|---|
| **Properties** | Residential/Commercial/International listings; Rent & Sale; Agents; Agencies; Popular locations; Save search; Map view; Education sub-section |
| **Vehicles** | Cars for Sale/Rent; Commercial vehicles; Motorbikes; Boats & Yachts; Showrooms; Rental Companies; Car Parts; Garages; Special plate numbers; AI Virtual Studio |
| **Classifieds** | Buy & Sell items; Stores (merchant profiles); Categories (Furniture, Electronics, Fashion, Kids, Pets, Sports, Others); Featured items; Preloved |
| **Services** | 13 service categories; Provider profiles; Search & filter; Featured/Promoted listings |
| **Jobs** | Job listings; Freelancer profiles; Jobseeker profiles; Company profiles; Quick Apply; Save jobs |
| **Deals** | Merchant deals (Buy1Get1, Flat Discount, Bundle); Deals of the Day; Category filters; Merchant directory; Nearby offers; Free Trial subscription |
| **News** | Categories (Syria, World, Health & Education, Middle East, Law, Community, Sports, Business, Lifestyle); Article detail; Newsletter |
| **Events** | Event listings with date range; Category filter; Free events filter; Featured events |
| **Home/Community** | Prayer times; Currency rates (SYP/USD); Social media feeds; Newsletter |
| **Accounts** | Register/Login (individual, agent, agency, company, freelancer, employer); Social login (Google, Facebook, Apple); Favourites; Saved searches; Subscription plans; Post Ad |
| **Advertisements** | Banner ads throughout all sections; Sponsored/Promoted/Featured listings |

---

## 2. Technology Stack

### Backend
Python 3.12+
Django 6.x
djangorestframework 3.15+
djangorestframework-simplejwt      # JWT Authentication
django-filter                       # QuerySet filtering
django-cors-headers                 # CORS
Pillow                              # Image processing
django-storages[s3]                 # AWS S3 media
celery[redis]                       # Async: emails, notifications
redis                               # Cache + Celery broker
psycopg2-binary                     # PostgreSQL
django-environ                      # .env management
gunicorn                            # WSGI production server
whitenoise                          # Static files
drf-spectacular                     # OpenAPI / Swagger docs
django-parler                       # Model translations (separate translation table per model)
django-parler-rest                  # Parler + DRF integration (TranslatableModelSerializer)
elasticsearch-dsl>=8.0              # Elasticsearch client + DSL
channels channels-redis             # WebSocket / real-time chat
stripe                              # Payment processing
sentry-sdk[django]                  # Error tracking & performance monitoring
python-json-logger                  # Structured JSON logging


### Frontend
Angular 20+ (Standalone Components, Signals)
Angular Router
Angular HttpClient
Angular Reactive Forms
Angular Material UI  (or PrimeNG)
TailwindCSS
Leaflet / Mapbox GL JS              # Map view for listings
Swiper.js / ngx-swiper             # Image carousels
ngx-pagination                     # Pagination
@ngrx/store  (optional)            # State management
ngx-translate                       # i18n (EN / AR + RTL)
date-fns                            # Date utilities
chart.js / ng2-charts               # Stock ticker widget


### Infrastructure
PostgreSQL 15+
Redis 7
AWS S3 (media files)
CloudFront (CDN for static/media)
Nginx (reverse proxy)
Docker + docker-compose

## 3. Django Project Structure

barmha/
├── manage.py
├── requirements.txt
├── .env
├── config/
│   ├── init.py
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── accounts/          # Users, agents, agencies, auth, subscriptions
│   ├── properties/        # Residential, commercial, international listings
│   ├── vehicles/          # Cars, motorbikes, boats, showrooms, garages, parts
│   ├── classifieds/       # Buy/sell items, stores, categories
│   ├── services/          # Service providers & categories
│   ├── jobs/              # Jobs, freelancers, jobseekers, companies
│   ├── deals/             # Merchant deals, categories, merchants
│   ├── news/              # Articles, categories, tags
│   ├── events/            # Events, venue, categories
│   ├── advertisements/    # Banner ads, sponsored placements
│   └── core/              # Locations, prayer times, stocks, notifications
├── media/
├── static/
└── templates/

### config/urls.py
```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/",                  admin.site.urls),
    path("api/v1/auth/",            include("apps.accounts.urls")),
    path("api/v1/properties/",      include("apps.properties.urls")),
    path("api/v1/vehicles/",        include("apps.vehicles.urls")),
    path("api/v1/classifieds/",     include("apps.classifieds.urls")),
    path("api/v1/services/",        include("apps.services.urls")),
    path("api/v1/jobs/",            include("apps.jobs.urls")),
    path("api/v1/deals/",           include("apps.deals.urls")),
    path("api/v1/news/",            include("apps.news.urls")),
    path("api/v1/events/",          include("apps.events.urls")),
    path("api/v1/ads/",             include("apps.advertisements.urls")),
    path("api/v1/core/",            include("apps.core.urls")),
    path("api/schema/",             include("drf_spectacular.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### config/settings/base.py (key entries)
```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third-party
    "rest_framework",
    "rest_framework_simplejwt",
    "django_filters",
    "corsheaders",
    "storages",
    "drf_spectacular",
    # Local apps
    "apps.accounts",
    "apps.properties",
    "apps.vehicles",
    "apps.classifieds",
    "apps.services",
    "apps.jobs",
    "apps.deals",
    "apps.news",
    "apps.events",
    "apps.advertisements",
    "apps.core",
]

AUTH_USER_MODEL = "accounts.User"

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",
    ],
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 30,
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}
```

---

## 4. App: `accounts`

### Models
```python
# apps/accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    USER_TYPES = [
        ("individual",  "Individual"),
        ("agent",       "Real Estate Agent"),
        ("agency",      "Real Estate Agency"),
        ("company",     "Company / Employer"),
        ("freelancer",  "Freelancer"),
        ("merchant",    "Merchant / Business"),
    ]
    user_type    = models.CharField(max_length=20, choices=USER_TYPES, default="individual")
    phone        = models.CharField(max_length=20, blank=True)
    whatsapp     = models.CharField(max_length=20, blank=True)
    avatar       = models.ImageField(upload_to="avatars/", blank=True, null=True)
    bio          = models.TextField(blank=True)
    is_verified  = models.BooleanField(default=False)
    language     = models.CharField(max_length=5, default="ar")   # en | ar
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "users"


class RealEstateAgency(models.Model):
    name            = models.CharField(max_length=200)
    logo            = models.ImageField(upload_to="agencies/logos/")
    description     = models.TextField(blank=True)
    license_number  = models.CharField(max_length=50)
    phone           = models.CharField(max_length=20)
    email           = models.EmailField()
    address         = models.TextField(blank=True)
    website         = models.URLField(blank=True)
    verified        = models.BooleanField(default=False)
    properties_for_rent = models.PositiveIntegerField(default=0)
    properties_for_sale = models.PositiveIntegerField(default=0)
    instagram       = models.URLField(blank=True)
    facebook        = models.URLField(blank=True)
    linkedin        = models.URLField(blank=True)
    youtube         = models.URLField(blank=True)
    tiktok          = models.URLField(blank=True)
    created_at      = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Real Estate Agencies"


class RealEstateAgent(models.Model):
    user            = models.OneToOneField(User, on_delete=models.CASCADE, related_name="agent_profile")
    agency          = models.ForeignKey(RealEstateAgency, null=True, blank=True,
                                        on_delete=models.SET_NULL, related_name="agents")
    license_number  = models.CharField(max_length=50, blank=True)
    languages       = models.JSONField(default=list)    # ["English","Arabic","Hindi"]
    specializations = models.JSONField(default=list)    # ["Residential","Commercial"]
    verified        = models.BooleanField(default=False)
    listings_count  = models.PositiveIntegerField(default=0)


class Subscription(models.Model):
    PLANS = [
        ("free",       "Free"),
        ("basic",      "Basic"),
        ("premium",    "Premium"),
        ("enterprise", "Enterprise"),
    ]
    SECTIONS = [
        ("properties", "Properties"),
        ("vehicles",   "Vehicles"),
        ("classifieds","Classifieds"),
        ("services",   "Services"),
        ("jobs",       "Jobs"),
        ("deals",      "Deals"),
    ]
    user        = models.ForeignKey(User, on_delete=models.CASCADE, related_name="subscriptions")
    plan        = models.CharField(max_length=20, choices=PLANS)
    section     = models.CharField(max_length=20, choices=SECTIONS)
    start_date  = models.DateField()
    end_date    = models.DateField()
    is_active   = models.BooleanField(default=True)
    auto_renew  = models.BooleanField(default=False)
    price_paid  = models.DecimalField(max_digits=10, decimal_places=2, default=0)


class SavedSearch(models.Model):
    user        = models.ForeignKey(User, on_delete=models.CASCADE, related_name="saved_searches")
    section     = models.CharField(max_length=20)
    filters     = models.JSONField()
    name        = models.CharField(max_length=100, blank=True)
    notify      = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)


class Favourite(models.Model):
    CONTENT_TYPES = [
        ("property",   "Property"),
        ("vehicle",    "Vehicle"),
        ("classified", "Classified"),
        ("service",    "Service"),
        ("job",        "Job"),
        ("deal",       "Deal"),
        ("event",      "Event"),
    ]
    user         = models.ForeignKey(User, on_delete=models.CASCADE, related_name="favourites")
    content_type = models.CharField(max_length=20, choices=CONTENT_TYPES)
    object_id    = models.PositiveIntegerField()
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "content_type", "object_id")
```

### Serializers
```python
# apps/accounts/serializers.py
from rest_framework import serializers
from .models import User, RealEstateAgent, RealEstateAgency, Subscription

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model  = User
        fields = ["id","email","username","password","user_type",
                  "first_name","last_name","phone","whatsapp"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model  = User
        fields = ["id","email","username","first_name","last_name",
                  "phone","whatsapp","avatar","user_type","bio",
                  "is_verified","language","created_at"]
        read_only_fields = ["id","is_verified","created_at"]


class AgencySerializer(serializers.ModelSerializer):
    class Meta:
        model  = RealEstateAgency
        fields = "__all__"


class AgentSerializer(serializers.ModelSerializer):
    user   = UserProfileSerializer(read_only=True)
    agency = AgencySerializer(read_only=True)

    class Meta:
        model  = RealEstateAgent
        fields = "__all__"


class SubscriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Subscription
        fields = "__all__"
        read_only_fields = ["user"]


class FavouriteSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Favourite
        fields = ["id","content_type","object_id","created_at"]
```

### URLs
```python
# apps/accounts/urls.py
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

urlpatterns = [
    path("register/",                views.RegisterView.as_view()),
    path("login/",                   views.LoginView.as_view()),
    path("logout/",                  views.LogoutView.as_view()),
    path("token/refresh/",           TokenRefreshView.as_view()),
    path("profile/",                 views.ProfileView.as_view()),
    path("change-password/",         views.ChangePasswordView.as_view()),
    # Saved searches
    path("saved-searches/",          views.SavedSearchListCreateView.as_view()),
    path("saved-searches/<int:pk>/", views.SavedSearchDetailView.as_view()),
    # Favourites
    path("favourites/",              views.FavouriteListView.as_view()),
    path("favourites/toggle/",       views.FavouriteToggleView.as_view()),
    # Agents & Agencies
    path("agents/",                  views.AgentListView.as_view()),
    path("agents/<int:pk>/",         views.AgentDetailView.as_view()),
    path("agencies/",                views.AgencyListView.as_view()),
    path("agencies/<int:pk>/",       views.AgencyDetailView.as_view()),
    path("agencies/<int:pk>/listings/", views.AgencyListingsView.as_view()),
    # Subscriptions
    path("subscriptions/",           views.SubscriptionListView.as_view()),
    path("subscriptions/<int:pk>/",  views.SubscriptionDetailView.as_view()),
]
```

---

## 5. App: `properties`

### Sub-sections Observed
- Residential: Apartment, Villa, Villa Apartment, Studio, Penthouse, Townhouse, Compound, Land
- Commercial: Office, Retail, Warehouse, Showroom, Labour Camp, Industrial, Commercial Space
- International: UAE, Philippines, Turkey, UK, Lebanon, Cyprus
- Education directory: Nurseries, Schools, Universities, Training

### Key Search Filters (from UI)
- Purpose: For Rent / For Sale
- Category: Residential / Commercial
- Property Type (dropdown)
- Beds & Baths
- Price range (SYP / USD)
- Location (area search)
- More Filters: Furnishing, Contract type, Commission, Utilities, Amenities
- Sort: Default, Price Low-High, Price High-Low, Newest, Most Viewed
- View: List / Map

### Models
```python
# apps/properties/models.py
from django.db import models
from apps.accounts.models import User, RealEstateAgency, RealEstateAgent
from apps.core.models import Location

class PropertyListing(models.Model):
    # Enumerations
    PURPOSE_CHOICES = [
        ("For Rent", "For Rent"),
        ("For Sale", "For Sale"),
    ]
    CATEGORY_CHOICES = [
        ("Residential",   "Residential"),
        ("Commercial",    "Commercial"),
        ("International", "International"),
    ]
    PROPERTY_TYPES_RESIDENTIAL = [
        "Apartment","Villa","Villa Apartment","Studio",
        "Penthouse","Townhouse","Compound","Land",
    ]
    PROPERTY_TYPES_COMMERCIAL = [
        "Office","Retail","Warehouse","Showroom",
        "Labour Camp","Industrial","Commercial Space",
    ]
    FURNISHING_CHOICES = [
        ("Fully furnished",  "Fully furnished"),
        ("Semi-furnished",   "Semi-furnished"),
        ("Unfurnished",      "Unfurnished"),
        ("Fitted",           "Fitted"),
        ("Unfitted",         "Unfitted"),
    ]
    CONTRACT_CHOICES = [
        ("Annual contract",  "Annual contract"),
        ("Less than 1 year", "Less than 1 year"),
        ("More than 1 year", "More than 1 year"),
        ("Monthly",          "Monthly"),
    ]
    DEPOSIT_CHOICES = [
        ("1 Month",   "1 Month"),
        ("1/2 Month", "1/2 Month"),
        ("2 Months",  "2 Months"),
        ("None",      "None"),
    ]

    # Core
    title           = models.CharField(max_length=300)
    description     = models.TextField()
    purpose         = models.CharField(max_length=10, choices=PURPOSE_CHOICES)
    category        = models.CharField(max_length=15, choices=CATEGORY_CHOICES)
    property_type   = models.CharField(max_length=30)
    location        = models.ForeignKey(Location, on_delete=models.SET_NULL, null=True)
    address_detail  = models.CharField(max_length=300, blank=True)
    latitude        = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    longitude       = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)

    # Pricing
    price           = models.DecimalField(max_digits=12, decimal_places=2)
    price_per_sqm   = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    currency        = models.CharField(max_length=5, default="SYP")  # SYP | USD
    price_period    = models.CharField(max_length=10, default="month")  # month | year | total
    negotiable      = models.BooleanField(default=False)

    # Specs
    bedrooms        = models.CharField(max_length=20, blank=True)  # Studio | 1 | 2 | 3 | 4+
    bathrooms       = models.PositiveSmallIntegerField(null=True, blank=True)
    area_sqm        = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    floor_number    = models.PositiveSmallIntegerField(null=True, blank=True)
    total_floors    = models.PositiveSmallIntegerField(null=True, blank=True)
    # Commercial: number of people the office fits
    office_capacity = models.CharField(max_length=20, blank=True)  # 1-5 | 6-10 | 11-20 | 21-50 | 51-100

    # Furnishing & contract
    furnishing      = models.CharField(max_length=20, choices=FURNISHING_CHOICES, blank=True)
    contract_type   = models.CharField(max_length=20, choices=CONTRACT_CHOICES, blank=True)
    deposit         = models.CharField(max_length=20, choices=DEPOSIT_CHOICES, blank=True)
    no_commission   = models.BooleanField(default=False)

    # Utilities
    kahramaa_included  = models.BooleanField(default=False)  # Water & Electricity
    internet_included  = models.BooleanField(default=False)

    # Amenities (JSONField for flexible list of tags)
    # Possible values: "Security", "Car Park", "Shared Pool", "Shared Gym",
    # "Balcony", "Concierge", "Near Metro", "Pet-Friendly",
    # "Kitchen Appliances", "BBQ Area", "Private Pool", "Lounge",
    # "Kids Play Area", "Central A/C", "Elevator", "Maintenance Services"
    amenities       = models.JSONField(default=list)

    # Ownership
    posted_by       = models.ForeignKey(User, on_delete=models.CASCADE,
                                        related_name="property_listings")
    agency          = models.ForeignKey(RealEstateAgency, null=True, blank=True,
                                        on_delete=models.SET_NULL)
    agent           = models.ForeignKey(RealEstateAgent, null=True, blank=True,
                                        on_delete=models.SET_NULL)
    reference_code  = models.CharField(max_length=50, blank=True)

    # Status
    is_active       = models.BooleanField(default=True)
    is_featured     = models.BooleanField(default=False)
    is_promoted     = models.BooleanField(default=False)
    is_sold_rented  = models.BooleanField(default=False)
    views_count     = models.PositiveIntegerField(default=0)

    # Timestamps
    created_at      = models.DateTimeField(auto_now_add=True)
    updated_at      = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "property_listings"
        ordering = ["-is_featured", "-is_promoted", "-created_at"]
        indexes  = [
            models.Index(fields=["purpose", "category", "is_active"]),
            models.Index(fields=["price"]),
            models.Index(fields=["created_at"]),
        ]


class PropertyImage(models.Model):
    listing     = models.ForeignKey(PropertyListing, on_delete=models.CASCADE,
                                    related_name="images")
    image       = models.ImageField(upload_to="properties/images/")
    is_primary  = models.BooleanField(default=False)
    order       = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]


class NearbyAmenity(models.Model):
    TYPE_CHOICES = [
        ("metro",    "Metro Station"),
        ("bus",      "Bus Stop"),
        ("school",   "School"),
        ("hospital", "Hospital / Clinic"),
        ("mall",     "Mall / Supermarket"),
        ("mosque",   "Mosque"),
    ]
    listing      = models.ForeignKey(PropertyListing, on_delete=models.CASCADE,
                                     related_name="nearby")
    amenity_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    name         = models.CharField(max_length=200)
    distance_m   = models.PositiveIntegerField(null=True, blank=True)


class EducationInstitution(models.Model):
    TYPE_CHOICES = [
        ("nursery",    "Nursery"),
        ("school",     "School"),
        ("university", "University"),
        ("training",   "Training"),
    ]
    name        = models.CharField(max_length=200)
    inst_type   = models.CharField(max_length=15, choices=TYPE_CHOICES)
    description = models.TextField(blank=True)
    logo        = models.ImageField(upload_to="education/logos/", blank=True, null=True)
    location    = models.ForeignKey(Location, null=True, on_delete=models.SET_NULL)
    phone       = models.CharField(max_length=20, blank=True)
    email       = models.EmailField(blank=True)
    website     = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    created_at  = models.DateTimeField(auto_now_add=True)
```

### Serializers
```python
# apps/properties/serializers.py
from rest_framework import serializers
from .models import PropertyListing, PropertyImage, NearbyAmenity, EducationInstitution

class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model  = PropertyImage
        fields = ["id","image","is_primary","order"]

class NearbyAmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model  = NearbyAmenity
        fields = "__all__"

class PropertyListSerializer(serializers.ModelSerializer):
    """Lightweight — for listing pages (card view)"""
    primary_image = serializers.SerializerMethodField()
    area_name     = serializers.CharField(source="location.area", read_only=True)
    city_name     = serializers.CharField(source="location.city", read_only=True)

    class Meta:
        model  = PropertyListing
        fields = [
            "id","title","purpose","category","property_type",
            "price","currency","price_period","negotiable",
            "bedrooms","bathrooms","area_sqm",
            "furnishing","no_commission","amenities",
            "area_name","city_name","latitude","longitude",
            "is_featured","is_promoted","primary_image",
            "views_count","created_at","updated_at",
        ]

    def get_primary_image(self, obj):
        img = obj.images.filter(is_primary=True).first() or obj.images.first()
        return img.image.url if img else None


class PropertyDetailSerializer(PropertyListSerializer):
    """Full — for detail page"""
    images = PropertyImageSerializer(many=True, read_only=True)
    nearby = NearbyAmenitySerializer(many=True, read_only=True)

    class Meta(PropertyListSerializer.Meta):
        fields = PropertyListSerializer.Meta.fields + [
            "description","address_detail",
            "price_per_sqm","floor_number","total_floors",
            "office_capacity","contract_type","deposit",
            "kahramaa_included","internet_included",
            "reference_code","agency","agent",
            "images","nearby",
        ]
```

### Filters
```python
# apps/properties/filters.py
import django_filters
from .models import PropertyListing

class PropertyFilter(django_filters.FilterSet):
    min_price         = django_filters.NumberFilter(field_name="price",      lookup_expr="gte")
    max_price         = django_filters.NumberFilter(field_name="price",      lookup_expr="lte")
    min_area          = django_filters.NumberFilter(field_name="area_sqm",   lookup_expr="gte")
    max_area          = django_filters.NumberFilter(field_name="area_sqm",   lookup_expr="lte")
    area              = django_filters.CharFilter(field_name="location__area", lookup_expr="icontains")
    city              = django_filters.CharFilter(field_name="location__city", lookup_expr="icontains")
    no_commission     = django_filters.BooleanFilter()
    kahramaa_included = django_filters.BooleanFilter()
    internet_included = django_filters.BooleanFilter()

    class Meta:
        model  = PropertyListing
        fields = [
            "purpose","category","property_type",
            "bedrooms","bathrooms","furnishing",
            "contract_type","is_featured","is_active",
        ]
```

### URLs
```python
# apps/properties/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Main CRUD
    path("",                                  views.PropertyListCreateView.as_view()),
    path("<int:pk>/",                         views.PropertyDetailView.as_view()),
    path("<int:pk>/contact/",                 views.PropertyContactView.as_view()),
    path("<int:pk>/request-callback/",        views.RequestCallbackView.as_view()),
    path("<int:pk>/similar/",                 views.SimilarPropertiesView.as_view()),

    # Sub-sections
    path("residential/",                      views.ResidentialListView.as_view()),
    path("commercial/",                       views.CommercialListView.as_view()),
    path("international/",                    views.InternationalListView.as_view()),

    # Agents
    path("agents/",                           views.AgentListView.as_view()),
    path("agents/<int:pk>/",                  views.AgentDetailView.as_view()),
    path("agents/<int:pk>/listings/",         views.AgentListingsView.as_view()),

    # Agencies
    path("agencies/",                         views.AgencyListView.as_view()),
    path("agencies/<int:pk>/",               views.AgencyDetailView.as_view()),
    path("agencies/<int:pk>/listings/",      views.AgencyListingsView.as_view()),

    # Education
    path("nurseries/",                        views.NurseryListView.as_view()),
    path("schools/",                          views.SchoolListView.as_view()),
    path("universities/",                     views.UniversityListView.as_view()),
    path("training/",                         views.TrainingListView.as_view()),

    # Utilities
    path("locations/",                        views.LocationListView.as_view()),
    path("popular-locations/",               views.PopularLocationsView.as_view()),
    path("popular-searches/",               views.PopularSearchesView.as_view()),
    path("saved-searches/",                 views.SaveSearchView.as_view()),
]
```

---

## 6. App: `vehicles`

### Sub-sections Observed
- Cars for Sale (7,572+ listings)
- Cars for Rent
- Commercial Vehicles
- Showrooms (Featured: Alfardan BMW, Almana Used Cars, Automall, NBK Mercedes, Q-auto)
- Rental Companies
- Car Parts & Accessories
- Garages
- Special Plate Numbers (974-branded)
- Motorbikes
- Boats & Yachts

### Key Search Filters (from UI)
- Listing type: Buy / Rent / Sell
- Make (brand)
- Model
- Trim
- Price range (min/max SYP / USD)
- Year (oldest–newest)
- Mileage
- Fuel type (Petrol, Diesel, Electric, Hybrid, Gas)
- Gear type (Automatic, Manual)
- Engine size
- Wheel drive (All, Front, Rear, 4WD)
- Body style (SUV, Sedan, Hatchback, Coupe, Pickup, Van, Convertible)
- Color (exterior & interior)
- Cylinders
- Doors / Seats
- Condition (Brand New / Used)
- Under warranty
- Computer check / inspection report
- Import source
- Insurance type
- Features (Convenience, Entertainment, Exterior, Safety)
- Sort: Default, Price, Mileage, Year, Newest

### Models
```python
# apps/vehicles/models.py
from django.db import models
from apps.accounts.models import User
from apps.core.models import Location

class VehicleMake(models.Model):
    name    = models.CharField(max_length=100, unique=True)
    logo    = models.ImageField(upload_to="vehicles/makes/", blank=True)
    popular = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class VehicleModel(models.Model):
    make = models.ForeignKey(VehicleMake, on_delete=models.CASCADE, related_name="models")
    name = models.CharField(max_length=100)

    class Meta:
        unique_together = ("make", "name")

    def __str__(self):
        return f"{self.make.name} {self.name}"


class VehicleListing(models.Model):
    LISTING_TYPES = [("sale","For Sale"),("rent","For Rent")]
    VEHICLE_CATEGORIES = [
        ("car",        "Car"),
        ("commercial", "Commercial Vehicle"),
        ("motorbike",  "Motorbike"),
        ("boat",       "Boat & Yacht"),
    ]
    FUEL_TYPES = [
        ("Petrol","Petrol"),("Diesel","Diesel"),
        ("Electric","Electric"),("Hybrid","Hybrid"),("Gas","Gas"),
    ]
    GEAR_TYPES = [
        ("Automatic","Automatic"),("Manual","Manual"),("Semi-Auto","Semi-Automatic"),
    ]
    WHEEL_DRIVE_CHOICES = [
        ("All","All-Wheel Drive"),("Front","Front-Wheel Drive"),
        ("Rear","Rear-Wheel Drive"),("4WD","4WD"),
    ]
    BODY_STYLE_CHOICES = [
        ("SUV","SUV"),("Sedan","Sedan"),("Hatchback","Hatchback"),
        ("Coupe","Coupe"),("Pickup","Pickup"),("Van","Van"),
        ("Convertible","Convertible"),("Crossover","Crossover"),
        ("Wagon","Station Wagon"),("Minivan","Minivan"),
    ]
    CONDITION_CHOICES = [("Brand New","Brand New"),("Used","Used")]
    IMPORT_CHOICES = [
        ("Syria","Syria"),("USA","USA"),("Japan","Japan"),
        ("Europe","Europe"),("Other","Other"),
    ]
    INSURANCE_CHOICES = [
        ("Full/Comprehensive","Full/Comprehensive"),
        ("Third Party","Third Party"),
        ("None","None"),
    ]

    # Core
    listing_type = models.CharField(max_length=10, choices=LISTING_TYPES)
    category     = models.CharField(max_length=15, choices=VEHICLE_CATEGORIES, default="car")
    make         = models.ForeignKey(VehicleMake,  on_delete=models.SET_NULL, null=True)
    model        = models.ForeignKey(VehicleModel, on_delete=models.SET_NULL, null=True)
    trim         = models.CharField(max_length=100, blank=True)
    year         = models.PositiveSmallIntegerField()
    title        = models.CharField(max_length=300)
    description  = models.TextField()
    price        = models.DecimalField(max_digits=12, decimal_places=2)
    currency     = models.CharField(max_length=5, default="SYP")  # SYP | USD

    # Specs
    mileage      = models.PositiveIntegerField(null=True, blank=True)
    fuel_type    = models.CharField(max_length=20, choices=FUEL_TYPES, blank=True)
    gear_type    = models.CharField(max_length=15, choices=GEAR_TYPES, blank=True)
    engine_size  = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    cylinders    = models.PositiveSmallIntegerField(null=True, blank=True)
    wheel_drive  = models.CharField(max_length=10, choices=WHEEL_DRIVE_CHOICES, blank=True)
    body_style   = models.CharField(max_length=20, choices=BODY

---

## 25. i18n & Translation Strategy (EN / AR)

### The Problem with Django's Built-in `gettext` for an API

Django's `gettext_lazy` / `_(...)` on choice display labels works for **server-rendered HTML** (templates, admin).
In a DRF API, serializers return the raw **DB-stored value** (e.g. `"For Rent"`), not the translated label.
The `Accept-Language` header activates Django's language middleware, but only for template rendering —
it has no automatic effect on what `CharField(choices=...)` returns in a JSON response.

**Conclusion:** Do not rely on Django's built-in translation system alone for a headless API.
You need an explicit API-first strategy for both choice fields and free-text content.

---

### Two-Layer Strategy (Recommended for Scale)

| Layer | What it covers | Tool |
|---|---|---|
| **Layer 1 — Choices** | Enum/choice fields (Purpose, Furnishing, Fuel Type, Condition, etc.) | Choices metadata endpoint |
| **Layer 2 — Content** | Free-text fields (title, description, name, bio) | `django-modeltranslation` |

---

### Layer 1 — Choice Fields: Metadata Endpoint

**How it works:**
- DB stores a language-agnostic key (e.g. `"for_rent"`, `"residential"`, `"automatic"`).
- A single endpoint `GET /api/v1/core/choices/` returns every choice set with labels in **both** languages.
- Angular caches this on app init and uses the key to look up the display label — no extra API calls per listing.

**Why this is scalable:**
- Adding Arabic (or a 3rd language) = add one key per tuple in a Python dict. Zero migrations.
- All listing serializers stay unchanged; they continue to return the stored key.
- Frontend switching between EN ↔ AR is instant (local lookup, no round-trip).

#### Backend — `apps/core/choices.py`
```python
# apps/core/choices.py
# Single source of truth for all translatable choices across all apps.

CHOICES_REGISTRY = {
    "property_purpose": [
        {"value": "for_rent",  "label_en": "For Rent",  "label_ar": "للإيجار"},
        {"value": "for_sale",  "label_en": "For Sale",  "label_ar": "للبيع"},
    ],
    "property_category": [
        {"value": "residential",   "label_en": "Residential",   "label_ar": "سكني"},
        {"value": "commercial",    "label_en": "Commercial",    "label_ar": "تجاري"},
        {"value": "international", "label_en": "International", "label_ar": "دولي"},
    ],
    "furnishing": [
        {"value": "fully_furnished", "label_en": "Fully Furnished", "label_ar": "مفروش بالكامل"},
        {"value": "semi_furnished",  "label_en": "Semi-Furnished",  "label_ar": "مفروش جزئياً"},
        {"value": "unfurnished",     "label_en": "Unfurnished",     "label_ar": "غير مفروش"},
        {"value": "fitted",          "label_en": "Fitted",          "label_ar": "مجهز"},
        {"value": "unfitted",        "label_en": "Unfitted",        "label_ar": "غير مجهز"},
    ],
    "contract_type": [
        {"value": "annual",       "label_en": "Annual Contract",  "label_ar": "عقد سنوي"},
        {"value": "less_1yr",     "label_en": "Less than 1 Year", "label_ar": "أقل من سنة"},
        {"value": "more_1yr",     "label_en": "More than 1 Year", "label_ar": "أكثر من سنة"},
        {"value": "monthly",      "label_en": "Monthly",          "label_ar": "شهري"},
    ],
    "vehicle_fuel_type": [
        {"value": "petrol",   "label_en": "Petrol",   "label_ar": "بنزين"},
        {"value": "diesel",   "label_en": "Diesel",   "label_ar": "ديزل"},
        {"value": "electric", "label_en": "Electric", "label_ar": "كهربائي"},
        {"value": "hybrid",   "label_en": "Hybrid",   "label_ar": "هجين"},
        {"value": "gas",      "label_en": "Gas",      "label_ar": "غاز"},
    ],
    "vehicle_gear_type": [
        {"value": "automatic", "label_en": "Automatic",       "label_ar": "أوتوماتيك"},
        {"value": "manual",    "label_en": "Manual",          "label_ar": "يدوي"},
        {"value": "semi_auto", "label_en": "Semi-Automatic",  "label_ar": "نصف أوتوماتيك"},
    ],
    "vehicle_body_style": [
        {"value": "suv",         "label_en": "SUV",           "label_ar": "دفع رباعي"},
        {"value": "sedan",       "label_en": "Sedan",         "label_ar": "سيدان"},
        {"value": "hatchback",   "label_en": "Hatchback",     "label_ar": "هاتشباك"},
        {"value": "coupe",       "label_en": "Coupe",         "label_ar": "كوبيه"},
        {"value": "pickup",      "label_en": "Pickup",        "label_ar": "بيك أب"},
        {"value": "van",         "label_en": "Van",           "label_ar": "فان"},
        {"value": "convertible", "label_en": "Convertible",   "label_ar": "مكشوف"},
    ],
    "vehicle_condition": [
        {"value": "brand_new", "label_en": "Brand New", "label_ar": "جديد"},
        {"value": "used",      "label_en": "Used",      "label_ar": "مستعمل"},
    ],
    "user_type": [
        {"value": "individual",  "label_en": "Individual",            "label_ar": "فرد"},
        {"value": "agent",       "label_en": "Real Estate Agent",     "label_ar": "وكيل عقاري"},
        {"value": "agency",      "label_en": "Real Estate Agency",    "label_ar": "وكالة عقارية"},
        {"value": "company",     "label_en": "Company / Employer",    "label_ar": "شركة / صاحب عمل"},
        {"value": "freelancer",  "label_en": "Freelancer",            "label_ar": "مستقل"},
        {"value": "merchant",    "label_en": "Merchant / Business",   "label_ar": "تاجر / صاحب نشاط"},
    ],
    # Add more choice sets here as new apps are built (jobs, classifieds, etc.)
}
```

#### Backend — View & URL
```python
# apps/core/views.py (add this view)
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .choices import CHOICES_REGISTRY

@api_view(["GET"])
@permission_classes([AllowAny])
def choices_view(request):
    """Returns all translatable choices for EN and AR. Cached by Angular on app init."""
    return Response(CHOICES_REGISTRY)

# apps/core/urls.py
path("choices/", choices_view),
```

#### API Response Example
```json
GET /api/v1/core/choices/

{
  "property_purpose": [
    {"value": "for_rent", "label_en": "For Rent", "label_ar": "للإيجار"},
    {"value": "for_sale", "label_en": "For Sale", "label_ar": "للبيع"}
  ],
  "vehicle_fuel_type": [
    {"value": "petrol",   "label_en": "Petrol",   "label_ar": "بنزين"},
    {"value": "electric", "label_en": "Electric", "label_ar": "كهربائي"}
  ]
}
```

#### Angular Integration
```typescript
// core/services/choices.service.ts
@Injectable({ providedIn: 'root' })
export class ChoicesService {
  private choices = signal<Record<string, ChoiceItem[]>>({});

  load() {
    return this.http.get<Record<string, ChoiceItem[]>>('/api/v1/core/choices/').pipe(
      tap(data => this.choices.set(data))
    );
  }

  // Call with current language from ngx-translate
  getLabel(choiceSet: string, value: string, lang: 'en' | 'ar'): string {
    const item = this.choices()[choiceSet]?.find(c => c.value === value);
    return item ? item[`label_${lang}`] : value;
  }

  getOptions(choiceSet: string, lang: 'en' | 'ar') {
    return (this.choices()[choiceSet] ?? []).map(c => ({
      value: c.value,
      label: c[`label_${lang}`],
    }));
  }
}
```

```typescript
// app.config.ts — load choices before routes activate
export const appConfig: ApplicationConfig = {
  providers: [
    provideRouter(routes),
    {
      provide: APP_INITIALIZER,
      useFactory: (choices: ChoicesService) => () => choices.load(),
      deps: [ChoicesService],
      multi: true,
    },
  ],
};
```

---

### Layer 2 — Content Fields: `django-parler`

For fields like `title`, `description`, `name`, `bio` where EN and AR are different strings,
**all models use `django-parler`** instead of manual `_en`/`_ar` columns or `django-modeltranslation`.

**Why parler over modeltranslation:**

| | `django-parler` | `django-modeltranslation` | Manual `_en`/`_ar` |
|---|---|---|---|
| DB schema | Separate `{model}_translation` table | Extra columns on main table | Extra columns on main table |
| Adding a 3rd language | Zero migrations | New migration per translated model | Rewrite every model |
| DRF integration | `django-parler-rest` (clean) | Custom serializer needed | Custom serializer needed |
| `obj.title` access | Returns active language automatically | Returns active language automatically | Manual `obj.title_en` / `obj.title_ar` |
| Admin | Built-in tabbed UI | Decent | Manual |

#### Installation & Settings
```bash
pip install django-parler django-parler-rest
```

```python
# config/settings/base.py
INSTALLED_APPS = [
    "django.contrib.admin",
    ...
    "parler",
]

LANGUAGES = [
    ("en", "English"),
    ("ar", "Arabic"),
]
LANGUAGE_CODE = "ar"   # default / fallback language

PARLER_LANGUAGES = {
    None: (
        {"code": "en"},
        {"code": "ar"},
    ),
    "default": {
        "fallback": "ar",          # fall back to Arabic if EN translation missing
        "hide_untranslated": False,
    },
}
```

#### Model Pattern — `TranslatableModel`
```python
from parler.models import TranslatableModel, TranslatedFields

class ClassifiedListing(TranslatableModel):
    # ── Translatable free-text fields ────────────────────────────────
    translations = TranslatedFields(
        title       = models.CharField(max_length=300),
        description = models.TextField(),
    )

    # ── Non-translatable fields stay on the main model ───────────────
    price      = models.DecimalField(max_digits=12, decimal_places=2)
    currency   = models.CharField(max_length=5, default="SYP")
    is_active  = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
```

DB result:
```
classifieds_classifiedlisting         ← main table (price, currency, is_active …)
classifieds_classifiedlisting_translation  ← language rows (language_code, master_id, title, description)
```

#### Serializer Pattern — `TranslatableModelSerializer`
```python
from parler_rest.serializers import TranslatableModelSerializer
from parler_rest.fields import TranslatedFieldsField

class ClassifiedListingSerializer(TranslatableModelSerializer):
    translations = TranslatedFieldsField(shared_model=ClassifiedListing)

    class Meta:
        model  = ClassifiedListing
        fields = ["id", "translations", "price", "currency", "is_active", "created_at"]
```

#### API Response — both languages returned at once
```json
GET /api/v1/classifieds/42/

{
  "id": 42,
  "translations": {
    "en": {"title": "Modern apartment in Damascus", "description": "Spacious 3-bed..."},
    "ar": {"title": "شقة حديثة في دمشق",            "description": "شقة واسعة 3 غرف..."}
  },
  "price": "500000",
  "currency": "SYP",
  "is_active": true
}
```

Angular picks the right language from `translations[user.language]` — no re-fetch needed.

#### Writing with parler (create / update)
```python
# Create with translations
listing = ClassifiedListing.objects.create(price=500000, currency="SYP")
listing.set_current_language("en")
listing.title       = "Modern apartment in Damascus"
listing.description = "Spacious 3-bed flat, fully furnished."
listing.save()
listing.set_current_language("ar")
listing.title       = "شقة حديثة في دمشق"
listing.description = "شقة واسعة 3 غرف، مفروشة بالكامل."
listing.save()

# Or via DRF — the serializer handles both languages from the translations dict
```

#### Migrations
```bash
python manage.py makemigrations   # creates {model}_translation tables
python manage.py migrate
```

No `translation.py` registration files needed — parler reads `TranslatedFields()` directly from the model.

---

### Decision Summary

| Field Type | Example | Strategy | Notes |
|---|---|---|---|
| Choice / enum | `purpose`, `fuel_type`, `furnishing` | Choices metadata endpoint (`/api/v1/core/choices/`) | Keys stored in DB; labels resolved client-side |
| Free-text content | `title`, `description`, `name`, `bio` | `django-parler` `TranslatedFields()` | Separate translation table; `translations` dict in API |
| Location names | `city`, `area` | `django-parler` on `Location` & `Governorate` | Returned in both languages in one response |
| Static UI strings | Buttons, menus, labels | `ngx-translate` JSON files in Angular | Purely frontend; no backend involvement |

### Adding a 3rd Language Later (e.g. Hindi / Urdu)
- **Choices**: Add `"label_hi": "..."` to every entry in `CHOICES_REGISTRY`. Deploy. Done — zero migrations.
- **Content**: Add `{"code": "hi"}` to `PARLER_LANGUAGES` in settings. Run `makemigrations` / `migrate`. New rows in existing translation tables — **no schema changes to main tables**.
- **Angular**: Add a `hi.json` locale file to `ngx-translate` assets. No API changes needed.

---

## 26. SEO Strategy — Backend vs Frontend

### Why Pure Angular (CSR) Fails for SEO

Angular is a Client-Side Rendered (CSR) SPA. Without extra steps, a crawler or link preview bot receives:
```html
<!doctype html>
<html>
  <head><title>barmha</title></head>
  <body><app-root></app-root></body>   ← empty shell
</html>
```
JavaScript hasn't run yet, so there is no content, no `<meta>` tags, no structured data.

**Google** can eventually execute JS and index the page — but with a crawl delay of days and wasted crawl budget.
**WhatsApp, Facebook, Twitter/X, LinkedIn** link previews **never** execute JavaScript.
Since WhatsApp is the dominant sharing channel in Syria, missing Open Graph tags means every shared listing link shows no title, no image, no description.

---

### Recommended Architecture: Angular SSR (`@angular/ssr`)

The correct fix is **Angular Universal SSR** — Angular's built-in server-side rendering via `@angular/ssr`.
A Node.js server pre-renders each page on first request, returning fully-populated HTML.
After that, Angular hydrates and takes over as a normal SPA.

```
Browser / Bot
     │
     ▼
  Nginx
  ├─ /api/v1/*  ──────────────────────► Django (DRF)
  ├─ /sitemap.xml  ───────────────────► Django
  ├─ /robots.txt  ────────────────────► Django (or static file)
  └─ /*  ─────────────────────────────► Node.js (Angular SSR)
                                              │
                                              ▼
                                    fetch data from DRF API
                                    render full HTML + meta tags
                                    return to crawler / browser
```

#### Setup
```bash
ng add @angular/ssr   # adds server.ts, app.config.server.ts, SSR build config
```

---

### Responsibility Split

| SEO Concern | Owned By | How |
|---|---|---|
| `sitemap.xml` | **Django** | `django.contrib.sitemaps` — dynamic, auto-updated |
| `robots.txt` | **Django** (or Nginx static) | Simple static file served at `/robots.txt` |
| `<title>` tag | **Angular SSR** + `Title` service | Set per route during SSR; updated client-side after hydration |
| `<meta name="description">` | **Angular SSR** + `Meta` service | Same pattern as title |
| Open Graph (`og:title`, `og:image`, `og:description`) | **Angular SSR** | Critical for WhatsApp/social — must be in initial HTML |
| `<link rel="canonical">` | **Angular SSR** | Set per route based on current URL |
| `hreflang` (EN / AR) | **Angular SSR** | `<link rel="alternate" hreflang="ar" href="...">` |
| JSON-LD structured data | **Angular SSR** | Inject `<script type="application/ld+json">` during SSR |
| API SEO data fields | **Django** | `meta_title`, `meta_description`, `og_image` fields on listing models |
| Crawl budget (pagination) | **Django** | `?page=` responses include `Link: <...>; rel="next"` headers |

---

### Django: Sitemap

```python
# apps/properties/sitemaps.py
from django.contrib.sitemaps import Sitemap
from .models import PropertyListing

class PropertySitemap(Sitemap):
    changefreq = "daily"
    priority    = 0.8
    protocol    = "https"

    def items(self):
        return PropertyListing.objects.filter(is_active=True).order_by("-updated_at")

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        # Must match Angular's route structure
        return f"/en/properties/{obj.pk}/"

# apps/vehicles/sitemaps.py — same pattern for VehicleListing
# apps/news/sitemaps.py — same pattern for articles
```

```python
# config/urls.py
from django.contrib.sitemaps.views import sitemap
from apps.properties.sitemaps import PropertySitemap
from apps.vehicles.sitemaps import VehicleSitemap
from apps.news.sitemaps import NewsSitemap

sitemaps = {
    "properties": PropertySitemap,
    "vehicles":   VehicleSitemap,
    "news":       NewsSitemap,
}

urlpatterns = [
    ...
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("robots.txt",  include("apps.core.robots_urls")),
]
```

#### `robots.txt`
```
User-agent: *
Allow: /

Sitemap: https://www.barmha.com/sitemap.xml

# Block internal/auth pages from crawlers
Disallow: /api/
Disallow: /admin/
Disallow: /en/account/
Disallow: /ar/account/
```

---

### Django: SEO Fields on Listing Models

Add optional SEO override fields to major listing models so editors/admins can write custom meta per listing:

```python
# Mixin to add to PropertyListing, VehicleListing, NewsArticle, etc.
class SeoMixin(models.Model):
    meta_title       = models.CharField(max_length=70, blank=True)   # overrides auto-generated title
    meta_description = models.CharField(max_length=160, blank=True)  # overrides auto-generated description
    og_image         = models.ImageField(upload_to="seo/og/", blank=True, null=True)  # social share image

    class Meta:
        abstract = True
```

The DRF serializer exposes these fields. If blank, Angular SSR falls back to auto-generating the meta tags from `title`, `description`, and `images[0]`.

---

### Angular SSR: Meta Tags Per Route

```typescript
// apps/properties/property-detail/property-detail.component.ts
import { Component, inject, OnInit } from '@angular/core';
import { Meta, Title } from '@angular/platform-browser';
import { DOCUMENT } from '@angular/common';
import { ActivatedRoute } from '@angular/router';
import { TranslateService } from '@ngx-translate/core';

@Component({ ... })
export class PropertyDetailComponent implements OnInit {
  private meta      = inject(Meta);
  private title     = inject(Title);
  private document  = inject(DOCUMENT);
  private route     = inject(ActivatedRoute);
  private translate = inject(TranslateService);

  listing: PropertyListing | null = null;

  ngOnInit() {
    this.route.data.subscribe(({ listing }) => {
      this.listing = listing;
      this.setSeo(listing);
    });
  }

  private setSeo(listing: PropertyListing) {
    const lang    = this.translate.currentLang as 'en' | 'ar';
    const pageTitle = listing.meta_title || listing[`title_${lang}`];
    const desc      = listing.meta_description || listing[`description_${lang}`]?.slice(0, 160);
    const image     = listing.og_image || listing.primary_image;
    const url       = `https://www.barmha.com/${lang}/properties/${listing.id}/`;

    // <title>
    this.title.setTitle(`${pageTitle} | barmha.com`);

    // Standard meta
    this.meta.updateTag({ name: 'description', content: desc });

    // Open Graph — critical for WhatsApp / Facebook / Twitter
    this.meta.updateTag({ property: 'og:title',       content: pageTitle });
    this.meta.updateTag({ property: 'og:description',  content: desc });
    this.meta.updateTag({ property: 'og:image',        content: image });
    this.meta.updateTag({ property: 'og:url',          content: url });
    this.meta.updateTag({ property: 'og:type',         content: 'product' });
    this.meta.updateTag({ property: 'og:locale',       content: lang === 'ar' ? 'ar_QA' : 'en_QA' });

    // Twitter Card
    this.meta.updateTag({ name: 'twitter:card',        content: 'summary_large_image' });
    this.meta.updateTag({ name: 'twitter:title',       content: pageTitle });
    this.meta.updateTag({ name: 'twitter:image',       content: image });

    // Canonical + hreflang
    this.setCanonical(url);
    this.setHreflang(listing.id);
  }

  private setCanonical(url: string) {
    let link = this.document.querySelector<HTMLLinkElement>('link[rel="canonical"]');
    if (!link) {
      link = this.document.createElement('link');
      link.setAttribute('rel', 'canonical');
      this.document.head.appendChild(link);
    }
    link.setAttribute('href', url);
  }

  private setHreflang(id: number) {
    const base = `https://www.barmha.com`;
    const pairs = [
      { lang: 'en', href: `${base}/en/properties/${id}/` },
      { lang: 'ar', href: `${base}/ar/properties/${id}/` },
    ];
    pairs.forEach(({ lang, href }) => {
      let link = this.document.querySelector<HTMLLinkElement>(`link[rel="alternate"][hreflang="${lang}"]`);
      if (!link) {
        link = this.document.createElement('link');
        link.setAttribute('rel', 'alternate');
        link.setAttribute('hreflang', lang);
        this.document.head.appendChild(link);
      }
      link.setAttribute('href', href);
    });
  }
}
```

---

### Angular SSR: JSON-LD Structured Data (Google Rich Results)

For listing pages, inject JSON-LD so Google can show rich results (price, location, images in search):

```typescript
// Inject inside setSeo() after meta tags

private setJsonLd(listing: PropertyListing, lang: 'en' | 'ar') {
  const schema = {
    "@context": "https://schema.org",
    "@type": "RealEstateListing",
    "name":        listing[`title_${lang}`],
    "description": listing[`description_${lang}`],
    "url":         `https://www.barmha.com/${lang}/properties/${listing.id}/`,
    "image":       listing.primary_image,
    "offers": {
      "@type":         "Offer",
      "price":         listing.price,
      "priceCurrency": listing.currency,
    },
    "address": {
      "@type":           "PostalAddress",
      "addressLocality": listing[`city_${lang}`],
      "addressCountry":  "SY",
    },
  };

  let script = this.document.querySelector<HTMLScriptElement>('script[type="application/ld+json"]');
  if (!script) {
    script = this.document.createElement('script');
    script.setAttribute('type', 'application/ld+json');
    this.document.head.appendChild(script);
  }
  script.textContent = JSON.stringify(schema);
}
```

Use `"JobPosting"` schema for jobs, `"Product"` for classifieds, `"Event"` for events — Google indexes all of them for rich results.

---

### SSR Route Resolver (Data Pre-fetching)

The SSR server must fetch listing data before rendering so meta tags are present in the initial HTML:

```typescript
// apps/properties/property.resolver.ts
import { inject }         from '@angular/core';
import { ResolveFn }      from '@angular/router';
import { PropertiesService } from './properties.service';

export const propertyResolver: ResolveFn<PropertyListing> =
  (route) => inject(PropertiesService).getById(+route.paramMap.get('id')!);

// In routing:
{
  path: 'properties/:id',
  component: PropertyDetailComponent,
  resolve: { listing: propertyResolver },  // data is ready before component init
}
```

---

### Decision Summary

| Task | Django (Backend) | Angular SSR (Node.js) | Angular (Client) |
|---|---|---|---|
| `sitemap.xml` | ✅ Primary owner | — | — |
| `robots.txt` | ✅ Serves static file | — | — |
| Open Graph / social preview | — | ✅ Must be SSR (WhatsApp/FB don't run JS) | ✅ Updates on navigation |
| `<title>` + `<meta description>` | — | ✅ Initial render | ✅ Updates on navigation |
| `hreflang` EN/AR | — | ✅ Initial render | ✅ Updates on navigation |
| JSON-LD structured data | — | ✅ Initial render | ✅ Updates on navigation |
| SEO field data (`meta_title`, `og_image`) | ✅ Stores & serves via API | — | — |
| Canonical URLs | — | ✅ SSR sets correct URL | ✅ Updates on navigation |
| Crawl headers (`Link: rel=next`) | ✅ DRF pagination response | — | — |

### Key Rules
1. **Open Graph tags must be present in the initial HTML** — Angular SSR is non-negotiable if social sharing matters (it does in Syria).
2. **`sitemap.xml` belongs to Django** — it has direct DB access and knows all active listings.
3. **`robots.txt` can be a plain static file** served by Nginx or Django — no logic needed.
4. **Re-use the same `setSeo()` call** on both SSR and client-side navigation — the `Meta` and `Title` services work identically in both environments with `@angular/ssr`.

---

## 27. AI Crawler & AEO Strategy (GPT / Perplexity / Claude)

### What is AEO / GEO?

**AEO (Answer Engine Optimization)** / **GEO (Generative Engine Optimization)** is the practice of making your site discoverable and queryable by AI assistants:
- **ChatGPT** (GPTBot crawler + GPT Actions)
- **Perplexity** (PerplexityBot)
- **Claude** (ClaudeBot / Anthropic)
- **Copilot / Bing** (Bingbot, uses same index)
- **Gemini** (Google-Extended)

When someone asks "find me a 3-bedroom apartment for rent in Damascus under 5,000,000 SYP", barmha.com should appear in AI-generated answers. This requires explicit configuration — AI bots will not figure it out on their own.

---

### Layer 1 — `robots.txt`: Control Which AI Bots Can Crawl

Update `robots.txt` (served by Django or Nginx at `/robots.txt`):

```
# Standard search engines
User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

# AI crawlers — allow all public listing pages
User-agent: GPTBot
Allow: /en/
Allow: /ar/
Allow: /api/v1/properties/
Allow: /api/v1/vehicles/
Allow: /api/v1/classifieds/
Allow: /api/v1/jobs/
Allow: /api/v1/news/
Allow: /api/v1/events/
Allow: /api/v1/deals/
Disallow: /api/v1/auth/
Disallow: /api/v1/ads/
Disallow: /admin/

User-agent: PerplexityBot
Allow: /
Disallow: /admin/
Disallow: /api/v1/auth/

User-agent: ClaudeBot
Allow: /
Disallow: /admin/
Disallow: /api/v1/auth/

User-agent: Google-Extended       # Gemini training
Allow: /

User-agent: anthropic-ai
Allow: /

# Block AI training bots you don't want (optional)
# User-agent: CCBot
# Disallow: /

Sitemap: https://www.barmha.com/sitemap.xml
Sitemap: https://www.barmha.com/sitemap-news.xml
```

---

### Layer 2 — `llms.txt`: LLM-Readable Site Summary

`llms.txt` is a new emerging convention (analogous to `robots.txt`) — a plain Markdown file at `/llms.txt` that gives LLMs a structured overview of what the site is, what data it has, and how to query it. LLMs like Claude and Perplexity actively look for this file.

```python
# apps/core/views.py
from django.http import HttpResponse

def llms_txt(request):
    content = """# barmha.com

> Syria's leading community classifieds platform — real estate, vehicles, jobs, deals, news, and events.

## What barmha.com offers

- **Properties**: Thousands of residential and commercial listings for rent and sale across Syria. Filter by governorate, area, price, bedrooms, furnishing, and more.
- **Vehicles**: Cars for sale and rent, motorbikes, boats, commercial vehicles. Filter by make, model, year, mileage, fuel type.
- **Classifieds**: Buy and sell furniture, electronics, fashion, kids items, pets, sports equipment.
- **Jobs**: Job listings, freelancer profiles, company profiles, quick apply.
- **Deals**: Merchant deals, Buy1Get1, discounts, bundles across Syria.
- **News**: Syria, Middle East, world news, sports, lifestyle, business.
- **Events**: Community events in Syria with date, location, category filters.
- **Services**: Service providers across 13 categories.

## API — Machine-Readable Data

All listings are available via a public REST API. No authentication required for read-only access.

- Properties list: https://www.barmha.com/api/v1/properties/
- Property detail: https://www.barmha.com/api/v1/properties/{id}/
- Vehicles list:   https://www.barmha.com/api/v1/vehicles/
- Jobs list:       https://www.barmha.com/api/v1/jobs/
- News list:       https://www.barmha.com/api/v1/news/
- Events list:     https://www.barmha.com/api/v1/events/
- Deals list:      https://www.barmha.com/api/v1/deals/
- Full OpenAPI spec: https://www.barmha.com/api/schema/swagger-ui/

## Filtering Examples

- Apartments for rent in Damascus under 5000000 SYP: /api/v1/properties/?purpose=for_rent&property_type=Apartment&max_price=5000000&currency=SYP
- Used Toyota cars under 5000 USD: /api/v1/vehicles/?listing_type=sale&fuel_type=petrol&max_price=5000&currency=USD
- Jobs in Damascus: /api/v1/jobs/?location=Damascus

## Languages

All content available in English and Arabic. Add `Accept-Language: ar` header for Arabic responses.

## Location

Syria (SY). Primary currency: SYP (Syrian Pound) / USD.
"""
    return HttpResponse(content, content_type="text/plain; charset=utf-8")
```

```python
# config/urls.py
path("llms.txt",  views.llms_txt),
path("llms-full.txt", views.llms_full_txt),  # optional: more detailed version
```

---

### Layer 3 — GPT Actions / OpenAI Plugin

This lets ChatGPT query barmha.com's API directly when a user asks a question. ChatGPT reads the manifest and calls your API on behalf of the user.

#### `/.well-known/ai-plugin.json`
```python
# apps/core/views.py
import json
from django.http import JsonResponse

def ai_plugin_manifest(request):
    return JsonResponse({
        "schema_version": "v1",
        "name_for_human": "barmha.com",
        "name_for_model": "barmha",
        "description_for_human": "Search Syria's leading classifieds platform — properties, vehicles, jobs, deals, news, and events.",
        "description_for_model": (
            "Use barmha to search real estate listings, vehicles, jobs, classifieds, "
            "deals, news, and events in Syria. Prices are in SYP or USD. "
            "Supports filtering by price, location, category, and more. "
            "Returns results in English or Arabic based on Accept-Language header."
        ),
        "auth": {"type": "none"},
        "api": {
            "type": "openapi",
            "url": "https://www.barmha.com/api/schema/",   # drf-spectacular generates this
        },
        "logo_url": "https://www.barmha.com/static/logo.png",
        "contact_email": "api@barmha.com",
        "legal_info_url": "https://www.barmha.com/en/terms/",
    })

# config/urls.py
path(".well-known/ai-plugin.json", ai_plugin_manifest),
```

`drf-spectacular` already generates a valid OpenAPI 3.0 schema at `/api/schema/` — this is exactly what GPT Actions needs. No extra work required beyond the manifest.

---

### Layer 4 — RSS / Atom Feeds

AI crawlers (especially Perplexity and news aggregators) prioritize RSS feeds for fresh content. Django has a built-in syndication framework.

```python
# apps/news/feeds.py
from django.contrib.syndication.views import Feed
from django.utils.feedgenerator import Atom1Feed
from .models import NewsArticle

class LatestNewsFeed(Feed):
    title       = "barmha.com — Latest Syria News"
    link        = "/en/news/"
    description = "Latest news from Syria and the Middle East on barmha.com"
    feed_type   = Atom1Feed   # Atom preferred by AI crawlers over RSS 2.0

    def items(self):
        return NewsArticle.objects.filter(is_published=True).order_by("-published_at")[:50]

    def item_title(self, item):
        return item.safe_translation_getter("title", language_code="en", any_language=True)

    def item_description(self, item):
        summary = item.safe_translation_getter("summary", language_code="en", any_language=True)
        content = item.safe_translation_getter("content", language_code="en", any_language=True)
        return summary or (content[:300] if content else "")

    def item_pubdate(self, item):
        return item.published_at

    def item_updateddate(self, item):
        return item.updated_at


# apps/deals/feeds.py — same pattern for deals feed
class LatestDealsFeed(Feed):
    title       = "barmha.com — Latest Deals in Syria"
    link        = "/en/deals/"
    description = "Latest deals, discounts, and offers in Syria"

    def items(self):
        return Deal.objects.filter(is_active=True).order_by("-created_at")[:50]

    def item_title(self, item):
        return item.safe_translation_getter("title", language_code="en", any_language=True)

    def item_description(self, item):
        merchant_name = item.merchant.safe_translation_getter("name", any_language=True)
        return f"{item.deal_type} — {merchant_name} — {item.discount_value}% off"
```

```python
# config/urls.py
from apps.news.feeds  import LatestNewsFeed
from apps.deals.feeds import LatestDealsFeed

path("feeds/news/",  LatestNewsFeed(),  name="news-feed"),
path("feeds/deals/", LatestDealsFeed(), name="deals-feed"),
```

Register feeds in `sitemap.xml` and in the HTML `<head>` so AI crawlers auto-discover them:
```html
<!-- In Angular SSR base template -->
<link rel="alternate" type="application/atom+xml" title="barmha News" href="/feeds/news/">
<link rel="alternate" type="application/atom+xml" title="barmha Deals" href="/feeds/deals/">
```

---

### Layer 5 — AI-Friendly API Design

Small changes to the DRF API that make AI agents much more effective:

```python
# 1. Add natural-language search to all major endpoints
# GET /api/v1/properties/?search=3+bedroom+apartment+Damascus+furnished
# Already handled by DRF SearchFilter — ensure it's enabled on all ListViews

# 2. Add an 'ai_summary' field to listing serializers
# AI crawlers prefer plain-text summaries over assembling data from multiple fields

class PropertyListSerializer(serializers.ModelSerializer):
    ai_summary = serializers.SerializerMethodField()

    def get_ai_summary(self, obj):
        lang = self.context["request"].LANGUAGE_CODE or "en"
        title = getattr(obj, f"title_{lang}", obj.title_en)
        return (
            f"{title}. "
            f"{obj.property_type} {obj.purpose} in {obj.location.area}, {obj.location.city}. "
            f"Price: {obj.price} {obj.currency}/{obj.price_period}. "
            f"{obj.bedrooms} bedrooms, {obj.bathrooms} bathrooms. "
            f"{obj.area_sqm} sqm. {obj.furnishing}."
        )

# 3. Pagination headers for crawlers
# DRF PageNumberPagination already returns 'count', 'next', 'previous'
# Also add Link header (RFC 5988) for crawlers that prefer headers:

class BarmhaPagination(PageNumberPagination):
    page_size = 30

    def get_paginated_response(self, data):
        response = super().get_paginated_response(data)
        if self.get_next_link():
            response["Link"] = f'<{self.get_next_link()}>; rel="next"'
        return response
```

---

### Layer 6 — News Sitemap (Google News + AI News Crawlers)

For the `news` app, add a News Sitemap — Google News and AI news crawlers (Perplexity, Copilot) give priority indexing to articles listed here:

```python
# apps/news/sitemaps.py
from django.contrib.sitemaps import Sitemap
from .models import NewsArticle
from datetime import timedelta
from django.utils import timezone

class NewsSitemap(Sitemap):
    """Google News Sitemap — only articles from the last 2 days"""
    changefreq = "hourly"
    priority    = 1.0

    def items(self):
        cutoff = timezone.now() - timedelta(days=2)
        return NewsArticle.objects.filter(
            is_published=True,
            published_at__gte=cutoff
        ).order_by("-published_at")

    def get_urls(self, page=1, site=None, protocol=None):
        urls = super().get_urls(page, site, protocol)
        for url_info in urls:
            obj = url_info["item"]
            url_info["news"] = {
                "publication_name": "barmha.com",
                "publication_language": "en",
                "title": obj.safe_translation_getter("title", language_code="en", any_language=True),
                "publication_date": obj.published_at,
            }
        return urls

# Serve at /sitemap-news.xml (separate from main sitemap)
# config/urls.py
path("sitemap-news.xml", sitemap, {"sitemaps": {"news": NewsSitemap}}, name="sitemap-news"),
```

---

### AEO Decision Summary

| Layer | File / Endpoint | Who Owns | Purpose |
|---|---|---|---|
| Bot access rules | `/robots.txt` | Django / Nginx | Allow GPTBot, ClaudeBot, PerplexityBot by name |
| LLM site summary | `/llms.txt` | Django view | Plain-text Markdown overview for LLMs |
| GPT Actions manifest | `/.well-known/ai-plugin.json` | Django view | Lets ChatGPT call the API directly |
| OpenAPI schema | `/api/schema/` | drf-spectacular (auto) | API spec read by GPT Actions |
| Structured data | JSON-LD in `<script>` | Angular SSR | Primary signal for AI content understanding |
| News feed | `/feeds/news/` | Django Syndication | Fresh content for Perplexity, Copilot |
| Deals feed | `/feeds/deals/` | Django Syndication | Time-sensitive offers |
| News sitemap | `/sitemap-news.xml` | Django Sitemaps | Priority indexing for news articles |
| AI summary field | `ai_summary` in API | DRF serializer | Pre-assembled natural-language summary |

### Key Rules
1. **`llms.txt` + `robots.txt` bot rules are the minimum** — deploy these first, they take 30 minutes.
2. **GPT Actions requires no extra backend work** — `drf-spectacular` already generates the OpenAPI spec. Just add the manifest file.
3. **RSS/Atom feeds are the fastest win for news and deals** — AI news crawlers check these daily.
4. **JSON-LD structured data (Section 26)** is the single most important signal for AI content understanding — it's already documented.
5. **The `ai_summary` field** removes ambiguity — instead of the AI assembling context from 10 separate fields, it reads one clean sentence.

---

## 28. Social Authentication — Google, Facebook, Apple

### Stack

```
pip install django-allauth[socialaccount]  dj-rest-auth[with_jwt]
```

`django-allauth` handles the OAuth provider logic.
`dj-rest-auth` wraps it into DRF-compatible endpoints that return JWT tokens (simplejwt).
Angular's `@abacritt/angularx-social-login` handles the provider SDK on the frontend.

---

### Django: settings

```python
# config/settings/base.py

INSTALLED_APPS = [
    ...
    "django.contrib.sites",
    "allauth",
    "allauth.account",
    "allauth.socialaccount",
    "allauth.socialaccount.providers.google",
    "allauth.socialaccount.providers.facebook",
    "allauth.socialaccount.providers.apple",
    "dj_rest_auth",
    "dj_rest_auth.registration",
]

SITE_ID = 1

# allauth — headless / API mode (no HTML redirects)
HEADLESS_ONLY = True
ACCOUNT_EMAIL_REQUIRED    = True
ACCOUNT_USERNAME_REQUIRED = False
ACCOUNT_AUTHENTICATION_METHOD = "email"
ACCOUNT_EMAIL_VERIFICATION = "optional"  # or "mandatory"

# Return JWT instead of Knox/session tokens
REST_AUTH = {
    "USE_JWT": True,
    "JWT_AUTH_COOKIE":         "barmha-access",
    "JWT_AUTH_REFRESH_COOKIE": "barmha-refresh",
    "JWT_AUTH_HTTPONLY":       False,   # Angular needs to read the token
}

SOCIALACCOUNT_PROVIDERS = {
    "google": {
        "APP": {
            "client_id":     env("GOOGLE_CLIENT_ID"),
            "secret":        env("GOOGLE_CLIENT_SECRET"),
            "key":           "",
        },
        "SCOPE": ["profile", "email"],
        "AUTH_PARAMS": {"access_type": "online"},
        "FETCH_USERINFO": True,
    },
    "facebook": {
        "APP": {
            "client_id": env("FACEBOOK_APP_ID"),
            "secret":    env("FACEBOOK_APP_SECRET"),
            "key":       "",
        },
        "METHOD":           "oauth2",
        "SCOPE":            ["email", "public_profile"],
        "FIELDS":           ["id", "email", "name", "first_name", "last_name", "picture"],
        "EXCHANGE_TOKEN":   True,
        "VERIFIED_EMAIL":   False,
        "VERSION":          "v19.0",
    },
    "apple": {
        "APP": {
            "client_id": env("APPLE_CLIENT_ID"),   # your Service ID (e.g. com.barmha.web)
            "secret":    env("APPLE_PRIVATE_KEY"),  # contents of the .p8 key file
            "key":       env("APPLE_KEY_ID"),
            "settings":  {"TEAM_ID": env("APPLE_TEAM_ID")},
        },
    },
}
```

---

### Django: URLs

```python
# config/urls.py
urlpatterns = [
    ...
    path("api/v1/auth/",              include("dj_rest_auth.urls")),
    path("api/v1/auth/registration/", include("dj_rest_auth.registration.urls")),

    # Social providers — each returns a JWT pair on success
    path("api/v1/auth/social/google/",   include("allauth.socialaccount.providers.google.urls")),
    path("api/v1/auth/social/facebook/", include("allauth.socialaccount.providers.facebook.urls")),
    path("api/v1/auth/social/apple/",    include("allauth.socialaccount.providers.apple.urls")),
]
```

Or use the token-exchange endpoints directly (recommended for mobile / SPA flow):

```python
# apps/accounts/urls.py — add these three lines
from dj_rest_auth.registration.views import SocialLoginView
from allauth.socialaccount.providers.google.views   import GoogleOAuth2Adapter
from allauth.socialaccount.providers.facebook.views import FacebookOAuth2Adapter
from allauth.socialaccount.providers.apple.views    import AppleOAuth2Adapter

class GoogleLogin(SocialLoginView):
    adapter_class = GoogleOAuth2Adapter

class FacebookLogin(SocialLoginView):
    adapter_class = FacebookOAuth2Adapter

class AppleLogin(SocialLoginView):
    adapter_class = AppleOAuth2Adapter

urlpatterns += [
    path("social/google/",   GoogleLogin.as_view(),   name="social-google"),
    path("social/facebook/", FacebookLogin.as_view(), name="social-facebook"),
    path("social/apple/",    AppleLogin.as_view(),    name="social-apple"),
]
```

---

### Flow: Token Exchange (SPA / Mobile)

```
Angular                          Django                        Provider (Google/FB/Apple)
   │                               │                                    │
   │── click "Sign in with Google" ──────────────────────────────────► │
   │                               │          ◄── id_token / code ──── │
   │                               │                                    │
   │── POST /api/v1/auth/social/google/  {access_token: "..."}  ──► │
   │                               │── verify token with Google ──────►│
   │                               │◄── user info (email, name) ────── │
   │                               │── get_or_create User              │
   │                               │── issue JWT pair                  │
   │◄── {access: "jwt...", refresh: "jwt..."} ──────────────────────── │
   │── store JWT, proceed as normal│                                    │
```

---

### Provider Credentials — What to Register

#### Google
1. Go to [console.cloud.google.com](https://console.cloud.google.com) → Credentials → OAuth 2.0 Client IDs
2. Application type: **Web application**
3. Authorized origins: `https://www.barmha.com`, `http://localhost:4200`
4. Authorized redirect URIs: `https://www.barmha.com/api/v1/auth/social/google/callback/`
5. Copy `client_id` and `client_secret` → `.env`

#### Facebook
1. Go to [developers.facebook.com](https://developers.facebook.com) → Create App → Consumer
2. Add **Facebook Login** product
3. Valid OAuth Redirect URIs: `https://www.barmha.com/api/v1/auth/social/facebook/callback/`
4. Copy `App ID` and `App Secret` → `.env`
5. Required permissions: `email`, `public_profile`

#### Apple
1. Apple Developer Account → Certificates, Identifiers & Profiles
2. Create a **Services ID** (e.g. `com.barmha.web`) — this is your `client_id`
3. Enable **Sign in with Apple**, configure domain & return URL
4. Create a **Key** with Sign in with Apple capability — download the `.p8` file
5. Copy Key ID, Team ID, and `.p8` contents → `.env`

```ini
# .env
GOOGLE_CLIENT_ID=xxxx.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=GOCSPX-xxxx

FACEBOOK_APP_ID=123456789
FACEBOOK_APP_SECRET=abc123

APPLE_CLIENT_ID=com.barmha.web
APPLE_KEY_ID=XXXXXXXXXX
APPLE_TEAM_ID=XXXXXXXXXX
APPLE_PRIVATE_KEY="-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----"
```

---

### Django: Auto-populate User Fields on Social Signup

```python
# apps/accounts/adapter.py
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter

class BarmhaSocialAccountAdapter(DefaultSocialAccountAdapter):
    def populate_user(self, request, sociallogin, data):
        user = super().populate_user(request, sociallogin, data)
        # Set default user_type for social signups
        if not user.pk:
            user.user_type = "individual"
        return user

    def save_user(self, request, sociallogin, form=None):
        user = super().save_user(request, sociallogin, form)
        # Pull avatar URL from Google / Facebook profile picture
        extra = sociallogin.account.extra_data
        if not user.avatar:
            picture_url = (
                extra.get("picture")           # Google
                or extra.get("profile_picture_url")  # Facebook
            )
            if picture_url:
                user.social_avatar_url = picture_url  # store URL, not download
                user.save()
        return user
```

```python
# config/settings/base.py
SOCIALACCOUNT_ADAPTER = "apps.accounts.adapter.BarmhaSocialAccountAdapter"
```

---

### Angular: Frontend Integration

```bash
npm install @abacritt/angularx-social-login
```

```typescript
// app.config.ts
import { SocialAuthServiceConfig, GoogleLoginProvider, FacebookLoginProvider } from '@abacritt/angularx-social-login';

export const appConfig: ApplicationConfig = {
  providers: [
    ...
    {
      provide: 'SocialAuthServiceConfig',
      useValue: {
        autoLogin: false,
        providers: [
          {
            id: GoogleLoginProvider.PROVIDER_ID,
            provider: new GoogleLoginProvider('YOUR_GOOGLE_CLIENT_ID', {
              oneTapEnabled: true,   // shows the one-tap popup
            }),
          },
          {
            id: FacebookLoginProvider.PROVIDER_ID,
            provider: new FacebookLoginProvider('YOUR_FACEBOOK_APP_ID'),
          },
        ],
      } as SocialAuthServiceConfig,
    },
  ],
};
```

```typescript
// auth/social-login/social-login.component.ts
import { Component, inject } from '@angular/core';
import { SocialAuthService, GoogleLoginProvider, FacebookLoginProvider } from '@abacritt/angularx-social-login';
import { AuthService } from '../auth.service';

@Component({
  selector: 'app-social-login',
  template: `
    <button (click)="loginGoogle()">Sign in with Google</button>
    <button (click)="loginFacebook()">Sign in with Facebook</button>
    <button (click)="loginApple()">Sign in with Apple</button>
  `,
})
export class SocialLoginComponent {
  private socialAuth = inject(SocialAuthService);
  private auth       = inject(AuthService);

  loginGoogle() {
    this.socialAuth.signIn(GoogleLoginProvider.PROVIDER_ID).then(user => {
      // user.idToken is what Django needs
      this.auth.socialLogin('google', user.idToken).subscribe();
    });
  }

  loginFacebook() {
    this.socialAuth.signIn(FacebookLoginProvider.PROVIDER_ID).then(user => {
      this.auth.socialLogin('facebook', user.authToken).subscribe();
    });
  }

  loginApple() {
    // Apple uses native JS SDK — no angularx-social-login support
    // Load AppleID.auth via script tag in index.html
    (window as any).AppleID.auth.signIn().then((res: any) => {
      this.auth.socialLogin('apple', res.authorization.id_token).subscribe();
    });
  }
}
```

```typescript
// auth/auth.service.ts — add socialLogin method
socialLogin(provider: 'google' | 'facebook' | 'apple', token: string) {
  return this.http.post<{ access: string; refresh: string }>(
    `/api/v1/auth/social/${provider}/`,
    { access_token: token }   // Apple sends id_token, others send access_token
  ).pipe(
    tap(tokens => {
      localStorage.setItem('access',  tokens.access);
      localStorage.setItem('refresh', tokens.refresh);
      this.router.navigate(['/']);
    })
  );
}
```

#### Apple Sign In — `index.html` script tag
```html
<!-- Apple provides no npm package — load their SDK directly -->
<script type="text/javascript" src="https://appleid.cdn-apple.com/appleauth/static/jsapi/appleid/1/en_US/appleid.auth.js"></script>
<meta name="appleid-signin-client-id"    content="com.barmha.web">
<meta name="appleid-signin-scope"        content="name email">
<meta name="appleid-signin-redirect-uri" content="https://www.barmha.com/api/v1/auth/social/apple/callback/">
<meta name="appleid-signin-use-popup"    content="true">
```

---

### Social Auth Decision Summary

| Provider | Angular SDK | Token sent to Django | Notes |
|---|---|---|---|
| Google | `@abacritt/angularx-social-login` | `idToken` (JWT) | One-tap popup supported |
| Facebook | `@abacritt/angularx-social-login` | `authToken` (OAuth2) | Requires app review for `email` scope in production |
| Apple | Native `AppleID.auth` JS SDK | `id_token` (JWT) | No npm package; load Apple CDN script; required if publishing to App Store |

### Key Rules
1. **Apple Sign In is mandatory** if you ever publish an iOS app — Apple requires it if you offer any other social login.
2. **Never store the provider's access token** — exchange it for a Django JWT immediately and discard it.
3. **Facebook requires App Review** to get the `email` permission approved for production users outside your dev team.
4. **Google One-Tap** (`oneTapEnabled: true`) shows a non-intrusive popup and significantly increases signup conversion.
5. **`ACCOUNT_EMAIL_VERIFICATION = "optional"`** is correct for social auth — the provider has already verified the email.

---

## 29. Syria — 14 Governorates & Location Data

### Overview

Syria is divided into **14 governorates (محافظات)**. The `Location` model in the `core` app
covers all of them as the top-level `governorate` field, with `city`/`area` as sub-fields.

### Governorates Reference

| # | English Name | Arabic Name | Capital City (EN) | Capital City (AR) |
|---|---|---|---|---|
| 1 | Damascus | دمشق | Damascus | دمشق |
| 2 | Rural Damascus (Rif Dimashq) | ريف دمشق | Douma | دوما |
| 3 | Aleppo | حلب | Aleppo | حلب |
| 4 | Homs | حمص | Homs | حمص |
| 5 | Hama | حماة | Hama | حماة |
| 6 | Latakia | اللاذقية | Latakia | اللاذقية |
| 7 | Tartus | طرطوس | Tartus | طرطوس |
| 8 | Idlib | إدلب | Idlib | إدلب |
| 9 | Deir ez-Zor | دير الزور | Deir ez-Zor | دير الزور |
| 10 | Al-Hasakah | الحسكة | Al-Hasakah | الحسكة |
| 11 | Raqqa | الرقة | Raqqa | الرقة |
| 12 | Daraa | درعا | Daraa | درعا |
| 13 | As-Suwayda | السويداء | As-Suwayda | السويداء |
| 14 | Quneitra | القنيطرة | Quneitra | القنيطرة |

---

### Updated `core` Location Model

```python
# apps/core/models.py

from parler.models import TranslatableModel, TranslatedFields

class Governorate(TranslatableModel):
    """Syria's 14 governorates — top-level geographic division."""
    GOVERNORATES = [
        ("damascus",    "Damascus"),   ("rif_dimashq", "Rural Damascus"),
        ("aleppo",      "Aleppo"),     ("homs",        "Homs"),
        ("hama",        "Hama"),       ("latakia",      "Latakia"),
        ("tartus",      "Tartus"),     ("idlib",        "Idlib"),
        ("deir_ezzor",  "Deir ez-Zor"),("hasakah",     "Al-Hasakah"),
        ("raqqa",       "Raqqa"),      ("daraa",        "Daraa"),
        ("suwayda",     "As-Suwayda"),("quneitra",      "Quneitra"),
    ]
    translations = TranslatedFields(
        name = models.CharField(max_length=100),
    )
    slug      = models.CharField(max_length=20, unique=True, choices=GOVERNORATES)
    is_active = models.BooleanField(default=True)
    order     = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.safe_translation_getter("name", any_language=True) or self.slug


class Location(TranslatableModel):
    """A searchable city / district within a governorate."""
    translations = TranslatedFields(
        city = models.CharField(max_length=100),
        area = models.CharField(max_length=100, blank=True),  # district/neighbourhood
    )
    governorate = models.ForeignKey(Governorate, on_delete=models.CASCADE,
                                    related_name="locations")
    latitude    = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    longitude   = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    is_popular  = models.BooleanField(default=False)

    class Meta:
        ordering = ["governorate__order"]

    def __str__(self):
        city = self.safe_translation_getter("city", any_language=True) or ""
        return f"{city}, {self.governorate}"
```

---

### Data Fixture — All 14 Governorates

```python
# apps/core/fixtures/governorates.json
[
  {"model": "core.governorate", "pk": 1,  "fields": {"slug": "damascus",    "name_en": "Damascus",             "name_ar": "دمشق",        "order": 1,  "is_active": true}},
  {"model": "core.governorate", "pk": 2,  "fields": {"slug": "rif_dimashq", "name_en": "Rural Damascus",       "name_ar": "ريف دمشق",    "order": 2,  "is_active": true}},
  {"model": "core.governorate", "pk": 3,  "fields": {"slug": "aleppo",      "name_en": "Aleppo",               "name_ar": "حلب",         "order": 3,  "is_active": true}},
  {"model": "core.governorate", "pk": 4,  "fields": {"slug": "homs",        "name_en": "Homs",                 "name_ar": "حمص",         "order": 4,  "is_active": true}},
  {"model": "core.governorate", "pk": 5,  "fields": {"slug": "hama",        "name_en": "Hama",                 "name_ar": "حماة",        "order": 5,  "is_active": true}},
  {"model": "core.governorate", "pk": 6,  "fields": {"slug": "latakia",     "name_en": "Latakia",              "name_ar": "اللاذقية",    "order": 6,  "is_active": true}},
  {"model": "core.governorate", "pk": 7,  "fields": {"slug": "tartus",      "name_en": "Tartus",               "name_ar": "طرطوس",       "order": 7,  "is_active": true}},
  {"model": "core.governorate", "pk": 8,  "fields": {"slug": "idlib",       "name_en": "Idlib",                "name_ar": "إدلب",        "order": 8,  "is_active": true}},
  {"model": "core.governorate", "pk": 9,  "fields": {"slug": "deir_ezzor",  "name_en": "Deir ez-Zor",          "name_ar": "دير الزور",   "order": 9,  "is_active": true}},
  {"model": "core.governorate", "pk": 10, "fields": {"slug": "hasakah",     "name_en": "Al-Hasakah",           "name_ar": "الحسكة",      "order": 10, "is_active": true}},
  {"model": "core.governorate", "pk": 11, "fields": {"slug": "raqqa",       "name_en": "Raqqa",                "name_ar": "الرقة",       "order": 11, "is_active": true}},
  {"model": "core.governorate", "pk": 12, "fields": {"slug": "daraa",       "name_en": "Daraa",                "name_ar": "درعا",        "order": 12, "is_active": true}},
  {"model": "core.governorate", "pk": 13, "fields": {"slug": "suwayda",     "name_en": "As-Suwayda",           "name_ar": "السويداء",    "order": 13, "is_active": true}},
  {"model": "core.governorate", "pk": 14, "fields": {"slug": "quneitra",    "name_en": "Quneitra",             "name_ar": "القنيطرة",    "order": 14, "is_active": true}}
]
```

```bash
python manage.py loaddata governorates.json
```

---

### Choices Endpoint — Governorates

Add to `CHOICES_REGISTRY` in `apps/core/choices.py` (Section 25):

```python
"governorate": [
    {"value": "damascus",    "label_en": "Damascus",        "label_ar": "دمشق"},
    {"value": "rif_dimashq", "label_en": "Rural Damascus",  "label_ar": "ريف دمشق"},
    {"value": "aleppo",      "label_en": "Aleppo",          "label_ar": "حلب"},
    {"value": "homs",        "label_en": "Homs",            "label_ar": "حمص"},
    {"value": "hama",        "label_en": "Hama",            "label_ar": "حماة"},
    {"value": "latakia",     "label_en": "Latakia",         "label_ar": "اللاذقية"},
    {"value": "tartus",      "label_en": "Tartus",          "label_ar": "طرطوس"},
    {"value": "idlib",       "label_en": "Idlib",           "label_ar": "إدلب"},
    {"value": "deir_ezzor",  "label_en": "Deir ez-Zor",     "label_ar": "دير الزور"},
    {"value": "hasakah",     "label_en": "Al-Hasakah",      "label_ar": "الحسكة"},
    {"value": "raqqa",       "label_en": "Raqqa",           "label_ar": "الرقة"},
    {"value": "daraa",       "label_en": "Daraa",           "label_ar": "درعا"},
    {"value": "suwayda",     "label_en": "As-Suwayda",      "label_ar": "السويداء"},
    {"value": "quneitra",    "label_en": "Quneitra",        "label_ar": "القنيطرة"},
],
```

---

### Currency Note

Given Syria's economic context, the platform should support **dual currency**:

```python
CURRENCY_CHOICES = [
    ("SYP", "Syrian Pound (ل.س)"),
    ("USD", "US Dollar ($)"),
]

# On all listing models (PropertyListing, VehicleListing, etc.):
currency = models.CharField(max_length=5, choices=CURRENCY_CHOICES, default="SYP")
```

The choices endpoint exposes currencies so Angular can show the correct symbol:
```python
"currency": [
    {"value": "SYP", "label_en": "Syrian Pound", "label_ar": "ليرة سورية", "symbol": "ل.س"},
    {"value": "USD", "label_en": "US Dollar",    "label_ar": "دولار أمريكي", "symbol": "$"},
],
```

---

## 30. App: `classifieds`

### Models
```python
# apps/classifieds/models.py
from django.db import models
from apps.accounts.models import User
from apps.core.models import Location

class ClassifiedCategory(TranslatableModel):
    translations = TranslatedFields(
        name = models.CharField(max_length=100),
    )
    slug      = models.SlugField(unique=True)
    icon      = models.CharField(max_length=50, blank=True)
    parent    = models.ForeignKey("self", null=True, blank=True,
                                  on_delete=models.SET_NULL, related_name="children")
    order     = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    SLUG_CHOICES = [
        "furniture", "electronics", "fashion", "kids",
        "pets", "sports", "books", "mobiles", "others",
    ]

    class Meta:
        ordering = ["order"]


class Store(TranslatableModel):
    translations = TranslatedFields(
        name        = models.CharField(max_length=200),
        description = models.TextField(blank=True),
    )
    owner       = models.OneToOneField(User, on_delete=models.CASCADE, related_name="store")
    logo        = models.ImageField(upload_to="stores/logos/", blank=True, null=True)
    cover       = models.ImageField(upload_to="stores/covers/", blank=True, null=True)
    location    = models.ForeignKey(Location, null=True, on_delete=models.SET_NULL)
    phone       = models.CharField(max_length=20, blank=True)
    whatsapp    = models.CharField(max_length=20, blank=True)
    instagram   = models.URLField(blank=True)
    is_verified = models.BooleanField(default=False)
    is_active   = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)


class ClassifiedListing(TranslatableModel):
    LISTING_TYPE = [("sell", "For Sale"), ("buy", "Wanted to Buy")]
    CONDITION    = [("new", "New"), ("used_like_new", "Used – Like New"),
                    ("used_good", "Used – Good"), ("used_fair", "Used – Fair")]

    translations = TranslatedFields(
        title       = models.CharField(max_length=300),
        description = models.TextField(),
    )
    seller       = models.ForeignKey(User, on_delete=models.CASCADE, related_name="classifieds")
    store        = models.ForeignKey(Store, null=True, blank=True,
                                     on_delete=models.SET_NULL, related_name="listings")
    category     = models.ForeignKey(ClassifiedCategory, on_delete=models.SET_NULL, null=True)
    listing_type = models.CharField(max_length=10, choices=LISTING_TYPE, default="sell")
    price        = models.DecimalField(max_digits=12, decimal_places=2)
    currency     = models.CharField(max_length=5, default="SYP")
    negotiable   = models.BooleanField(default=True)
    condition    = models.CharField(max_length=20, choices=CONDITION, blank=True)
    location     = models.ForeignKey(Location, null=True, on_delete=models.SET_NULL)
    is_active    = models.BooleanField(default=True)
    is_featured  = models.BooleanField(default=False)
    is_promoted  = models.BooleanField(default=False)
    is_preloved  = models.BooleanField(default=False)
    views_count  = models.PositiveIntegerField(default=0)
    expires_at   = models.DateTimeField(null=True, blank=True)
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "classified_listings"
        ordering = ["-is_featured", "-is_promoted", "-created_at"]
        indexes  = [models.Index(fields=["category", "is_active", "created_at"])]


class ClassifiedImage(models.Model):
    listing    = models.ForeignKey(ClassifiedListing, on_delete=models.CASCADE, related_name="images")
    image      = models.ImageField(upload_to="classifieds/images/")
    is_primary = models.BooleanField(default=False)
    order      = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]
```

### Serializers
```python
# apps/classifieds/serializers.py
from parler_rest.serializers import TranslatableModelSerializer
from parler_rest.fields import TranslatedFieldsField
from rest_framework import serializers
from .models import ClassifiedCategory, ClassifiedListing, ClassifiedImage, Store

class ClassifiedCategorySerializer(TranslatableModelSerializer):
    translations = TranslatedFieldsField(shared_model=ClassifiedCategory)

    class Meta:
        model  = ClassifiedCategory
        fields = ["id", "translations", "slug", "icon", "parent", "children"]

class ClassifiedImageSerializer(serializers.ModelSerializer):
    class Meta:
        model  = ClassifiedImage
        fields = ["id", "image", "is_primary", "order"]

class StoreSerializer(TranslatableModelSerializer):
    translations = TranslatedFieldsField(shared_model=Store)

    class Meta:
        model  = Store
        fields = "__all__"
        read_only_fields = ["owner", "is_verified"]

class ClassifiedListSerializer(TranslatableModelSerializer):
    translations  = TranslatedFieldsField(shared_model=ClassifiedListing)
    primary_image = serializers.SerializerMethodField()
    location_name = serializers.SerializerMethodField()
    seller_name   = serializers.CharField(source="seller.get_full_name", read_only=True)

    class Meta:
        model  = ClassifiedListing
        fields = ["id", "translations", "price", "currency", "negotiable",
                  "condition", "location_name", "seller_name",
                  "is_featured", "is_promoted", "is_preloved", "primary_image",
                  "views_count", "created_at"]

    def get_primary_image(self, obj):
        img = obj.images.filter(is_primary=True).first() or obj.images.first()
        return img.image.url if img else None

    def get_location_name(self, obj):
        if not obj.location:
            return ""
        return obj.location.safe_translation_getter("city", any_language=True) or ""

class ClassifiedDetailSerializer(ClassifiedListSerializer):
    images = ClassifiedImageSerializer(many=True, read_only=True)
    store  = StoreSerializer(read_only=True)

    class Meta(ClassifiedListSerializer.Meta):
        fields = ClassifiedListSerializer.Meta.fields + [
            "listing_type", "images", "store", "expires_at"
        ]
```

### URLs
```python
# apps/classifieds/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("",                      views.ClassifiedListCreateView.as_view()),
    path("<int:pk>/",             views.ClassifiedDetailView.as_view()),
    path("<int:pk>/similar/",     views.SimilarClassifiedsView.as_view()),
    path("categories/",           views.CategoryListView.as_view()),
    path("categories/<slug>/",    views.CategoryDetailView.as_view()),
    path("stores/",               views.StoreListView.as_view()),
    path("stores/<int:pk>/",      views.StoreDetailView.as_view()),
    path("stores/<int:pk>/listings/", views.StoreListingsView.as_view()),
    path("preloved/",             views.PrelovedListView.as_view()),
    path("featured/",             views.FeaturedClassifiedsView.as_view()),
]
```

---

## 31. App: `services`

### Models
```python
# apps/services/models.py
from django.db import models
from apps.accounts.models import User
from apps.core.models import Location

class ServiceCategory(TranslatableModel):
    translations = TranslatedFields(
        name = models.CharField(max_length=100),
    )
    slug  = models.SlugField(unique=True)
    icon  = models.CharField(max_length=50, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    # 13 built-in categories:
    # cleaning, maintenance, moving, beauty, tutoring, catering,
    # photography, design, it_support, legal, medical, events_management, other

    class Meta:
        ordering = ["order"]


class ServiceProvider(TranslatableModel):
    translations = TranslatedFields(
        bio = models.TextField(blank=True),
    )
    user        = models.OneToOneField(User, on_delete=models.CASCADE, related_name="service_profile")
    categories  = models.ManyToManyField(ServiceCategory, related_name="providers")
    location    = models.ForeignKey(Location, null=True, on_delete=models.SET_NULL)
    phone       = models.CharField(max_length=20, blank=True)
    whatsapp    = models.CharField(max_length=20, blank=True)
    portfolio   = models.JSONField(default=list)     # list of image URLs
    is_verified = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    avg_rating  = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    review_count = models.PositiveIntegerField(default=0)
    created_at  = models.DateTimeField(auto_now_add=True)


class ServiceListing(TranslatableModel):
    PRICE_TYPES = [("fixed", "Fixed"), ("hourly", "Per Hour"),
                   ("daily", "Per Day"), ("negotiable", "Negotiable")]

    translations = TranslatedFields(
        title       = models.CharField(max_length=300),
        description = models.TextField(),
    )
    provider     = models.ForeignKey(ServiceProvider, on_delete=models.CASCADE, related_name="listings")
    category     = models.ForeignKey(ServiceCategory, on_delete=models.SET_NULL, null=True)
    price        = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    currency     = models.CharField(max_length=5, default="SYP")
    price_type   = models.CharField(max_length=15, choices=PRICE_TYPES, default="negotiable")
    location     = models.ForeignKey(Location, null=True, on_delete=models.SET_NULL)
    is_active    = models.BooleanField(default=True)
    is_featured  = models.BooleanField(default=False)
    is_promoted  = models.BooleanField(default=False)
    views_count  = models.PositiveIntegerField(default=0)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_featured", "-is_promoted", "-created_at"]
```

### URLs
```python
# apps/services/urls.py
urlpatterns = [
    path("",                           views.ServiceListCreateView.as_view()),
    path("<int:pk>/",                  views.ServiceDetailView.as_view()),
    path("categories/",                views.ServiceCategoryListView.as_view()),
    path("providers/",                 views.ProviderListView.as_view()),
    path("providers/<int:pk>/",        views.ProviderDetailView.as_view()),
    path("providers/<int:pk>/listings/", views.ProviderListingsView.as_view()),
    path("providers/<int:pk>/reviews/",  views.ProviderReviewsView.as_view()),
    path("featured/",                  views.FeaturedServicesView.as_view()),
]
```

---

## 32. App: `jobs`

### Models
```python
# apps/jobs/models.py
from django.db import models
from apps.accounts.models import User
from apps.core.models import Location

class JobCategory(TranslatableModel):
    translations = TranslatedFields(
        name = models.CharField(max_length=100),
    )
    slug = models.SlugField(unique=True)

class CompanyProfile(TranslatableModel):
    translations = TranslatedFields(
        name        = models.CharField(max_length=200),
        description = models.TextField(blank=True),
    )
    owner = models.OneToOneField(User, on_delete=models.CASCADE, related_name="company")
    logo  = models.ImageField(upload_to="companies/logos/", blank=True, null=True)
    industry     = models.CharField(max_length=100, blank=True)
    size         = models.CharField(max_length=20, blank=True)  # 1-10, 11-50, 51-200, 200+
    website      = models.URLField(blank=True)
    location     = models.ForeignKey(Location, null=True, on_delete=models.SET_NULL)
    is_verified  = models.BooleanField(default=False)
    created_at   = models.DateTimeField(auto_now_add=True)

class JobListing(TranslatableModel):
    JOB_TYPES     = [("full_time","Full Time"),("part_time","Part Time"),
                     ("contract","Contract"),("internship","Internship"),("freelance","Freelance")]
    SALARY_PERIOD = [("monthly","Monthly"),("yearly","Yearly"),("hourly","Hourly"),("project","Per Project")]
    GENDER        = [("any","Any"),("male","Male"),("female","Female")]
    EXPERIENCE    = [("entry","Entry Level"),("mid","Mid Level"),("senior","Senior"),("manager","Manager")]

    translations = TranslatedFields(
        title        = models.CharField(max_length=300),
        description  = models.TextField(),
        requirements = models.TextField(blank=True),
    )
    company      = models.ForeignKey(CompanyProfile, null=True, blank=True,
                                     on_delete=models.SET_NULL, related_name="jobs")
    posted_by    = models.ForeignKey(User, on_delete=models.CASCADE, related_name="job_listings")
    category     = models.ForeignKey(JobCategory, null=True, on_delete=models.SET_NULL)
    job_type     = models.CharField(max_length=15, choices=JOB_TYPES)
    experience   = models.CharField(max_length=10, choices=EXPERIENCE, blank=True)
    gender       = models.CharField(max_length=10, choices=GENDER, default="any")
    nationality  = models.CharField(max_length=100, blank=True)
    min_salary   = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    max_salary   = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    currency     = models.CharField(max_length=5, default="SYP")
    salary_period = models.CharField(max_length=10, choices=SALARY_PERIOD, default="monthly")
    hide_salary  = models.BooleanField(default=False)
    location     = models.ForeignKey(Location, null=True, on_delete=models.SET_NULL)
    is_remote    = models.BooleanField(default=False)
    is_active    = models.BooleanField(default=True)
    is_featured  = models.BooleanField(default=False)
    quick_apply  = models.BooleanField(default=True)
    views_count  = models.PositiveIntegerField(default=0)
    applications_count = models.PositiveIntegerField(default=0)
    expires_at   = models.DateTimeField(null=True, blank=True)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_featured", "-created_at"]

class JobApplication(models.Model):
    STATUS = [("pending","Pending"),("viewed","Viewed"),
              ("shortlisted","Shortlisted"),("rejected","Rejected")]
    job       = models.ForeignKey(JobListing, on_delete=models.CASCADE, related_name="applications")
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, related_name="applications")
    cover_letter = models.TextField(blank=True)
    cv        = models.FileField(upload_to="jobs/cvs/", blank=True, null=True)
    status    = models.CharField(max_length=15, choices=STATUS, default="pending")
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("job", "applicant")

class FreelancerProfile(TranslatableModel):
    translations = TranslatedFields(
        title = models.CharField(max_length=200),
        bio   = models.TextField(blank=True),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="freelancer")
    skills      = models.JSONField(default=list)
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    currency    = models.CharField(max_length=5, default="USD")
    portfolio_url = models.URLField(blank=True)
    categories  = models.ManyToManyField(JobCategory, blank=True)
    avg_rating  = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    is_available = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)

class JobseekerProfile(TranslatableModel):
    translations = TranslatedFields(
        headline = models.CharField(max_length=200, blank=True),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="jobseeker")
    cv             = models.FileField(upload_to="seekers/cvs/", blank=True, null=True)
    skills         = models.JSONField(default=list)
    experience_years = models.PositiveSmallIntegerField(default=0)
    education      = models.CharField(max_length=100, blank=True)
    desired_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    currency       = models.CharField(max_length=5, default="SYP")
    is_open        = models.BooleanField(default=True)   # open to offers
    saved_jobs     = models.ManyToManyField(JobListing, blank=True, related_name="saved_by")
```

### URLs
```python
# apps/jobs/urls.py
urlpatterns = [
    path("",                              views.JobListCreateView.as_view()),
    path("<int:pk>/",                     views.JobDetailView.as_view()),
    path("<int:pk>/apply/",               views.JobApplyView.as_view()),
    path("<int:pk>/similar/",             views.SimilarJobsView.as_view()),
    path("categories/",                   views.JobCategoryListView.as_view()),
    path("applications/",                 views.MyApplicationsView.as_view()),
    path("applications/<int:pk>/",        views.ApplicationDetailView.as_view()),
    path("companies/",                    views.CompanyListView.as_view()),
    path("companies/<int:pk>/",           views.CompanyDetailView.as_view()),
    path("companies/<int:pk>/jobs/",      views.CompanyJobsView.as_view()),
    path("freelancers/",                  views.FreelancerListView.as_view()),
    path("freelancers/<int:pk>/",         views.FreelancerDetailView.as_view()),
    path("jobseekers/",                   views.JobseekerListView.as_view()),
    path("jobseekers/<int:pk>/",          views.JobseekerDetailView.as_view()),
    path("saved/",                        views.SavedJobsView.as_view()),
    path("saved/<int:job_id>/toggle/",    views.SaveJobToggleView.as_view()),
]
```

---

## 33. App: `deals`

### Models
```python
# apps/deals/models.py
from django.db import models
from apps.accounts.models import User
from apps.core.models import Location

class DealCategory(TranslatableModel):
    translations = TranslatedFields(
        name = models.CharField(max_length=100),
    )
    slug  = models.SlugField(unique=True)
    icon  = models.CharField(max_length=50, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

class Merchant(TranslatableModel):
    translations = TranslatedFields(
        name        = models.CharField(max_length=200),
        description = models.TextField(blank=True),
    )
    owner = models.OneToOneField(User, on_delete=models.CASCADE, related_name="merchant")
    logo  = models.ImageField(upload_to="merchants/logos/", blank=True, null=True)
    category    = models.ForeignKey(DealCategory, null=True, on_delete=models.SET_NULL)
    location    = models.ForeignKey(Location, null=True, on_delete=models.SET_NULL)
    phone       = models.CharField(max_length=20, blank=True)
    whatsapp    = models.CharField(max_length=20, blank=True)
    website     = models.URLField(blank=True)
    instagram   = models.URLField(blank=True)
    is_verified = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    avg_rating  = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    created_at  = models.DateTimeField(auto_now_add=True)

class Deal(TranslatableModel):
    DEAL_TYPES = [
        ("buy1get1",  "Buy 1 Get 1"),
        ("discount",  "Flat Discount"),
        ("bundle",    "Bundle"),
        ("free_trial","Free Trial"),
        ("cashback",  "Cashback"),
    ]
    translations = TranslatedFields(
        title       = models.CharField(max_length=300),
        description = models.TextField(),
        terms       = models.TextField(blank=True),
    )
    merchant  = models.ForeignKey(Merchant, on_delete=models.CASCADE, related_name="deals")
    category  = models.ForeignKey(DealCategory, null=True, on_delete=models.SET_NULL)
    deal_type        = models.CharField(max_length=15, choices=DEAL_TYPES)
    discount_value   = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)  # % or amount
    original_price   = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    deal_price       = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    currency         = models.CharField(max_length=5, default="SYP")
    image            = models.ImageField(upload_to="deals/images/", blank=True, null=True)
    start_date       = models.DateField()
    end_date         = models.DateField()
    is_active        = models.BooleanField(default=True)
    is_deal_of_day   = models.BooleanField(default=False)
    is_featured      = models.BooleanField(default=False)
    views_count      = models.PositiveIntegerField(default=0)
    redemptions_count = models.PositiveIntegerField(default=0)
    created_at       = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_deal_of_day", "-is_featured", "-created_at"]

class DealRedemption(models.Model):
    deal       = models.ForeignKey(Deal, on_delete=models.CASCADE, related_name="redemptions")
    user       = models.ForeignKey(User, on_delete=models.CASCADE)
    redeemed_at = models.DateTimeField(auto_now_add=True)
    code       = models.CharField(max_length=20, blank=True)  # generated coupon code

    class Meta:
        unique_together = ("deal", "user")
```

### URLs
```python
# apps/deals/urls.py
urlpatterns = [
    path("",                           views.DealListView.as_view()),
    path("<int:pk>/",                  views.DealDetailView.as_view()),
    path("<int:pk>/redeem/",           views.DealRedeemView.as_view()),
    path("categories/",                views.DealCategoryListView.as_view()),
    path("deal-of-day/",               views.DealOfDayView.as_view()),
    path("nearby/",                    views.NearbyDealsView.as_view()),
    path("merchants/",                 views.MerchantListView.as_view()),
    path("merchants/<int:pk>/",        views.MerchantDetailView.as_view()),
    path("merchants/<int:pk>/deals/",  views.MerchantDealsView.as_view()),
]
```

---

## 34. App: `news`

### Models
```python
# apps/news/models.py
from django.db import models
from apps.accounts.models import User

class NewsCategory(TranslatableModel):
    translations = TranslatedFields(
        name = models.CharField(max_length=100),
    )
    slug  = models.SlugField(unique=True)
    order = models.PositiveSmallIntegerField(default=0)

    # Categories: syria, world, middle_east, health_education,
    #             law, community, sports, business, lifestyle

class NewsTag(TranslatableModel):
    translations = TranslatedFields(
        name = models.CharField(max_length=50),
    )
    slug = models.SlugField(unique=True)

class NewsArticle(TranslatableModel):
    translations = TranslatedFields(
        title            = models.CharField(max_length=400),
        slug             = models.SlugField(max_length=420, unique=True),
        summary          = models.TextField(blank=True, max_length=400),
        content          = models.TextField(),
        meta_title       = models.CharField(max_length=70, blank=True),
        meta_description = models.CharField(max_length=160, blank=True),
    )
    category      = models.ForeignKey(NewsCategory, on_delete=models.SET_NULL, null=True)
    tags          = models.ManyToManyField(NewsTag, blank=True)
    author        = models.ForeignKey(User, null=True, on_delete=models.SET_NULL, related_name="articles")
    cover_image   = models.ImageField(upload_to="news/covers/", blank=True, null=True)
    source        = models.CharField(max_length=200, blank=True)
    source_url    = models.URLField(blank=True)
    is_published  = models.BooleanField(default=False)
    is_featured   = models.BooleanField(default=False)
    is_breaking   = models.BooleanField(default=False)
    views_count   = models.PositiveIntegerField(default=0)
    published_at  = models.DateTimeField(null=True, blank=True)
    created_at    = models.DateTimeField(auto_now_add=True)
    updated_at    = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-published_at"]
        indexes  = [models.Index(fields=["category", "is_published", "published_at"])]

class NewsletterSubscriber(models.Model):
    email      = models.EmailField(unique=True)
    is_active  = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
```

### URLs
```python
# apps/news/urls.py
urlpatterns = [
    path("",                        views.ArticleListView.as_view()),
    path("<slug:slug>/",            views.ArticleDetailView.as_view()),
    path("categories/",             views.NewsCategoryListView.as_view()),
    path("categories/<slug>/",      views.NewsCategoryArticlesView.as_view()),
    path("tags/<slug>/",            views.TagArticlesView.as_view()),
    path("breaking/",               views.BreakingNewsView.as_view()),
    path("featured/",               views.FeaturedNewsView.as_view()),
    path("newsletter/subscribe/",   views.NewsletterSubscribeView.as_view()),
    path("newsletter/unsubscribe/", views.NewsletterUnsubscribeView.as_view()),
]
```

---

## 35. App: `events`

### Models
```python
# apps/events/models.py
from django.db import models
from apps.accounts.models import User
from apps.core.models import Location

class EventCategory(TranslatableModel):
    translations = TranslatedFields(
        name = models.CharField(max_length=100),
    )
    slug = models.SlugField(unique=True)

class Event(TranslatableModel):
    PRICE_TYPES = [("free","Free"),("paid","Paid"),("donation","Donation")]

    translations = TranslatedFields(
        title       = models.CharField(max_length=300),
        description = models.TextField(),
    )
    organizer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="events")
    category  = models.ForeignKey(EventCategory, null=True, on_delete=models.SET_NULL)
    cover_image   = models.ImageField(upload_to="events/covers/", blank=True, null=True)
    venue_name    = models.CharField(max_length=300, blank=True)
    location      = models.ForeignKey(Location, null=True, on_delete=models.SET_NULL)
    latitude      = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    longitude     = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    start_date    = models.DateTimeField()
    end_date      = models.DateTimeField()
    price_type    = models.CharField(max_length=10, choices=PRICE_TYPES, default="free")
    price         = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    currency      = models.CharField(max_length=5, default="SYP")
    ticket_url    = models.URLField(blank=True)
    capacity      = models.PositiveIntegerField(null=True, blank=True)
    is_online     = models.BooleanField(default=False)
    online_url    = models.URLField(blank=True)
    is_active     = models.BooleanField(default=True)
    is_featured   = models.BooleanField(default=False)
    views_count   = models.PositiveIntegerField(default=0)
    created_at    = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["start_date"]
        indexes  = [models.Index(fields=["category", "start_date", "is_active"])]

class EventImage(models.Model):
    event      = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="images")
    image      = models.ImageField(upload_to="events/images/")
    order      = models.PositiveSmallIntegerField(default=0)
```

### URLs
```python
# apps/events/urls.py
urlpatterns = [
    path("",                      views.EventListView.as_view()),
    path("<int:pk>/",             views.EventDetailView.as_view()),
    path("categories/",           views.EventCategoryListView.as_view()),
    path("categories/<slug>/",    views.EventsByCategoryView.as_view()),
    path("free/",                 views.FreeEventsView.as_view()),
    path("featured/",             views.FeaturedEventsView.as_view()),
    path("upcoming/",             views.UpcomingEventsView.as_view()),
]
```

---

## 36. App: `advertisements`

### Models
```python
# apps/advertisements/models.py
from django.db import models
from apps.accounts.models import User

class AdPlacement(models.Model):
    """Named ad slots across the site — defined once, referenced by banners."""
    SECTIONS = [
        ("home_top",          "Home — Top Banner"),
        ("home_middle",       "Home — Middle Banner"),
        ("properties_list",   "Properties — List Page"),
        ("properties_detail", "Properties — Detail Page"),
        ("vehicles_list",     "Vehicles — List Page"),
        ("vehicles_detail",   "Vehicles — Detail Page"),
        ("classifieds_list",  "Classifieds — List Page"),
        ("jobs_list",         "Jobs — List Page"),
        ("news_sidebar",      "News — Sidebar"),
        ("deals_page",        "Deals — Page"),
    ]
    key         = models.CharField(max_length=50, unique=True, choices=SECTIONS)
    description = models.CharField(max_length=200)
    width       = models.PositiveSmallIntegerField(help_text="px")
    height      = models.PositiveSmallIntegerField(help_text="px")
    max_ads     = models.PositiveSmallIntegerField(default=1)

class AdBanner(models.Model):
    STATUS = [("pending","Pending"),("active","Active"),
              ("paused","Paused"),("expired","Expired")]

    advertiser  = models.ForeignKey(User, on_delete=models.CASCADE, related_name="banners")
    placement   = models.ForeignKey(AdPlacement, on_delete=models.CASCADE, related_name="banners")
    title       = models.CharField(max_length=200)
    image       = models.ImageField(upload_to="ads/banners/")
    url         = models.URLField()
    status      = models.CharField(max_length=10, choices=STATUS, default="pending")
    start_date  = models.DateField()
    end_date    = models.DateField()
    impressions = models.PositiveIntegerField(default=0)
    clicks      = models.PositiveIntegerField(default=0)
    budget      = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    currency    = models.CharField(max_length=5, default="USD")
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

class AdImpression(models.Model):
    banner     = models.ForeignKey(AdBanner, on_delete=models.CASCADE, related_name="impression_logs")
    ip_address = models.GenericIPAddressField()
    user       = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    recorded_at = models.DateTimeField(auto_now_add=True)

class AdClick(models.Model):
    banner     = models.ForeignKey(AdBanner, on_delete=models.CASCADE, related_name="click_logs")
    ip_address = models.GenericIPAddressField()
    user       = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    clicked_at = models.DateTimeField(auto_now_add=True)
```

### URLs
```python
# apps/advertisements/urls.py
urlpatterns = [
    path("placements/",              views.PlacementListView.as_view()),
    path("placements/<key>/active/", views.ActiveBannersForPlacementView.as_view()),
    path("banners/",                 views.BannerListCreateView.as_view()),
    path("banners/<int:pk>/",        views.BannerDetailView.as_view()),
    path("banners/<int:pk>/impression/", views.RecordImpressionView.as_view()),
    path("banners/<int:pk>/click/",      views.RecordClickView.as_view()),
]
```

---

## 37. App: `core`

### Models
```python
# apps/core/models.py
from django.db import models
from apps.accounts.models import User

# Governorate and Location models are defined in Section 29.

class PrayerTime(models.Model):
    governorate = models.ForeignKey("Governorate", on_delete=models.CASCADE)
    date        = models.DateField()
    fajr        = models.TimeField()
    sunrise     = models.TimeField()
    dhuhr       = models.TimeField()
    asr         = models.TimeField()
    maghrib     = models.TimeField()
    isha        = models.TimeField()

    class Meta:
        unique_together = ("governorate", "date")

class SiteSettings(models.Model):
    key         = models.CharField(max_length=100, unique=True)
    value       = models.TextField()
    description = models.CharField(max_length=200, blank=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Site Settings"

class ContactMessage(models.Model):
    name       = models.CharField(max_length=200)
    email      = models.EmailField()
    phone      = models.CharField(max_length=20, blank=True)
    subject    = models.CharField(max_length=300)
    message    = models.TextField()
    is_read    = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
```

### URLs
```python
# apps/core/urls.py
urlpatterns = [
    path("choices/",               views.choices_view),
    path("llms.txt",               views.llms_txt),
    path("governorates/",          views.GovernorateListView.as_view()),
    path("locations/",             views.LocationListView.as_view()),
    path("prayer-times/",          views.PrayerTimeView.as_view()),
    path("contact/",               views.ContactMessageView.as_view()),
    path("health/",                views.health_check),
    path("settings/",              views.SiteSettingsView.as_view()),
]
```

---

## 38. Messaging & Chat System

### Overview
Every classifieds platform needs buyer↔seller messaging. Django Channels (WebSocket) handles real-time delivery; the DB stores all messages for history.

```
pip install channels channels-redis
```

### Models
```python
# apps/messaging/models.py
from django.db import models
from apps.accounts.models import User

class Conversation(models.Model):
    """One conversation thread between two users about a specific listing."""
    LISTING_TYPES = [
        ("property",   "Property"),
        ("vehicle",    "Vehicle"),
        ("classified", "Classified"),
        ("service",    "Service"),
        ("job",        "Job"),
        ("deal",       "Deal"),
    ]
    participants   = models.ManyToManyField(User, related_name="conversations")
    listing_type   = models.CharField(max_length=15, choices=LISTING_TYPES, blank=True)
    listing_id     = models.PositiveIntegerField(null=True, blank=True)
    last_message   = models.TextField(blank=True)
    last_message_at = models.DateTimeField(null=True, blank=True)
    created_at     = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-last_message_at"]

class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name="messages")
    sender       = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sent_messages")
    body         = models.TextField()
    image        = models.ImageField(upload_to="messages/images/", blank=True, null=True)
    is_read      = models.BooleanField(default=False)
    is_deleted_by_sender   = models.BooleanField(default=False)
    is_deleted_by_receiver = models.BooleanField(default=False)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]
```

### REST Endpoints (for history & thread list)
```python
# apps/messaging/urls.py
urlpatterns = [
    path("conversations/",                     views.ConversationListView.as_view()),
    path("conversations/start/",               views.StartConversationView.as_view()),
    path("conversations/<int:pk>/",            views.ConversationDetailView.as_view()),
    path("conversations/<int:pk>/messages/",   views.MessageListView.as_view()),
    path("conversations/<int:pk>/read/",       views.MarkReadView.as_view()),
    path("unread-count/",                      views.UnreadCountView.as_view()),
]
```

### WebSocket Consumer (real-time)
```python
# apps/messaging/consumers.py
import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import Conversation, Message

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.conversation_id = self.scope["url_route"]["kwargs"]["conversation_id"]
        self.room_group = f"chat_{self.conversation_id}"
        user = self.scope["user"]

        # Verify user is a participant
        if not await self.is_participant(user, self.conversation_id):
            await self.close()
            return

        await self.channel_layer.group_add(self.room_group, self.channel_name)
        await self.accept()

    async def disconnect(self, code):
        await self.channel_layer.group_discard(self.room_group, self.channel_name)

    async def receive(self, text_data):
        data    = json.loads(text_data)
        message = await self.save_message(data["body"])
        await self.channel_layer.group_send(self.room_group, {
            "type":       "chat_message",
            "message_id": message.id,
            "body":       message.body,
            "sender_id":  message.sender_id,
            "created_at": message.created_at.isoformat(),
        })

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event))

    @database_sync_to_async
    def is_participant(self, user, conversation_id):
        return Conversation.objects.filter(
            id=conversation_id, participants=user
        ).exists()

    @database_sync_to_async
    def save_message(self, body):
        conv = Conversation.objects.get(id=self.conversation_id)
        msg  = Message.objects.create(conversation=conv, sender=self.scope["user"], body=body)
        conv.last_message    = body
        conv.last_message_at = msg.created_at
        conv.save(update_fields=["last_message", "last_message_at"])
        return msg
```

```python
# config/routing.py
from django.urls import re_path
from apps.messaging.consumers import ChatConsumer

websocket_urlpatterns = [
    re_path(r"ws/chat/(?P<conversation_id>\d+)/$", ChatConsumer.as_asgi()),
]

# config/asgi.py
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from . import routing

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(URLRouter(routing.websocket_urlpatterns)),
})
```

---

## 39. Phone OTP Verification

### Overview
Mobile number verification before a user can post a listing. Uses Twilio (or a cheaper Syrian SMS gateway like Unifonic / Msegat).

```
pip install twilio   # or requests to any SMS gateway API
```

### Models
```python
# apps/accounts/models.py — add to existing file
import random, string
from django.utils import timezone
from datetime import timedelta

class PhoneVerification(models.Model):
    user       = models.ForeignKey(User, on_delete=models.CASCADE, related_name="otp_requests")
    phone      = models.CharField(max_length=20)
    code       = models.CharField(max_length=6)
    is_used    = models.BooleanField(default=False)
    attempts   = models.PositiveSmallIntegerField(default=0)
    expires_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    @classmethod
    def create_for_user(cls, user, phone):
        code = "".join(random.choices(string.digits, k=6))
        return cls.objects.create(
            user=user, phone=phone, code=code,
            expires_at=timezone.now() + timedelta(minutes=10)
        )

    def is_valid(self, submitted_code):
        if self.is_used:
            return False, "already_used"
        if self.attempts >= 5:
            return False, "too_many_attempts"
        if timezone.now() > self.expires_at:
            return False, "expired"
        self.attempts += 1
        self.save(update_fields=["attempts"])
        if self.code != submitted_code:
            return False, "invalid_code"
        self.is_used = True
        self.save(update_fields=["is_used"])
        return True, "ok"
```

### Views
```python
# apps/accounts/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import PhoneVerification
from .tasks import send_otp_sms   # Celery task

class RequestOTPView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        phone = request.data.get("phone")
        if not phone:
            return Response({"error": "phone_required"}, status=400)
        # Rate limit: max 3 OTP requests per phone per hour
        recent = PhoneVerification.objects.filter(
            phone=phone,
            created_at__gte=timezone.now() - timedelta(hours=1)
        ).count()
        if recent >= 3:
            return Response({"error": "rate_limited"}, status=429)
        otp = PhoneVerification.create_for_user(request.user, phone)
        send_otp_sms.delay(phone, otp.code)
        return Response({"message": "otp_sent"})

class VerifyOTPView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        phone = request.data.get("phone")
        code  = request.data.get("code")
        otp   = PhoneVerification.objects.filter(
            user=request.user, phone=phone, is_used=False
        ).order_by("-created_at").first()
        if not otp:
            return Response({"error": "no_pending_otp"}, status=400)
        valid, reason = otp.is_valid(code)
        if not valid:
            return Response({"error": reason}, status=400)
        request.user.phone      = phone
        request.user.is_verified = True
        request.user.save(update_fields=["phone", "is_verified"])
        return Response({"message": "verified"})
```

```python
# apps/accounts/urls.py
path("otp/request/", RequestOTPView.as_view()),
path("otp/verify/",  VerifyOTPView.as_view()),
```

---

## 40. Notifications — Push & In-App

### Models
```python
# apps/core/models.py — add
class Notification(TranslatableModel):
    TYPE_CHOICES = [
        ("new_message",       "New Message"),
        ("listing_approved",  "Listing Approved"),
        ("listing_expired",   "Listing Expired"),
        ("deal_nearby",       "Deal Nearby"),
        ("application_update","Application Update"),
        ("review_received",   "Review Received"),
        ("system",            "System Announcement"),
    ]
    translations = TranslatedFields(
        title = models.CharField(max_length=200),
        body  = models.TextField(),
    )
    recipient  = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notifications")
    notif_type = models.CharField(max_length=25, choices=TYPE_CHOICES)
    action_url = models.CharField(max_length=300, blank=True)  # deep link
    is_read    = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

class FCMDevice(models.Model):
    PLATFORMS = [("android","Android"),("ios","iOS"),("web","Web")]
    user      = models.ForeignKey(User, on_delete=models.CASCADE, related_name="fcm_devices")
    token     = models.TextField(unique=True)
    platform  = models.CharField(max_length=10, choices=PLATFORMS)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
```

### Push via Firebase FCM
```python
# apps/core/tasks.py
import requests
from django.conf import settings

def send_push_notification(user_id, title_en, title_ar, body_en, body_ar, action_url=""):
    from apps.core.models import FCMDevice, Notification
    from apps.accounts.models import User

    user    = User.objects.get(pk=user_id)
    devices = FCMDevice.objects.filter(user=user, is_active=True)

    # Save in-app notification with parler translations
    notif = Notification(recipient=user, notif_type="system", action_url=action_url)
    notif.set_current_language("en")
    notif.title = title_en
    notif.body  = body_en
    notif.save()
    notif.set_current_language("ar")
    notif.title = title_ar
    notif.body  = body_ar
    notif.save()

    # Send FCM push for each device
    for device in devices:
        lang = user.language   # "en" or "ar"
        payload = {
            "message": {
                "token": device.token,
                "notification": {
                    "title": title_ar if lang == "ar" else title_en,
                    "body":  body_ar  if lang == "ar" else body_en,
                },
                "data": {"action_url": action_url},
            }
        }
        requests.post(
            f"https://fcm.googleapis.com/v1/projects/{settings.FCM_PROJECT_ID}/messages:send",
            json=payload,
            headers={"Authorization": f"Bearer {settings.FCM_SERVER_KEY}"},
        )
```

### API Endpoints
```python
# apps/core/urls.py — add
path("notifications/",               views.NotificationListView.as_view()),
path("notifications/unread-count/",   views.UnreadNotifCountView.as_view()),
path("notifications/mark-all-read/",  views.MarkAllReadView.as_view()),
path("notifications/<int:pk>/read/",  views.MarkOneReadView.as_view()),
path("devices/register/",             views.RegisterFCMDeviceView.as_view()),
path("devices/unregister/",           views.UnregisterFCMDeviceView.as_view()),
```

---

## 41. Reviews & Ratings

### Models
```python
# apps/reviews/models.py
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.accounts.models import User

class Review(models.Model):
    SUBJECT_TYPES = [
        ("agent",     "Real Estate Agent"),
        ("agency",    "Real Estate Agency"),
        ("provider",  "Service Provider"),
        ("merchant",  "Merchant"),
        ("freelancer","Freelancer"),
        ("company",   "Company"),
    ]
    reviewer     = models.ForeignKey(User, on_delete=models.CASCADE, related_name="given_reviews")
    subject_type = models.CharField(max_length=15, choices=SUBJECT_TYPES)
    subject_id   = models.PositiveIntegerField()   # FK to the relevant profile
    rating       = models.PositiveSmallIntegerField(
                       validators=[MinValueValidator(1), MaxValueValidator(5)])
    title        = models.CharField(max_length=200, blank=True)
    body         = models.TextField(blank=True)
    is_verified  = models.BooleanField(default=False)  # reviewer transacted with subject
    is_approved  = models.BooleanField(default=True)   # admin moderation flag
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("reviewer", "subject_type", "subject_id")
        indexes = [models.Index(fields=["subject_type", "subject_id"])]
```

### Rating Aggregation (Celery task)
```python
# apps/reviews/tasks.py
from celery import shared_task
from django.db.models import Avg, Count

@shared_task
def update_avg_rating(subject_type, subject_id):
    """Recalculate and persist avg_rating on the target profile model."""
    from apps.reviews.models import Review
    agg = Review.objects.filter(
        subject_type=subject_type, subject_id=subject_id, is_approved=True
    ).aggregate(avg=Avg("rating"), count=Count("id"))

    model_map = {
        "agent":     ("apps.accounts", "RealEstateAgent"),
        "agency":    ("apps.accounts", "RealEstateAgency"),
        "provider":  ("apps.services", "ServiceProvider"),
        "merchant":  ("apps.deals",    "Merchant"),
        "freelancer":("apps.jobs",     "FreelancerProfile"),
        "company":   ("apps.jobs",     "CompanyProfile"),
    }
    app_label, model_name = model_map[subject_type]
    from django.apps import apps
    Model = apps.get_model(app_label, model_name)
    Model.objects.filter(pk=subject_id).update(
        avg_rating=round(agg["avg"] or 0, 2),
        review_count=agg["count"],
    )
```

### URLs
```python
# apps/reviews/urls.py
urlpatterns = [
    path("",                     views.ReviewListCreateView.as_view()),
    path("<int:pk>/",            views.ReviewDetailView.as_view()),
    path("subject/<type>/<id>/", views.SubjectReviewsView.as_view()),
]
```

---

## 42. Reports, Spam Detection & IP/User Blocking

### Models
```python
# apps/moderation/models.py
from django.db import models
from apps.accounts.models import User

# ── Reports ──────────────────────────────────────────────────────────────────

class Report(models.Model):
    REASON_CHOICES = [
        ("spam",          "Spam / Duplicate"),
        ("fake",          "Fake / Misleading"),
        ("inappropriate", "Inappropriate Content"),
        ("scam",          "Scam / Fraud"),
        ("wrong_category","Wrong Category"),
        ("other",         "Other"),
    ]
    STATUS_CHOICES = [
        ("pending",  "Pending Review"),
        ("reviewed", "Reviewed"),
        ("action_taken", "Action Taken"),
        ("dismissed","Dismissed"),
    ]
    CONTENT_TYPES = [
        ("property",   "Property"),
        ("vehicle",    "Vehicle"),
        ("classified", "Classified"),
        ("service",    "Service"),
        ("job",        "Job"),
        ("deal",       "Deal"),
        ("user",       "User"),
        ("message",    "Message"),
    ]
    reporter     = models.ForeignKey(User, null=True, on_delete=models.SET_NULL,
                                     related_name="filed_reports")
    content_type = models.CharField(max_length=15, choices=CONTENT_TYPES)
    object_id    = models.PositiveIntegerField()
    reason       = models.CharField(max_length=20, choices=REASON_CHOICES)
    description  = models.TextField(blank=True)
    status       = models.CharField(max_length=15, choices=STATUS_CHOICES, default="pending")
    reviewed_by  = models.ForeignKey(User, null=True, blank=True,
                                     on_delete=models.SET_NULL, related_name="reviewed_reports")
    reviewed_at  = models.DateTimeField(null=True, blank=True)
    ip_address   = models.GenericIPAddressField(null=True, blank=True)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes  = [models.Index(fields=["status", "content_type"])]


# ── Spam Detection ────────────────────────────────────────────────────────────

class SpamPattern(models.Model):
    """Admin-managed keyword/regex patterns to auto-flag listings."""
    PATTERN_TYPES = [("keyword","Keyword"),("regex","Regex"),("phone","Phone Number"),("url","URL")]
    pattern      = models.CharField(max_length=500)
    pattern_type = models.CharField(max_length=10, choices=PATTERN_TYPES, default="keyword")
    action       = models.CharField(max_length=10,
                       choices=[("flag","Flag for Review"),("block","Auto-Block")],
                       default="flag")
    is_active    = models.BooleanField(default=True)
    created_at   = models.DateTimeField(auto_now_add=True)

class SpamLog(models.Model):
    """Record of every spam pattern hit."""
    pattern      = models.ForeignKey(SpamPattern, on_delete=models.CASCADE)
    content_type = models.CharField(max_length=15)
    object_id    = models.PositiveIntegerField()
    matched_text = models.TextField()
    ip_address   = models.GenericIPAddressField(null=True, blank=True)
    user         = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    created_at   = models.DateTimeField(auto_now_add=True)


# ── IP & User Blocking ────────────────────────────────────────────────────────

class BlockedIP(models.Model):
    BLOCK_REASONS = [
        ("spam",         "Spam Activity"),
        ("abuse",        "Abusive Behaviour"),
        ("scraping",     "Scraping / Bot"),
        ("fraud",        "Fraud"),
        ("manual",       "Manual Admin Block"),
    ]
    ip_address  = models.GenericIPAddressField(unique=True)
    reason      = models.CharField(max_length=15, choices=BLOCK_REASONS)
    note        = models.TextField(blank=True)
    blocked_by  = models.ForeignKey(User, null=True, on_delete=models.SET_NULL,
                                    related_name="ip_blocks")
    is_permanent = models.BooleanField(default=False)
    expires_at  = models.DateTimeField(null=True, blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def is_active(self):
        from django.utils import timezone
        if self.is_permanent:
            return True
        return self.expires_at is None or self.expires_at > timezone.now()

class BlockedUser(models.Model):
    BLOCK_REASONS = [
        ("spam",      "Spam"),
        ("scam",      "Scam / Fraud"),
        ("abuse",     "Abuse / Harassment"),
        ("fake",      "Fake Account"),
        ("manual",    "Manual Admin Block"),
    ]
    user        = models.OneToOneField(User, on_delete=models.CASCADE, related_name="block_record")
    reason      = models.CharField(max_length=15, choices=BLOCK_REASONS)
    note        = models.TextField(blank=True)
    blocked_by  = models.ForeignKey(User, null=True, on_delete=models.SET_NULL,
                                    related_name="user_blocks")
    is_permanent = models.BooleanField(default=False)
    expires_at  = models.DateTimeField(null=True, blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

class UserBlock(models.Model):
    """User-to-user blocking (I block this person from messaging me)."""
    blocker   = models.ForeignKey(User, on_delete=models.CASCADE, related_name="blocking")
    blocked   = models.ForeignKey(User, on_delete=models.CASCADE, related_name="blocked_by")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("blocker", "blocked")
```

### IP Blocking Middleware
```python
# apps/moderation/middleware.py
from django.http import JsonResponse
from django.utils import timezone
from .models import BlockedIP

class IPBlockMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        ip = self.get_client_ip(request)
        if ip and self.is_blocked(ip):
            return JsonResponse(
                {"error": "access_denied", "detail": "Your IP address has been blocked."},
                status=403
            )
        return self.get_response(request)

    def get_client_ip(self, request):
        forwarded = request.META.get("HTTP_X_FORWARDED_FOR")
        if forwarded:
            return forwarded.split(",")[0].strip()
        return request.META.get("REMOTE_ADDR")

    def is_blocked(self, ip):
        block = BlockedIP.objects.filter(ip_address=ip).first()
        return block is not None and block.is_active()
```

```python
# config/settings/base.py
MIDDLEWARE = [
    "apps.moderation.middleware.IPBlockMiddleware",   # ← first in the list
    ...
]
```

### Spam Detection Service
```python
# apps/moderation/spam.py
import re
from .models import SpamPattern, SpamLog

def check_for_spam(text: str, content_type: str, object_id: int,
                   user=None, ip_address=None) -> tuple[bool, str]:
    """
    Returns (is_spam: bool, action: str).
    action is "flag" or "block".
    Call this before saving any user-generated content.
    """
    patterns = SpamPattern.objects.filter(is_active=True)
    for p in patterns:
        matched = False
        if p.pattern_type == "keyword":
            matched = p.pattern.lower() in text.lower()
        elif p.pattern_type == "regex":
            matched = bool(re.search(p.pattern, text, re.IGNORECASE))
        elif p.pattern_type == "url":
            matched = bool(re.search(r"https?://\S+", text)) and p.pattern in text
        elif p.pattern_type == "phone":
            matched = p.pattern in re.sub(r"\D", "", text)

        if matched:
            SpamLog.objects.create(
                pattern=p, content_type=content_type, object_id=object_id,
                matched_text=text[:500], ip_address=ip_address, user=user,
            )
            return True, p.action
    return False, ""


def check_listing_spam_score(listing_data: dict) -> int:
    """
    Heuristic spam score 0-100. Listings above 70 are auto-flagged.
    Signals: duplicate title, phone in title/description, too many listings today.
    """
    score = 0
    text  = f"{listing_data.get('title','')} {listing_data.get('description','')}"

    # Phone number in text (+1 per occurrence up to 30)
    phones = re.findall(r"[\+\d][\d\s\-]{7,15}\d", text)
    score += min(len(phones) * 10, 30)

    # External URL in text
    if re.search(r"https?://", text):
        score += 20

    # ALL CAPS title
    title = listing_data.get("title", "")
    if title and title == title.upper() and len(title) > 10:
        score += 15

    # Too many listings by same user today
    user_id = listing_data.get("user_id")
    if user_id:
        from django.utils import timezone
        today = timezone.now().date()
        # import dynamically to avoid circular imports
        from apps.classifieds.models import ClassifiedListing
        count = ClassifiedListing.objects.filter(
            seller_id=user_id,
            created_at__date=today,
        ).count()
        if count >= 5:
            score += 20
        if count >= 10:
            score += 30

    return min(score, 100)
```

### URLs
```python
# apps/moderation/urls.py
urlpatterns = [
    path("report/",                      views.SubmitReportView.as_view()),
    path("reports/",                     views.ReportListView.as_view()),       # admin
    path("reports/<int:pk>/",            views.ReportDetailView.as_view()),     # admin
    path("block-ip/",                    views.BlockIPView.as_view()),          # admin
    path("unblock-ip/<str:ip>/",         views.UnblockIPView.as_view()),        # admin
    path("blocked-ips/",                 views.BlockedIPListView.as_view()),    # admin
    path("block-user/<int:user_id>/",    views.BlockUserView.as_view()),        # admin
    path("user-block/toggle/",           views.UserBlockToggleView.as_view()), # user-to-user
    path("spam-patterns/",               views.SpamPatternListView.as_view()), # admin
]
```

---

## 43. Elasticsearch — Full-Text & Arabic Search

### Why not DRF SearchFilter alone?
`SearchFilter` uses SQL `LIKE` — no stemming, no Arabic morphology, no relevance ranking.
Elasticsearch with the `analysis-icu` plugin handles Arabic root analysis, diacritics, and ranked results.

```
pip install elasticsearch-dsl>=8.0
```

### Settings
```python
# config/settings/base.py
ELASTICSEARCH_DSL = {
    "default": {"hosts": env("ELASTICSEARCH_URL", default="http://localhost:9200")},
}
INSTALLED_APPS += ["django_elasticsearch_dsl"]
```

### Index Definition
```python
# apps/properties/documents.py
from django_elasticsearch_dsl import Document, fields
from django_elasticsearch_dsl.registries import registry
from .models import PropertyListing

@registry.register_document
class PropertyDocument(Document):
    title_en       = fields.TextField(analyzer="english", attr="safe_translation_getter('title', language_code='en')")
    title_ar       = fields.TextField(analyzer="arabic",  attr="safe_translation_getter('title', language_code='ar')")
    description_en = fields.TextField(analyzer="english", attr="safe_translation_getter('description', language_code='en')")
    description_ar = fields.TextField(analyzer="arabic",  attr="safe_translation_getter('description', language_code='ar')")
    purpose        = fields.KeywordField()
    category       = fields.KeywordField()
    property_type  = fields.KeywordField()
    price          = fields.FloatField()
    currency       = fields.KeywordField()
    bedrooms       = fields.KeywordField()
    bathrooms      = fields.IntegerField()
    area_sqm       = fields.FloatField()
    furnishing     = fields.KeywordField()
    governorate    = fields.KeywordField(attr="location.governorate.slug")
    city_en        = fields.KeywordField(attr="location.safe_translation_getter('city', language_code='en')")
    city_ar        = fields.KeywordField(attr="location.safe_translation_getter('city', language_code='ar')")
    is_active      = fields.BooleanField()
    is_featured    = fields.BooleanField()
    created_at     = fields.DateField()

    class Index:
        name     = "properties"
        settings = {"number_of_shards": 1, "number_of_replicas": 0}

    class Django:
        model  = PropertyListing
        fields = ["id"]

# Repeat pattern for VehicleDocument, ClassifiedDocument, JobDocument
```

### Search View
```python
# apps/properties/views.py
from elasticsearch_dsl import Q as ESQ
from .documents import PropertyDocument

class PropertySearchView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        q           = request.query_params.get("q", "")
        governorate = request.query_params.get("governorate")
        purpose     = request.query_params.get("purpose")
        min_price   = request.query_params.get("min_price")
        max_price   = request.query_params.get("max_price")
        currency    = request.query_params.get("currency", "SYP")

        search = PropertyDocument.search().filter("term", is_active=True)

        if q:
            search = search.query(
                ESQ("multi_match", query=q,
                    fields=["title_en^3", "title_ar^3",
                            "description_en", "description_ar",
                            "city_en", "city_ar"],
                    fuzziness="AUTO")
            )
        if governorate:
            search = search.filter("term", governorate=governorate)
        if purpose:
            search = search.filter("term", purpose=purpose)
        if min_price:
            search = search.filter("range", price={"gte": float(min_price)})
        if max_price:
            search = search.filter("range", price={"lte": float(max_price)})

        search = search.sort("-is_featured", "-created_at")
        response = search[0:30].execute()

        return Response({
            "count":   response.hits.total.value,
            "results": [hit.to_dict() for hit in response],
        })
```

### Commands to rebuild index
```bash
# Build all indexes
python manage.py search_index --rebuild

# Populate a single index
python manage.py search_index --populate --models properties.PropertyListing
```

---

## 44. Payment Gateway — Subscriptions & Promoted Listings

### Stack
Use **Stripe** for international cards + **PayTabs** or **Tap Payments** for MENA/Syria.

```
pip install stripe
```

### Models
```python
# apps/payments/models.py
from django.db import models
from apps.accounts.models import User

class PaymentOrder(models.Model):
    STATUS = [("pending","Pending"),("paid","Paid"),
              ("failed","Failed"),("refunded","Refunded")]
    PAYMENT_FOR = [
        ("subscription",   "Subscription Plan"),
        ("featured",       "Feature a Listing"),
        ("promoted",       "Promote a Listing"),
        ("banner_ad",      "Banner Advertisement"),
    ]
    user          = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    payment_for   = models.CharField(max_length=20, choices=PAYMENT_FOR)
    amount        = models.DecimalField(max_digits=10, decimal_places=2)
    currency      = models.CharField(max_length=5, default="USD")
    status        = models.CharField(max_length=10, choices=STATUS, default="pending")
    gateway       = models.CharField(max_length=20, default="stripe")  # stripe | paytabs | tap
    gateway_ref   = models.CharField(max_length=200, blank=True)       # provider's payment ID
    gateway_meta  = models.JSONField(default=dict)                     # full provider response
    content_type  = models.CharField(max_length=20, blank=True)       # e.g. "property"
    object_id     = models.PositiveIntegerField(null=True, blank=True)
    created_at    = models.DateTimeField(auto_now_add=True)
    paid_at       = models.DateTimeField(null=True, blank=True)
```

### Stripe Integration
```python
# apps/payments/views.py
import stripe
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import PaymentOrder

stripe.api_key = settings.STRIPE_SECRET_KEY

class CreatePaymentIntentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        amount       = int(float(request.data["amount"]) * 100)  # cents
        currency     = request.data.get("currency", "usd").lower()
        payment_for  = request.data["payment_for"]
        content_type = request.data.get("content_type", "")
        object_id    = request.data.get("object_id")

        intent = stripe.PaymentIntent.create(
            amount=amount, currency=currency,
            metadata={"user_id": request.user.id, "payment_for": payment_for},
        )
        order = PaymentOrder.objects.create(
            user=request.user, payment_for=payment_for,
            amount=request.data["amount"], currency=currency.upper(),
            gateway="stripe", gateway_ref=intent.id,
            content_type=content_type, object_id=object_id,
        )
        return Response({"client_secret": intent.client_secret, "order_id": order.id})

@method_decorator(csrf_exempt, name="dispatch")
class StripeWebhookView(APIView):
    permission_classes = []

    def post(self, request):
        sig    = request.META.get("HTTP_STRIPE_SIGNATURE")
        try:
            event = stripe.Webhook.construct_event(
                request.body, sig, settings.STRIPE_WEBHOOK_SECRET
            )
        except Exception:
            return Response(status=400)

        if event["type"] == "payment_intent.succeeded":
            intent = event["data"]["object"]
            order  = PaymentOrder.objects.filter(gateway_ref=intent["id"]).first()
            if order:
                from django.utils import timezone
                order.status  = "paid"
                order.paid_at = timezone.now()
                order.gateway_meta = intent
                order.save()
                # Activate the subscription or feature the listing
                from .tasks import activate_paid_item
                activate_paid_item.delay(order.id)

        return Response({"received": True})
```

```python
# apps/payments/urls.py
urlpatterns = [
    path("intent/",           CreatePaymentIntentView.as_view()),
    path("webhook/stripe/",   StripeWebhookView.as_view()),
    path("orders/",           views.OrderListView.as_view()),
    path("orders/<int:pk>/",  views.OrderDetailView.as_view()),
]
```

```python
# config/urls.py
path("api/v1/payments/", include("apps.payments.urls")),
```

---

## 45. Listing Expiry & Celery Scheduled Tasks

### Celery Setup
```python
# config/celery.py
import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.production")
app = Celery("barmha")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()

app.conf.beat_schedule = {
    # Run every night at 00:05
    "expire-listings-daily": {
        "task":     "apps.core.tasks.expire_old_listings",
        "schedule": crontab(hour=0, minute=5),
    },
    # Send renewal reminders 3 days before expiry
    "send-expiry-reminders": {
        "task":     "apps.core.tasks.send_expiry_reminders",
        "schedule": crontab(hour=8, minute=0),
    },
    # Reindex Elasticsearch every 6 hours
    "reindex-elasticsearch": {
        "task":     "apps.core.tasks.reindex_search",
        "schedule": crontab(minute=0, hour="*/6"),
    },
    # Clean up expired OTP records daily
    "clean-expired-otps": {
        "task":     "apps.accounts.tasks.clean_expired_otps",
        "schedule": crontab(hour=3, minute=0),
    },
    # Auto-block IPs with 50+ spam logs in 24h
    "auto-block-spam-ips": {
        "task":     "apps.moderation.tasks.auto_block_spam_ips",
        "schedule": crontab(minute=30, hour="*/1"),
    },
}
```

### Tasks
```python
# apps/core/tasks.py
from celery import shared_task
from django.utils import timezone
from datetime import timedelta

@shared_task
def expire_old_listings():
    from apps.properties.models import PropertyListing
    from apps.classifieds.models import ClassifiedListing
    from apps.vehicles.models import VehicleListing
    from apps.jobs.models import JobListing

    now = timezone.now()
    for Model in [PropertyListing, ClassifiedListing, VehicleListing, JobListing]:
        expired = Model.objects.filter(is_active=True, expires_at__lte=now)
        count   = expired.update(is_active=False)
        if count:
            # Queue notification for each owner
            for obj in Model.objects.filter(is_active=False, expires_at__date=now.date()):
                notify_listing_expired.delay(obj.posted_by_id if hasattr(obj,"posted_by_id") else obj.seller_id, obj.__class__.__name__, obj.id)


@shared_task
def notify_listing_expired(user_id, model_name, object_id):
    from apps.core.tasks import send_push_notification
    send_push_notification(
        user_id=user_id,
        title_en="Your listing has expired",
        title_ar="انتهت صلاحية إعلانك",
        body_en="Renew it now to keep it visible to buyers.",
        body_ar="جدده الآن ليبقى ظاهراً للمشترين.",
        action_url=f"/listings/{model_name.lower()}/{object_id}/renew/",
    )

@shared_task
def send_expiry_reminders():
    """Warn users 3 days before expiry."""
    from apps.properties.models import PropertyListing
    cutoff = timezone.now() + timedelta(days=3)
    listings = PropertyListing.objects.filter(
        is_active=True,
        expires_at__date=cutoff.date(),
    )
    for listing in listings:
        notify_listing_expiring_soon.delay(listing.posted_by_id, listing.id)

@shared_task
def notify_listing_expiring_soon(user_id, listing_id):
    from apps.core.tasks import send_push_notification
    send_push_notification(
        user_id=user_id,
        title_en="Your listing expires in 3 days",
        title_ar="إعلانك سينتهي خلال 3 أيام",
        body_en="Renew now to avoid losing visibility.",
        body_ar="جدده الآن لتجنب فقدان الظهور.",
        action_url=f"/listings/property/{listing_id}/renew/",
    )

# apps/moderation/tasks.py
@shared_task
def auto_block_spam_ips():
    """Auto-block any IP with 50+ spam log entries in the past 24 hours."""
    from apps.moderation.models import SpamLog, BlockedIP
    from django.db.models import Count

    cutoff    = timezone.now() - timedelta(hours=24)
    offenders = (
        SpamLog.objects
        .filter(created_at__gte=cutoff, ip_address__isnull=False)
        .values("ip_address")
        .annotate(count=Count("id"))
        .filter(count__gte=50)
    )
    for entry in offenders:
        BlockedIP.objects.get_or_create(
            ip_address=entry["ip_address"],
            defaults={
                "reason":      "spam",
                "note":        f"Auto-blocked: {entry['count']} spam events in 24h",
                "is_permanent": False,
                "expires_at":  timezone.now() + timedelta(days=30),
            }
        )

# apps/accounts/tasks.py
@shared_task
def clean_expired_otps():
    from apps.accounts.models import PhoneVerification
    PhoneVerification.objects.filter(expires_at__lt=timezone.now()).delete()

@shared_task
def send_otp_sms(phone, code):
    import requests
    from django.conf import settings
    requests.post(
        settings.SMS_GATEWAY_URL,
        json={"to": phone, "message": f"Your barmha verification code: {code}", "from": "barmha"},
        headers={"Authorization": f"Bearer {settings.SMS_GATEWAY_KEY}"},
        timeout=10,
    )
```

---

## 46. Rate Limiting & Throttling

### DRF Built-in Throttle Classes
```python
# config/settings/base.py
REST_FRAMEWORK = {
    ...
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
        "rest_framework.throttling.UserRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        "anon":               "60/minute",
        "user":               "300/minute",
        "post_listing":       "10/hour",      # custom scope
        "otp_request":        "3/hour",       # custom scope
        "send_message":       "30/minute",    # custom scope
        "login":              "10/minute",    # custom scope
        "report":             "5/minute",     # custom scope
    },
}
```

### Custom Throttle Scopes
```python
# apps/core/throttles.py
from rest_framework.throttling import ScopedRateThrottle

class PostListingThrottle(ScopedRateThrottle):
    scope = "post_listing"

class OTPRequestThrottle(ScopedRateThrottle):
    scope = "otp_request"

class SendMessageThrottle(ScopedRateThrottle):
    scope = "send_message"

class LoginThrottle(ScopedRateThrottle):
    scope = "login"

class ReportThrottle(ScopedRateThrottle):
    scope = "report"
```

```python
# Usage on individual views:
class PropertyListCreateView(generics.ListCreateAPIView):
    throttle_classes = [PostListingThrottle]

class RequestOTPView(APIView):
    throttle_classes = [OTPRequestThrottle]
```

### Nginx Rate Limiting (first line of defence)
```nginx
# nginx.conf — limit before request reaches Django
limit_req_zone $binary_remote_addr zone=api:10m rate=100r/m;

server {
    location /api/ {
        limit_req zone=api burst=20 nodelay;
        limit_req_status 429;
        proxy_pass http://django;
    }
}
```

---

## 47. Standardized Error Responses

All endpoints return a consistent JSON shape regardless of which error occurred.

```python
# apps/core/exceptions.py
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

ERROR_CODES = {
    400: "bad_request",
    401: "unauthorized",
    403: "forbidden",
    404: "not_found",
    405: "method_not_allowed",
    429: "rate_limit_exceeded",
    500: "server_error",
}

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is None:
        # Unhandled exception — 500
        return Response(
            {"error": "server_error", "detail": "An unexpected error occurred.", "fields": {}},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    status_code = response.status_code
    detail      = response.data

    # Normalize DRF's varied error shapes into one structure
    if isinstance(detail, dict):
        # Field-level validation errors: {field: [messages]}
        non_field = detail.pop("non_field_errors", [])
        message   = non_field[0] if non_field else ERROR_CODES.get(status_code, "error")
        fields    = {k: v[0] if isinstance(v, list) else v for k, v in detail.items()}
    elif isinstance(detail, list):
        message = detail[0] if detail else ERROR_CODES.get(status_code, "error")
        fields  = {}
    else:
        message = str(detail)
        fields  = {}

    response.data = {
        "error":  ERROR_CODES.get(status_code, "error"),
        "detail": message,
        "fields": fields,
    }
    return response
```

```python
# config/settings/base.py
REST_FRAMEWORK = {
    ...
    "EXCEPTION_HANDLER": "apps.core.exceptions.custom_exception_handler",
}
```

#### Example API Error Responses
```json
// 400 validation error
{"error": "bad_request", "detail": "Please correct the errors below.", "fields": {"price": "This field is required.", "translations.en.title": "Ensure this field has no more than 300 characters."}}

// 401 unauthenticated
{"error": "unauthorized", "detail": "Authentication credentials were not provided.", "fields": {}}

// 429 throttled
{"error": "rate_limit_exceeded", "detail": "Request was throttled. Expected available in 42 seconds.", "fields": {}}
```

---

## 48. Caching Strategy — Redis

### What to Cache

| Resource | TTL | Invalidation |
|---|---|---|
| Choices endpoint (`/api/v1/core/choices/`) | 24 hours | On admin save |
| Governorates list | 24 hours | On admin save |
| Popular searches | 1 hour | On schedule |
| Listing detail (public) | 5 minutes | On listing save/update |
| Featured listings | 10 minutes | On is_featured change |
| News article detail | 30 minutes | On article save |
| Prayer times | 12 hours | On date change |

```python
# config/settings/base.py
CACHES = {
    "default": {
        "BACKEND":  "django_redis.cache.RedisCache",
        "LOCATION": env("REDIS_URL", default="redis://localhost:6379/1"),
        "OPTIONS":  {"CLIENT_CLASS": "django_redis.client.DefaultClient"},
        "KEY_PREFIX": "barmha",
    }
}
SESSION_ENGINE   = "django.contrib.sessions.backends.cache"
SESSION_CACHE_ALIAS = "default"
```

```python
# apps/core/views.py — cache the choices endpoint
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator

@cache_page(60 * 60 * 24)   # 24 hours
@api_view(["GET"])
@permission_classes([AllowAny])
def choices_view(request):
    return Response(CHOICES_REGISTRY)
```

```python
# apps/properties/views.py — per-object cache with manual invalidation
from django.core.cache import cache

class PropertyDetailView(generics.RetrieveUpdateDestroyAPIView):
    def retrieve(self, request, *args, **kwargs):
        cache_key = f"property_detail_{kwargs['pk']}"
        cached    = cache.get(cache_key)
        if cached:
            return Response(cached)
        response = super().retrieve(request, *args, **kwargs)
        cache.set(cache_key, response.data, timeout=300)  # 5 min
        return response

    def perform_update(self, serializer):
        super().perform_update(serializer)
        cache.delete(f"property_detail_{self.kwargs['pk']}")

    def perform_destroy(self, instance):
        super().perform_destroy(instance)
        cache.delete(f"property_detail_{instance.pk}")
```

---

## 49. Testing Strategy

### Stack
```
pip install pytest pytest-django pytest-cov factory_boy faker
```

### Configuration
```ini
# pytest.ini
[pytest]
DJANGO_SETTINGS_MODULE = config.settings.development
python_files  = tests/test_*.py
python_classes = Test*
python_functions = test_*
addopts = --cov=apps --cov-report=html --cov-fail-under=70
```

### Factories
```python
# tests/factories.py
import factory
from factory.django import DjangoModelFactory
from apps.accounts.models import User
from apps.properties.models import PropertyListing
from apps.core.models import Governorate, Location

class UserFactory(DjangoModelFactory):
    class Meta:
        model = User
    username   = factory.Sequence(lambda n: f"user{n}")
    email      = factory.LazyAttribute(lambda o: f"{o.username}@example.com")
    password   = factory.PostGenerationMethodCall("set_password", "testpass123")
    user_type  = "individual"
    is_verified = True

class GovernorateFactory(DjangoModelFactory):
    class Meta:
        model = Governorate
    slug = factory.Sequence(lambda n: f"gov{n}")

    @factory.post_generation
    def set_translations(obj, create, extracted, **kwargs):
        obj.set_current_language("en")
        obj.name = f"Governorate {obj.slug}"
        obj.set_current_language("ar")
        obj.name = f"محافظة {obj.slug}"
        obj.save()

class LocationFactory(DjangoModelFactory):
    class Meta:
        model = Location
    governorate = factory.SubFactory(GovernorateFactory)

    @factory.post_generation
    def set_translations(obj, create, extracted, **kwargs):
        obj.set_current_language("en")
        obj.city = f"City {obj.pk}"
        obj.set_current_language("ar")
        obj.city = f"مدينة {obj.pk}"
        obj.save()

class PropertyListingFactory(DjangoModelFactory):
    class Meta:
        model = PropertyListing
    posted_by = factory.SubFactory(UserFactory)
    location  = factory.SubFactory(LocationFactory)
    purpose   = "for_rent"

    @factory.post_generation
    def set_translations(obj, create, extracted, **kwargs):
        obj.set_current_language("en")
        obj.title = f"Property {obj.pk}"
        obj.save()
    category     = "residential"
    property_type = "Apartment"
    price        = factory.Faker("pydecimal", left_digits=6, right_digits=2, positive=True)
    currency     = "SYP"
    is_active    = True
```

### Sample Tests
```python
# tests/test_properties.py
import pytest
from rest_framework.test import APIClient
from tests.factories import UserFactory, PropertyListingFactory

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def auth_client():
    user   = UserFactory()
    client = APIClient()
    client.force_authenticate(user=user)
    return client, user

@pytest.mark.django_db
class TestPropertyAPI:
    def test_list_properties_unauthenticated(self, client):
        PropertyListingFactory.create_batch(5)
        res = client.get("/api/v1/properties/")
        assert res.status_code == 200
        assert res.data["count"] == 5

    def test_create_property_requires_auth(self, client):
        res = client.post("/api/v1/properties/", {})
        assert res.status_code == 401

    def test_create_property_success(self, auth_client):
        client, user = auth_client
        payload = {
            "translations": {"en": {"title": "Test Apartment"}, "ar": {"title": "شقة تجريبية"}},
            "purpose": "for_rent", "category": "residential",
            "property_type": "Apartment", "price": "500000", "currency": "SYP",
        }
        res = client.post("/api/v1/properties/", payload, format="json")
        assert res.status_code == 201
        assert res.data["translations"]["en"]["title"] == "Test Apartment"

    def test_spam_listing_is_flagged(self, auth_client):
        """Listing with phone in title should be flagged."""
        client, user = auth_client
        payload = {
            "translations": {"en": {"title": "Call +963991234567 for deal"}, "ar": {"title": "اتصل"}},
            "purpose": "for_rent", "category": "residential",
            "property_type": "Apartment", "price": "1000", "currency": "SYP",
        }
        res = client.post("/api/v1/properties/", payload)
        # Should still create but flagged
        assert res.status_code == 201
        assert res.data.get("spam_flagged") is True

    def test_ip_blocked_user_cannot_access(self, client):
        from apps.moderation.models import BlockedIP
        BlockedIP.objects.create(ip_address="127.0.0.1", reason="spam", is_permanent=True)
        res = client.get("/api/v1/properties/")
        assert res.status_code == 403
```

---

## 50. Admin Panel Customisation

```python
# apps/properties/admin.py
from django.contrib import admin
from django.utils.html import format_html
from .models import PropertyListing, PropertyImage

class PropertyImageInline(admin.TabularInline):
    model  = PropertyImage
    extra  = 0
    fields = ["image", "is_primary", "order"]

@admin.register(PropertyListing)
class PropertyListingAdmin(admin.ModelAdmin):
    list_display  = ["id", "get_title", "purpose", "category", "price", "currency",
                     "is_active", "is_featured", "spam_score_display", "created_at"]
    list_filter   = ["purpose", "category", "is_active", "is_featured", "currency"]
    search_fields = ["translations__title", "posted_by__email"]

    def get_title(self, obj):
        return obj.safe_translation_getter("title", any_language=True)
    get_title.short_description = "Title"
    raw_id_fields = ["posted_by", "agency", "agent", "location"]
    inlines       = [PropertyImageInline]
    actions       = ["approve_listings", "deactivate_listings", "mark_featured"]

    def spam_score_display(self, obj):
        from apps.moderation.spam import check_listing_spam_score
        score = check_listing_spam_score({"title": obj.safe_translation_getter("title", any_language=True), "description": obj.safe_translation_getter("description", any_language=True), "user_id": obj.posted_by_id})
        colour = "green" if score < 40 else "orange" if score < 70 else "red"
        return format_html('<b style="color:{}">{}</b>', colour, score)
    spam_score_display.short_description = "Spam Score"

    @admin.action(description="Approve selected listings")
    def approve_listings(self, request, queryset):
        queryset.update(is_active=True)

    @admin.action(description="Deactivate selected listings")
    def deactivate_listings(self, request, queryset):
        queryset.update(is_active=False)

    @admin.action(description="Mark as featured")
    def mark_featured(self, request, queryset):
        queryset.update(is_featured=True)


# apps/moderation/admin.py
from django.contrib import admin
from .models import Report, BlockedIP, BlockedUser, SpamPattern, SpamLog

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display  = ["id", "content_type", "object_id", "reason", "status", "reporter", "created_at"]
    list_filter   = ["status", "content_type", "reason"]
    actions       = ["mark_reviewed", "take_action", "dismiss"]

    @admin.action(description="Mark as Reviewed")
    def mark_reviewed(self, request, queryset):
        queryset.update(status="reviewed", reviewed_by=request.user)

@admin.register(BlockedIP)
class BlockedIPAdmin(admin.ModelAdmin):
    list_display = ["ip_address", "reason", "is_permanent", "expires_at", "created_at"]
    search_fields = ["ip_address"]

@admin.register(SpamPattern)
class SpamPatternAdmin(admin.ModelAdmin):
    list_display  = ["pattern", "pattern_type", "action", "is_active", "created_at"]
    list_filter   = ["pattern_type", "action", "is_active"]
    list_editable = ["is_active", "action"]
```

---

## 51. Logging & Monitoring — Sentry

```
pip install sentry-sdk[django]
```

```python
# config/settings/production.py
import sentry_sdk
from sentry_sdk.integrations.django  import DjangoIntegration
from sentry_sdk.integrations.celery  import CeleryIntegration
from sentry_sdk.integrations.redis   import RedisIntegration

sentry_sdk.init(
    dsn=env("SENTRY_DSN"),
    integrations=[DjangoIntegration(), CeleryIntegration(), RedisIntegration()],
    traces_sample_rate=0.2,     # capture 20% of transactions for performance
    profiles_sample_rate=0.1,
    send_default_pii=False,     # never send user PII to Sentry
    environment=env("ENVIRONMENT", default="production"),
)

# Structured logging
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "json": {
            "()": "pythonjsonlogger.jsonlogger.JsonFormatter",
            "format": "%(asctime)s %(levelname)s %(name)s %(message)s",
        }
    },
    "handlers": {
        "console": {"class": "logging.StreamHandler", "formatter": "json"},
        "file":    {
            "class":     "logging.handlers.RotatingFileHandler",
            "filename":  "/var/log/barmha/django.log",
            "maxBytes":  10 * 1024 * 1024,  # 10 MB
            "backupCount": 5,
            "formatter": "json",
        },
    },
    "root": {"handlers": ["console", "file"], "level": "INFO"},
    "loggers": {
        "apps.moderation": {"level": "WARNING", "propagate": True},
        "apps.payments":   {"level": "INFO",    "propagate": True},
        "django.security": {"level": "ERROR",   "propagate": True},
    },
}
```

```python
# pip install python-json-logger   # for JsonFormatter
```

---

## 52. Health Check Endpoint

```python
# apps/core/views.py
from django.db import connections
from django.core.cache import cache
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
import time

@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request):
    checks = {}
    overall = "ok"

    # Database
    try:
        connections["default"].cursor().execute("SELECT 1")
        checks["database"] = "ok"
    except Exception as e:
        checks["database"] = f"error: {e}"
        overall = "degraded"

    # Redis / Cache
    try:
        ts = str(time.time())
        cache.set("health_ping", ts, timeout=5)
        assert cache.get("health_ping") == ts
        checks["cache"] = "ok"
    except Exception as e:
        checks["cache"] = f"error: {e}"
        overall = "degraded"

    # Elasticsearch
    try:
        from elasticsearch_dsl.connections import get_connection
        get_connection().ping()
        checks["elasticsearch"] = "ok"
    except Exception as e:
        checks["elasticsearch"] = f"error: {e}"
        overall = "degraded"

    status_code = 200 if overall == "ok" else 503
    return Response({"status": overall, "checks": checks}, status=status_code)
```

```
GET /api/v1/core/health/

{
  "status": "ok",
  "checks": {
    "database":      "ok",
    "cache":         "ok",
    "elasticsearch": "ok"
  }
}
```

Used by:
- Nginx `health_check` directive
- Docker `HEALTHCHECK` instruction
- Load balancer target group health checks
- Uptime monitoring (UptimeRobot, Betterstack)

---

## 53. Claude AI Skills — Listing Assistant, Search, Vision, Moderation & More

### Overview

Eight AI-powered features integrated via the **Anthropic Python SDK** (`claude-sonnet-4-6`).
All system prompts use **prompt caching** (`cache_control: ephemeral`) so the stable system text
is cached after the first request (~90% token savings on subsequent calls).

```bash
pip install anthropic
```

```python
# config/settings/base.py
ANTHROPIC_API_KEY = env("ANTHROPIC_API_KEY")
```

```python
# apps/ai/client.py  — shared singleton
import anthropic
from django.conf import settings

claude = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)
MODEL  = "claude-sonnet-4-6"
```

---

### Skill 1 — Listing Assistant (Bilingual Title + Description)

User fills in basic specs; Claude writes a polished EN + AR title and description.

#### Django View
```python
# apps/ai/views.py
import json
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .client import claude, MODEL

LISTING_SYSTEM = """You are an expert copywriter for barmha.com, Syria's leading
classifieds platform. Given listing specifications, you write compelling, accurate
titles and descriptions in both English (EN) and Arabic (AR).

Rules:
- Title EN: max 80 characters, clear and search-friendly
- Title AR: natural Syrian Arabic, same length constraint
- Description EN: 3–5 sentences, highlight key features, no filler
- Description AR: same content, proper RTL Arabic
- Never invent specs not given
- Return ONLY valid JSON, no markdown fences"""

class ListingAssistantView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        specs = request.data.get("specs", {})
        if not specs:
            return Response({"error": "specs_required"}, status=400)

        user_prompt = f"Generate listing content for these specs:\n{json.dumps(specs, ensure_ascii=False)}"

        response = claude.messages.create(
            model=MODEL,
            max_tokens=1024,
            system=[{
                "type": "text",
                "text": LISTING_SYSTEM,
                "cache_control": {"type": "ephemeral"},   # cached after first call
            }],
            output_config={"format": {
                "type": "json_schema",
                "schema": {
                    "type": "object",
                    "properties": {
                        "title_en":       {"type": "string"},
                        "title_ar":       {"type": "string"},
                        "description_en": {"type": "string"},
                        "description_ar": {"type": "string"},
                    },
                    "required": ["title_en", "title_ar", "description_en", "description_ar"],
                    "additionalProperties": False,
                },
            }},
            messages=[{"role": "user", "content": user_prompt}],
        )

        text = next(b.text for b in response.content if b.type == "text")
        return Response(json.loads(text))
```

#### URL
```python
# apps/ai/urls.py
path("listing-assistant/", ListingAssistantView.as_view()),
# config/urls.py
path("api/v1/ai/", include("apps.ai.urls")),
```

#### Example Request / Response
```json
POST /api/v1/ai/listing-assistant/
{
  "specs": {
    "type": "Apartment", "purpose": "for_rent",
    "bedrooms": 3, "bathrooms": 2, "area_sqm": 140,
    "governorate": "damascus", "price": 1200000, "currency": "SYP",
    "furnishing": "fully_furnished", "floor": 4
  }
}

{
  "title_en": "Spacious Fully Furnished 3-Bed Apartment in Damascus",
  "title_ar": "شقة مفروشة بالكامل 3 غرف في دمشق",
  "description_en": "A bright 140 m² apartment on the 4th floor offering 3 bedrooms and 2 bathrooms. Fully furnished to a high standard with modern appliances throughout. Ideal for families seeking comfort in central Damascus.",
  "description_ar": "شقة مضيئة بمساحة 140 م² في الطابق الرابع تضم 3 غرف نوم وحمامين. مفروشة بالكامل وفق أعلى المعايير مع أجهزة حديثة. مثالية للعائلات الباحثة عن الراحة في قلب دمشق."
}
```

---

### Skill 2 — Smart Search Parser (Natural Language → API Filters)

User types "3 bedroom apartment Damascus under 1M SYP furnished"; Claude returns structured filter params.

```python
# apps/ai/views.py
SEARCH_SYSTEM = """You are a search parser for barmha.com (Syria classifieds).
Convert a natural-language query into structured filter parameters for the API.

Known governorates: damascus, rif_dimashq, aleppo, homs, hama, latakia,
tartus, idlib, deir_ezzor, hasakah, raqqa, daraa, suwayda, quneitra.
Known property types: Apartment, Villa, Studio, Penthouse, Office, Warehouse.
Known purposes: for_rent, for_sale.
Known vehicle categories: car, motorbike, commercial, boat.
Known currencies: SYP, USD.
Known furnishing: fully_furnished, semi_furnished, unfurnished.

Return ONLY valid JSON with only the fields you are confident about.
Omit fields that are not clearly stated. Never guess."""

class SearchParserView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        query = request.data.get("query", "").strip()
        if not query:
            return Response({"error": "query_required"}, status=400)

        section = request.data.get("section", "properties")   # properties | vehicles | jobs

        response = claude.messages.create(
            model=MODEL,
            max_tokens=512,
            system=[{
                "type": "text",
                "text": SEARCH_SYSTEM,
                "cache_control": {"type": "ephemeral"},
            }],
            output_config={"format": {
                "type": "json_schema",
                "schema": {
                    "type": "object",
                    "properties": {
                        "purpose":       {"type": "string"},
                        "property_type": {"type": "string"},
                        "governorate":   {"type": "string"},
                        "bedrooms":      {"type": "string"},
                        "min_price":     {"type": "number"},
                        "max_price":     {"type": "number"},
                        "currency":      {"type": "string"},
                        "furnishing":    {"type": "string"},
                        "is_remote":     {"type": "boolean"},
                        "job_type":      {"type": "string"},
                        "make":          {"type": "string"},
                        "max_year":      {"type": "integer"},
                        "min_year":      {"type": "integer"},
                    },
                    "additionalProperties": False,
                },
            }},
            messages=[{"role": "user", "content": f"Section: {section}\nQuery: {query}"}],
        )

        text = next(b.text for b in response.content if b.type == "text")
        filters = json.loads(text)
        return Response({"filters": filters, "query": query})
```

#### Example
```json
POST /api/v1/ai/search-parser/
{"query": "3 bedroom furnished apartment Damascus under 1 million SYP for rent"}

{
  "filters": {
    "purpose": "for_rent",
    "property_type": "Apartment",
    "governorate": "damascus",
    "bedrooms": "3",
    "max_price": 1000000,
    "currency": "SYP",
    "furnishing": "fully_furnished"
  }
}
```

---

### Skill 3 — Auto-Categorization

Given a listing title + description, Claude returns the best category slug.

```python
# apps/ai/views.py
CATEGORY_SYSTEM = """You are a category classifier for barmha.com (Syria classifieds).
Given a listing title and description, return the single best category slug.

Available categories:
  furniture, electronics, fashion, kids, pets, sports, books, mobiles, others
  (classifieds section)

  cleaning, maintenance, moving, beauty, tutoring, catering, photography,
  design, it_support, legal, medical, events_management, other
  (services section)

Return ONLY a JSON object with one field: "category" (the slug string)."""

class AutoCategorizeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        title       = request.data.get("title", "")
        description = request.data.get("description", "")
        section     = request.data.get("section", "classifieds")

        response = claude.messages.create(
            model=MODEL,
            max_tokens=64,
            system=[{
                "type": "text",
                "text": CATEGORY_SYSTEM,
                "cache_control": {"type": "ephemeral"},
            }],
            output_config={"format": {
                "type": "json_schema",
                "schema": {
                    "type": "object",
                    "properties": {
                        "category": {"type": "string"},
                        "confidence": {"type": "number"},
                    },
                    "required": ["category"],
                    "additionalProperties": False,
                },
            }},
            messages=[{"role": "user", "content": f"Section: {section}\nTitle: {title}\nDescription: {description}"}],
        )

        text = next(b.text for b in response.content if b.type == "text")
        return Response(json.loads(text))
```

---

### Skill 4 — Vision: Image → Listing Specs

User uploads a listing photo (car, apartment, item); Claude extracts observable specs.

```python
# apps/ai/views.py
import base64

VISION_SYSTEM = """You are an expert listing analyst for barmha.com (Syria classifieds).
Analyse the provided image and extract all observable listing specifications.
Be factual — only report what is clearly visible. Do not invent details.
Return ONLY valid JSON."""

class ImageAnalysisView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        image_file = request.FILES.get("image")
        listing_type = request.data.get("listing_type", "classified")   # property|vehicle|classified

        if not image_file:
            return Response({"error": "image_required"}, status=400)

        image_b64 = base64.standard_b64encode(image_file.read()).decode()
        media_type = image_file.content_type or "image/jpeg"

        schema_by_type = {
            "vehicle": {
                "type": "object",
                "properties": {
                    "make": {"type": "string"},
                    "body_style": {"type": "string"},
                    "color_exterior": {"type": "string"},
                    "condition": {"type": "string"},
                    "visible_damage": {"type": "boolean"},
                    "estimated_year_range": {"type": "string"},
                    "notes": {"type": "string"},
                },
                "additionalProperties": False,
            },
            "property": {
                "type": "object",
                "properties": {
                    "room_type": {"type": "string"},
                    "furnishing_level": {"type": "string"},
                    "natural_light": {"type": "string"},
                    "flooring": {"type": "string"},
                    "condition": {"type": "string"},
                    "notes": {"type": "string"},
                },
                "additionalProperties": False,
            },
            "classified": {
                "type": "object",
                "properties": {
                    "item_type": {"type": "string"},
                    "condition": {"type": "string"},
                    "color": {"type": "string"},
                    "brand": {"type": "string"},
                    "notable_features": {"type": "string"},
                    "notes": {"type": "string"},
                },
                "additionalProperties": False,
            },
        }

        response = claude.messages.create(
            model=MODEL,
            max_tokens=512,
            system=[{
                "type": "text",
                "text": VISION_SYSTEM,
                "cache_control": {"type": "ephemeral"},
            }],
            output_config={"format": {
                "type": "json_schema",
                "schema": schema_by_type.get(listing_type, schema_by_type["classified"]),
            }},
            messages=[{
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {"type": "base64", "media_type": media_type, "data": image_b64},
                    },
                    {"type": "text", "text": f"Extract specs from this {listing_type} image."},
                ],
            }],
        )

        text = next(b.text for b in response.content if b.type == "text")
        return Response(json.loads(text))
```

---

### Skill 5 — AI Moderation (Spam / Scam Review)

Run as a **Celery task** after the heuristic spam checker flags a listing (score ≥ 40).
Claude gives a structured verdict so admins don't need to review every flag manually.

```python
# apps/ai/tasks.py
from celery import shared_task
from .client import claude, MODEL

MODERATION_SYSTEM = """You are a content moderation specialist for barmha.com,
Syria's leading classifieds platform. Your job is to review flagged listings for:

1. SPAM — duplicate content, keyword stuffing, irrelevant listings
2. SCAM / FRAUD — fake items, impossible prices, advance-fee patterns
3. INAPPROPRIATE — adult content, hate speech, dangerous goods
4. MISLEADING — false specs, fake images description mismatch

You are thorough but fair. Most listings are legitimate.
Return ONLY valid JSON."""

@shared_task(bind=True, max_retries=3)
def moderate_listing_with_ai(self, listing_type: str, listing_id: int):
    """
    listing_type: 'property' | 'vehicle' | 'classified' | 'service' | 'job'
    Fetches the listing, sends to Claude, saves verdict to SpamLog / Report.
    """
    from apps.moderation.models import Report
    import json

    # Dynamically load the listing model
    model_map = {
        "property":   ("apps.properties", "PropertyListing"),
        "vehicle":    ("apps.vehicles",   "VehicleListing"),
        "classified": ("apps.classifieds","ClassifiedListing"),
        "service":    ("apps.services",   "ServiceListing"),
        "job":        ("apps.jobs",       "JobListing"),
    }
    app_label, model_name = model_map[listing_type]
    from django.apps import apps as dj_apps
    Model = dj_apps.get_model(app_label, model_name)

    try:
        obj = Model.objects.get(pk=listing_id)
    except Model.DoesNotExist:
        return

    title = obj.safe_translation_getter("title", any_language=True) or ""
    desc  = obj.safe_translation_getter("description", any_language=True) or ""

    response = claude.messages.create(
        model=MODEL,
        max_tokens=512,
        system=[{
            "type": "text",
            "text": MODERATION_SYSTEM,
            "cache_control": {"type": "ephemeral"},
        }],
        output_config={"format": {
            "type": "json_schema",
            "schema": {
                "type": "object",
                "properties": {
                    "verdict": {
                        "type": "string",
                        "enum": ["clean", "spam", "scam", "inappropriate", "misleading", "review_needed"],
                    },
                    "confidence": {"type": "number"},
                    "reason":     {"type": "string"},
                    "action":     {
                        "type": "string",
                        "enum": ["approve", "flag_for_human", "auto_reject"],
                    },
                },
                "required": ["verdict", "confidence", "reason", "action"],
                "additionalProperties": False,
            },
        }},
        messages=[{"role": "user", "content": (
            f"Listing type: {listing_type}\n"
            f"Title: {title}\n"
            f"Description: {desc}"
        )}],
    )

    text    = next(b.text for b in response.content if b.type == "text")
    verdict = json.loads(text)

    # Act on the verdict
    if verdict["action"] == "auto_reject":
        obj.is_active = False
        obj.save(update_fields=["is_active"])
    elif verdict["action"] == "flag_for_human":
        Report.objects.create(
            content_type=listing_type,
            object_id=listing_id,
            reason="spam",
            description=f"[AI] {verdict['reason']} (confidence {verdict['confidence']:.0%})",
        )

    return verdict
```

#### Trigger from the heuristic check
```python
# apps/moderation/spam.py — add after check_listing_spam_score()
def maybe_trigger_ai_moderation(listing_type, listing_id, score):
    if score >= 40:
        from apps.ai.tasks import moderate_listing_with_ai
        moderate_listing_with_ai.delay(listing_type, listing_id)
```

---

### Skill 6 — CV / Resume Analyzer (Jobs)

Extracts structured data from an uploaded CV file for `JobApplication` pre-screening.

```python
# apps/ai/tasks.py
import base64

CV_SYSTEM = """You are a recruitment assistant for barmha.com (Syria).
Analyse the provided CV and extract structured candidate information.
Be accurate — only report what is explicitly stated in the CV.
Return ONLY valid JSON."""

@shared_task(bind=True, max_retries=2)
def analyse_cv(self, application_id: int):
    from apps.jobs.models import JobApplication
    import json

    try:
        app = JobApplication.objects.select_related("job").get(pk=application_id)
    except JobApplication.DoesNotExist:
        return

    if not app.cv:
        return

    with app.cv.open("rb") as fh:
        cv_b64 = base64.standard_b64encode(fh.read()).decode()

    # Determine media type from file extension
    ext = app.cv.name.split(".")[-1].lower()
    media_type = "application/pdf" if ext == "pdf" else "text/plain"

    content = [
        {
            "type": "document",
            "source": {"type": "base64", "media_type": media_type, "data": cv_b64},
        },
        {
            "type": "text",
            "text": f"Job title being applied for: {app.job.safe_translation_getter('title', any_language=True)}",
        },
    ]

    response = claude.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=[{
            "type": "text",
            "text": CV_SYSTEM,
            "cache_control": {"type": "ephemeral"},
        }],
        output_config={"format": {
            "type": "json_schema",
            "schema": {
                "type": "object",
                "properties": {
                    "full_name":           {"type": "string"},
                    "email":               {"type": "string"},
                    "phone":               {"type": "string"},
                    "years_experience":    {"type": "number"},
                    "education_level":     {"type": "string"},
                    "skills":              {"type": "array", "items": {"type": "string"}},
                    "languages":           {"type": "array", "items": {"type": "string"}},
                    "job_fit_score":       {"type": "number"},   # 0–100
                    "job_fit_summary":     {"type": "string"},
                    "red_flags":           {"type": "array", "items": {"type": "string"}},
                },
                "required": ["full_name", "years_experience", "skills", "job_fit_score", "job_fit_summary"],
                "additionalProperties": False,
            },
        }},
        messages=[{"role": "user", "content": content}],
    )

    text   = next(b.text for b in response.content if b.type == "text")
    result = json.loads(text)

    # Store on the application for recruiter dashboard
    app.ai_analysis = result
    app.save(update_fields=["ai_analysis"])
    return result
```

Add `ai_analysis = models.JSONField(null=True, blank=True)` to `JobApplication`.

---

### Skill 7 — Price Estimator

Suggests a fair market price given listing specs and current market context.

```python
# apps/ai/views.py
PRICE_SYSTEM = """You are a real-estate and classifieds pricing expert for Syria (barmha.com).
Given listing specifications, suggest a fair market price range in both SYP and USD.

Market context:
- Syrian real estate is priced in SYP or USD depending on area and property type
- International / luxury properties often priced in USD
- Cars and electronics often priced in USD due to import costs
- Local goods (furniture, clothing) almost always in SYP

Be realistic. Syria's market has unique economic conditions.
Return ONLY valid JSON."""

class PriceEstimatorView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        specs = request.data.get("specs", {})
        if not specs:
            return Response({"error": "specs_required"}, status=400)

        response = claude.messages.create(
            model=MODEL,
            max_tokens=512,
            system=[{
                "type": "text",
                "text": PRICE_SYSTEM,
                "cache_control": {"type": "ephemeral"},
            }],
            output_config={"format": {
                "type": "json_schema",
                "schema": {
                    "type": "object",
                    "properties": {
                        "min_syp":         {"type": "number"},
                        "max_syp":         {"type": "number"},
                        "min_usd":         {"type": "number"},
                        "max_usd":         {"type": "number"},
                        "recommended_syp": {"type": "number"},
                        "recommended_usd": {"type": "number"},
                        "currency_advice": {"type": "string"},
                        "rationale":       {"type": "string"},
                    },
                    "required": ["min_syp", "max_syp", "recommended_syp", "rationale"],
                    "additionalProperties": False,
                },
            }},
            messages=[{"role": "user", "content": f"Specs:\n{json.dumps(specs, ensure_ascii=False)}"}],
        )

        text = next(b.text for b in response.content if b.type == "text")
        return Response(json.loads(text))
```

---

### Skill 8 — Translation Assistant

Translates any listing field between EN ↔ AR on demand.

```python
# apps/ai/views.py
TRANSLATE_SYSTEM = """You are a professional translator specialising in Syrian Arabic
and English for classifieds listings (barmha.com). Translate naturally and fluently.
Preserve formatting. For Arabic, use Modern Standard Arabic with Syrian flavour.
Return ONLY valid JSON."""

class TranslationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        text        = request.data.get("text", "")
        source_lang = request.data.get("source", "en")   # en | ar
        target_lang = request.data.get("target", "ar")

        if not text:
            return Response({"error": "text_required"}, status=400)

        response = claude.messages.create(
            model=MODEL,
            max_tokens=2048,
            system=[{
                "type": "text",
                "text": TRANSLATE_SYSTEM,
                "cache_control": {"type": "ephemeral"},
            }],
            output_config={"format": {
                "type": "json_schema",
                "schema": {
                    "type": "object",
                    "properties": {
                        "translation": {"type": "string"},
                        "notes":       {"type": "string"},
                    },
                    "required": ["translation"],
                    "additionalProperties": False,
                },
            }},
            messages=[{"role": "user", "content": (
                f"Translate from {source_lang} to {target_lang}:\n\n{text}"
            )}],
        )

        text_out = next(b.text for b in response.content if b.type == "text")
        return Response(json.loads(text_out))
```

---

### Full URL Registration

```python
# apps/ai/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("listing-assistant/",  views.ListingAssistantView.as_view()),
    path("search-parser/",      views.SearchParserView.as_view()),
    path("auto-categorize/",    views.AutoCategorizeView.as_view()),
    path("image-analysis/",     views.ImageAnalysisView.as_view()),
    path("price-estimator/",    views.PriceEstimatorView.as_view()),
    path("translate/",          views.TranslationView.as_view()),
    # CV analysis and moderation are triggered as Celery tasks, not direct endpoints
]

# config/urls.py
path("api/v1/ai/", include("apps.ai.urls")),
```

---

### Angular Service

```typescript
// src/app/core/services/ai.service.ts
import { Injectable, inject } from '@angular/core';
import { HttpClient }         from '@angular/common/http';
import { Observable }         from 'rxjs';

export interface ListingContent {
  title_en: string; title_ar: string;
  description_en: string; description_ar: string;
}

export interface SearchFilters {
  purpose?: string; property_type?: string; governorate?: string;
  bedrooms?: string; min_price?: number; max_price?: number;
  currency?: string; furnishing?: string;
}

export interface PriceEstimate {
  min_syp: number; max_syp: number; recommended_syp: number;
  min_usd?: number; max_usd?: number; recommended_usd?: number;
  currency_advice?: string; rationale: string;
}

@Injectable({ providedIn: 'root' })
export class AiService {
  private http = inject(HttpClient);
  private base = '/api/v1/ai';

  /** Generate bilingual title + description from basic specs */
  generateListing(specs: Record<string, unknown>): Observable<ListingContent> {
    return this.http.post<ListingContent>(`${this.base}/listing-assistant/`, { specs });
  }

  /** Parse a natural-language search query into API filter params */
  parseSearch(query: string, section = 'properties'): Observable<{ filters: SearchFilters; query: string }> {
    return this.http.post<{ filters: SearchFilters; query: string }>(
      `${this.base}/search-parser/`, { query, section }
    );
  }

  /** Suggest best category for a listing */
  categorize(title: string, description: string, section = 'classifieds'): Observable<{ category: string; confidence?: number }> {
    return this.http.post<{ category: string; confidence?: number }>(
      `${this.base}/auto-categorize/`, { title, description, section }
    );
  }

  /** Analyse a listing image and return observable specs */
  analyzeImage(file: File, listingType: 'property' | 'vehicle' | 'classified'): Observable<Record<string, unknown>> {
    const form = new FormData();
    form.append('image', file);
    form.append('listing_type', listingType);
    return this.http.post<Record<string, unknown>>(`${this.base}/image-analysis/`, form);
  }

  /** Estimate market price for a listing */
  estimatePrice(specs: Record<string, unknown>): Observable<PriceEstimate> {
    return this.http.post<PriceEstimate>(`${this.base}/price-estimator/`, { specs });
  }

  /** Translate a text field between EN and AR */
  translate(text: string, source: 'en' | 'ar', target: 'en' | 'ar'): Observable<{ translation: string }> {
    return this.http.post<{ translation: string }>(`${this.base}/translate/`, { text, source, target });
  }
}
```

#### Usage example — Listing creation form
```typescript
// create-listing.component.ts
readonly ai = inject(AiService);

generateContent() {
  this.ai.generateListing(this.specsForm.value).subscribe(content => {
    this.form.patchValue({
      title_en:       content.title_en,
      title_ar:       content.title_ar,
      description_en: content.description_en,
      description_ar: content.description_ar,
    });
  });
}

onImageUpload(event: Event) {
  const file = (event.target as HTMLInputElement).files?.[0];
  if (!file) return;
  this.ai.analyzeImage(file, 'classified').subscribe(specs => {
    // pre-fill form fields from detected specs
    this.specsForm.patchValue(specs);
  });
}

suggestPrice() {
  this.ai.estimatePrice(this.specsForm.value).subscribe(est => {
    this.suggestedPrice.set(est);
  });
}
```

#### Usage example — Smart search bar
```typescript
// search-bar.component.ts
readonly ai = inject(AiService);
readonly router = inject(Router);

onNaturalSearch(query: string) {
  this.ai.parseSearch(query, this.section()).subscribe(({ filters }) => {
    this.router.navigate([`/${this.section()}`], { queryParams: filters });
  });
}
```

---

### Prompt Caching Economics

All 8 system prompts use `cache_control: {type: "ephemeral"}` (5-minute TTL).

| Skill | System prompt tokens | Cache savings after 1st call |
|---|---|---|
| Listing Assistant | ~180 | ~90% on subsequent calls |
| Search Parser | ~210 | ~90% |
| Auto-Categorize | ~150 | ~90% |
| Vision | ~80 | ~90% |
| AI Moderation | ~160 | ~90% |
| CV Analyzer | ~100 | ~90% |
| Price Estimator | ~150 | ~90% |
| Translation | ~80 | ~90% |

Verify cache hits:
```python
print(response.usage.cache_creation_input_tokens)   # first call: tokens written
print(response.usage.cache_read_input_tokens)        # subsequent: tokens from cache
```

### .env Keys
```ini
ANTHROPIC_API_KEY=sk-ant-api03-...
```