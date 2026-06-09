# Milestone 5 — Vehicles App

**Depends on:** M02, M03  
**Goal:** Full vehicle marketplace API — cars for sale/rent, commercial vehicles, motorbikes, boats, showrooms, garages, car parts, rental companies, and special plate numbers.

---

## Deliverables

### Models (`apps/vehicles/models.py`)

- [ ] `VehicleMake` — name (unique), logo, popular flag
- [ ] `VehicleModel` — FK to VehicleMake, name; unique on (make, name)
- [ ] `VehicleListing`
  - listing_type: sale / rent
  - category: car / commercial / motorbike / boat
  - FK to VehicleMake, FK to VehicleModel, trim, year, title, description
  - Price, currency (SYP/USD)
  - Specs: mileage, fuel_type, gear_type, engine_size, cylinders, wheel_drive, body_style, color_exterior, color_interior, doors, seats
  - Condition: Brand New / Used
  - Import source, insurance type
  - Features: JSONField (convenience, entertainment, exterior, safety tags)
  - under_warranty (BooleanField), computer_check (BooleanField)
  - FK to Location, FK to User (posted_by)
  - Status: is_active, is_featured, is_promoted, views_count
  - SEO mixin: meta_title, meta_description, og_image
  - DB indexes on (listing_type, category, is_active), price, year, created_at

- [ ] `VehicleImage` — FK to listing, is_primary, order
- [ ] `Showroom` — name, logo, cover, location FK, phone, WhatsApp, is_verified, is_featured, description
- [ ] `RentalCompany` — name, logo, location FK, phone, website, is_featured
- [ ] `Garage` — name, location FK, phone, specializations (JSONField), is_featured
- [ ] `CarPart` — title, description, price, currency, condition, FK to VehicleMake (compatible_make), image, posted_by

### Serializers (`apps/vehicles/serializers.py`)

- [ ] `VehicleMakeSerializer` (with nested `VehicleModel` list)
- [ ] `VehicleModelSerializer`
- [ ] `VehicleListSerializer` — lightweight (make_name, model_name, year, price, primary_image)
- [ ] `VehicleDetailSerializer` — full detail with all images, showroom, specs
- [ ] `ShowroomSerializer`
- [ ] `CarPartSerializer`

### Filters (`apps/vehicles/filters.py`)

`VehicleFilter` via `django-filter`:
- [ ] `min_price` / `max_price`
- [ ] `min_year` / `max_year`
- [ ] `min_mileage` / `max_mileage`
- [ ] Exact: `listing_type`, `category`, `make`, `model`, `fuel_type`, `gear_type`, `wheel_drive`, `body_style`, `condition`, `color_exterior`, `under_warranty`, `computer_check`, `import_source`, `is_featured`, `is_active`

### Views & URLs (`apps/vehicles/urls.py`)

- [ ] `GET|POST /api/v1/vehicles/`
- [ ] `GET|PUT|PATCH|DELETE /api/v1/vehicles/<pk>/`
- [ ] `GET /api/v1/vehicles/<pk>/similar/`
- [ ] `GET /api/v1/vehicles/<pk>/contact/`
- [ ] Sub-section filters:
  - [ ] `GET /api/v1/vehicles/cars/` (category=car)
  - [ ] `GET /api/v1/vehicles/cars-for-rent/` (listing_type=rent, category=car)
  - [ ] `GET /api/v1/vehicles/commercial/`
  - [ ] `GET /api/v1/vehicles/motorbikes/`
  - [ ] `GET /api/v1/vehicles/boats/`
- [ ] Makes & models:
  - [ ] `GET /api/v1/vehicles/makes/`
  - [ ] `GET /api/v1/vehicles/makes/<pk>/models/`
- [ ] Showrooms:
  - [ ] `GET /api/v1/vehicles/showrooms/`
  - [ ] `GET /api/v1/vehicles/showrooms/<pk>/`
  - [ ] `GET /api/v1/vehicles/showrooms/<pk>/listings/`
- [ ] `GET /api/v1/vehicles/rental-companies/`
- [ ] `GET /api/v1/vehicles/garages/`
- [ ] `GET /api/v1/vehicles/parts/`
- [ ] `GET|POST /api/v1/vehicles/parts/<pk>/`

### Sitemap

- [ ] `VehicleSitemap` — active listings, priority 0.8
- [ ] Registered in `config/urls.py`

### Admin

- [ ] `VehicleListing` with inline `VehicleImage`
- [ ] `VehicleMake` / `VehicleModel` admin with bulk import option (CSV or fixture)
- [ ] Pre-load popular makes: Toyota, Honda, Kia, Hyundai, BMW, Mercedes, Audi, Volkswagen, Nissan, Ford, Chevrolet, Mitsubishi, Land Rover, Lexus, Jeep, Peugeot, Renault, Suzuki, Mazda

---

## Vehicle Features Tags Reference

**Convenience:** Cruise Control, Parking Sensors, Rear Camera, Sunroof, Leather Seats, Heated Seats, Navigation, Keyless Entry  
**Entertainment:** Bluetooth, Apple CarPlay, Android Auto, Premium Sound System, DVD Screen  
**Exterior:** Alloy Wheels, LED Headlights, Roof Rails, Tinted Windows  
**Safety:** ABS, Airbags, Stability Control, Lane Assist, Blind Spot Monitor

---

## Acceptance Criteria

- `GET /api/v1/vehicles/?listing_type=sale&make=1&min_year=2020` returns filtered results
- `GET /api/v1/vehicles/makes/` returns all makes, popular ones flagged
- `GET /api/v1/vehicles/makes/<pk>/models/` returns models for that make
- `GET /api/v1/vehicles/cars/` returns only car-category listings
- `GET /api/v1/vehicles/<pk>/` includes full spec fields and all images
- Showroom listings endpoint returns only that showroom's active vehicles
- Only the listing owner or admin can update/delete
