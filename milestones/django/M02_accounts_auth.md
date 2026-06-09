# Milestone 2 — Accounts & Authentication

**Depends on:** M01  
**Goal:** Full user auth system — register/login with JWT, social OAuth (Google/Facebook/Apple), phone OTP verification, user profiles, subscriptions, favourites, and saved searches.

---

## Deliverables

### Models (`apps/accounts/models.py`)
- [ ] `User` — extends `AbstractUser`; fields: `user_type`, `phone`, `whatsapp`, `avatar`, `bio`, `is_verified`, `language`
- [ ] `RealEstateAgency` — logo, license, contact, social links, `verified`
- [ ] `RealEstateAgent` — OneToOne to User, FK to Agency, `languages`, `specializations`
- [ ] `Subscription` — plan, section, date range, `auto_renew`
- [ ] `SavedSearch` — JSON filters, notify flag
- [ ] `Favourite` — generic FK (content_type + object_id) with unique constraint
- [ ] `PhoneVerification` — OTP model with `create_for_user()` classmethod and `is_valid()` method

### Serializers (`apps/accounts/serializers.py`)
- [ ] `RegisterSerializer` (write-only password, `create_user`)
- [ ] `UserProfileSerializer` (read-only: id, is_verified, created_at)
- [ ] `AgencySerializer`
- [ ] `AgentSerializer` (nested user + agency)
- [ ] `SubscriptionSerializer`
- [ ] `FavouriteSerializer`

### Views & URLs (`apps/accounts/urls.py`)
- [ ] `POST /api/v1/auth/register/`
- [ ] `POST /api/v1/auth/login/`
- [ ] `POST /api/v1/auth/logout/`
- [ ] `POST /api/v1/auth/token/refresh/`
- [ ] `GET|PATCH /api/v1/auth/profile/`
- [ ] `POST /api/v1/auth/change-password/`
- [ ] `GET|POST /api/v1/auth/saved-searches/`
- [ ] `GET|PUT|DELETE /api/v1/auth/saved-searches/<pk>/`
- [ ] `GET /api/v1/auth/favourites/`
- [ ] `POST /api/v1/auth/favourites/toggle/`
- [ ] `GET /api/v1/auth/agents/`, `GET /api/v1/auth/agents/<pk>/`
- [ ] `GET /api/v1/auth/agencies/`, `GET /api/v1/auth/agencies/<pk>/`
- [ ] `GET /api/v1/auth/agencies/<pk>/listings/`
- [ ] `GET|POST /api/v1/auth/subscriptions/`
- [ ] `POST /api/v1/auth/otp/request/` (rate-limited to 3/hour/phone)
- [ ] `POST /api/v1/auth/otp/verify/`

### Social Auth (`django-allauth` + `dj-rest-auth`)
- [ ] Install: `django-allauth[socialaccount]` + `dj-rest-auth[with_jwt]`
- [ ] Settings: `HEADLESS_ONLY = True`, `USE_JWT = True`
- [ ] `SOCIALACCOUNT_PROVIDERS` for Google, Facebook, Apple in `.env`
- [ ] `POST /api/v1/auth/social/google/`
- [ ] `POST /api/v1/auth/social/facebook/`
- [ ] `POST /api/v1/auth/social/apple/`
- [ ] `BarmhaSocialAccountAdapter` — sets `user_type = "individual"`, pulls avatar URL from provider

### Celery Task
- [ ] `apps/accounts/tasks.py` → `send_otp_sms(phone, code)` via Twilio / SMS gateway

---

## User Types

| Value | Description |
|---|---|
| `individual` | Default / personal user |
| `agent` | Real estate agent (has AgentProfile) |
| `agency` | Real estate agency (has AgencyProfile) |
| `company` | Employer / company (has CompanyProfile) |
| `freelancer` | Freelancer (has FreelancerProfile) |
| `merchant` | Merchant / business owner |

---

## Acceptance Criteria

- `POST /register/` creates a user and returns JWT tokens
- `POST /login/` with wrong password returns 401
- `POST /otp/request/` sends (or logs) a 6-digit code; 4th request within an hour returns 429
- `POST /otp/verify/` with correct code sets `user.is_verified = True` and `user.phone`
- `POST /social/google/` with a valid Google `id_token` returns JWT pair
- `GET /favourites/` returns only the authenticated user's favourites
- Subscription plan and section are stored and retrievable
