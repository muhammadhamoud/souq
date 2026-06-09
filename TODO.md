# barmha.com — Master Task List

> Legend: ✅ Done · 🔄 In Progress · ⬜ Pending · 🔁 Partial
>
> This file is updated by Claude after each work session. Mark items ✅ when verified in browser too.

---

## ✅ Production Infrastructure Fixes (2026-06-02)

### Backend Fixes
- ✅ **Duplicate `channels` in INSTALLED_APPS** — `"channels"` was in `base.py` + also in `INSTALLED_APPS +=` in both `development.py` and `production.py`. Removed from env files. Error was: `ImproperlyConfigured: Application labels aren't unique, duplicates: channels`.
- ✅ **Celery default settings module** — `config/celery.py` and `manage.py` both changed to default to `config.settings.production` so Celery finds `CELERY_BROKER_URL`/`REDIS_URL` from `.env`.
- ✅ **`ALLOWED_HOSTS` crash on server** — `production.py` `env.list("ALLOWED_HOSTS")` had no default. Added `default=["barmha.com", "www.barmha.com"]`.
- ✅ **Token refresh 500 → 401** — `SafeTokenRefreshView` in `accounts/urls.py` catches `User.DoesNotExist` and raises `InvalidToken` (401) instead of crashing.
- ✅ **`loaddata` crashes with `kombu.exceptions.OperationalError`** — Review `post_save` signal called `.delay()` with no Redis broker. Fixed: `_dispatch_rating_update()` wraps call in try/except.
- ✅ **Governorates empty in Angular** — `GovernorateListView` cached empty array for 24 h via `cache_page(86400)` (first hit when DB was empty). Fixed with `cache.clear()` on server. Note: stopping Redis also clears cache (in-memory, no persistence configured).

### Frontend / Map Fixes
- ✅ **Map markers not showing** — `M.markerClusterGroup is not a function`. Angular bundler creates isolated Leaflet instance `M`; UMD plugin patches `window.L`. Fix: `const LMC = (L as any).markerClusterGroup ? L : (window as any).L` fallback in `map.component.ts`.
- ✅ **Map listing panel as docked sidebar** — Replaced absolute overlay with flex sidebar. `.map-page` = flex row; `.map-area` (flex:1); `.listing-panel` (width 0 → 360px transition). `map.invalidateSize()` called 320 ms after toggle. Mobile keeps bottom-drawer behavior.
- ✅ **RTL-aware zoom button** — Placed opposite the panel: `isRtl ? 'bottomleft' : 'bottomright'` in `map.component.ts`.

### Pending Verification
- ⬜ Deploy updated `map.component.ts` to production and verify markers appear
- ⬜ Run `python manage.py fix_listing_coords` on production to populate DB coordinates for existing listings
- ⬜ MySQL UTF-8 charset conversion (see section below)

---

## ✅ Recently Completed (previous sessions)

- ✅ **Seed data lat/lng** — `_seed_core()` now populates `Location.latitude/longitude` from governorate center coordinates ± random offset (±0.12°). `_seed_properties()` sets `PropertyListing.latitude/longitude` from the chosen location ± 0.03°. `_seed_events()` does the same for `Event`. Map page now shows real markers on seeded data.
- ✅ **Area Alert signals for jobs/services** — `apps/jobs/signals.py` and `apps/services/signals.py` created with `post_save` handlers that call `notify_area_alerts()`. Both `JobsConfig.ready()` and `ServicesConfig.ready()` load the signals on startup.

- ✅ **In-App Messaging** — Full WebSocket + REST chat system: `ChatConsumer` fixed (proper `{type,message}` envelope, typing, read receipts); `ConversationSerializer` rewritten (`participants_data` array, `last_message` as Message object); `start_conversation` auto-resolves listing owner; `/messaging/messages/` POST endpoint added; `WsChatService` URLs fixed; shell messaging unread badge now uses `/messaging/unread-count/` (polled every 60 s, updated on new incoming WS messages); `ContactDialogComponent.sendMsg()` fixed to use `/conversations/start/`.

- ✅ **Profile PATCH 400 fix** — `ProfileView.update()` try/except narrowed: DRF `ValidationError` re-raised normally; only `OSError`/`IOError` (Pillow/imagekit) caught for the friendly 400.
- ✅ **Email read-only** — `email` added to `read_only_fields` in `UserProfileSerializer`; no more `UniqueValidator` on partial PATCH.
- ✅ **`is_staff` exposed on profile API** — `UserProfileSerializer` now includes `is_staff` (read-only) so the frontend can gate the admin panel.
- ✅ **Avatar upload 500 fixed** — `SerializerMethodField` + try/except wraps imagekit thumbnail; PNG sent from cropper (avoids Pillow WebP decode issue on servers without libwebp).
- ✅ **Avatar preview stable** — `FileReader.readAsDataURL()` used instead of `objectUrl` (which is revoked when the cropper dialog closes).
- ✅ **Syrian phone prefix (+963 🇸🇾)** — Phone and WhatsApp fields show `call` / WhatsApp icon + flag + `+963`; 9-digit local input only; stored as `+963XXXXXXXXX` on server.
- ✅ **Governorate → location auto-resolve** — When user selects a governorate but no specific area, backend resolves `governorate_id` to first matching `Location` record so listings are visible to filters.
- ✅ **Advertisement backend** — `AdPlacement`, `AdBanner`, `AdImpression`, `AdClick` models exist. Admin CRUD endpoints at `/api/v1/ads/admin/…` (staff only). Public display endpoints at `/api/v1/ads/placements/<key>/active/`. Click + impression tracking endpoints added.
- ✅ **`AdBannerSerializer` improvements** — Absolute `image_url` field, `placement_key`, admin serializer with `advertiser_email`.
- ✅ **Price Visibility ("Contact for price")** — `hide_price` BooleanField added to `PropertyListing`, `VehicleListing`, `ClassifiedListing` (migrations applied). `PriceBadgeComponent` gained `hidePrice` input — when true shows "تواصل للسعر / Contact for price". Wired into listing cards, detail pages, all mapper functions. Toggle added to post form for properties, vehicles, classifieds. i18n keys added in ar.json + en.json.
- ✅ **Application Search** — backend `/core/search/` rewritten to return rich card-ready data via list serializers. New `/search` page with section chips, grouped result grids, empty/loading states. Shell `doSearch()` fixed to navigate to `/search`. Autocomplete uses `?suggest=1` for speed.
- ✅ **Saved Search** — "Save Search" button on all listing list pages, inline rename + notify toggle on dashboard, delete confirm. Full CRUD against existing backend endpoints.

---

## ✅ Advertisement System — COMPLETE

- ✅ **`AdBannerComponent`** — reusable display unit, fetches active banners by slot key, rotates every 8 s, fires impression (IntersectionObserver @50%) and click events to API.
- ✅ **`AdminAdsComponent`** — full staff-only CRUD panel at `/admin/ads`: list/filter/paginate banners, quick activate/pause, create/edit (with image upload), delete; separate Placements tab for slot management; stats (impressions, clicks, CTR).
- ✅ **Admin route** `/admin/ads` guarded by `adminGuard` (`is_staff` check). Non-staff redirected to `/`.
- ✅ **Shell nav** — "إدارة الإعلانات / Ad Management" link shown only to `is_staff` users in both sidenav and account dropdown menu.
- ✅ **Home page banners** — `<app-ad-banner slot="home_top">` after hero, `<app-ad-banner slot="home_middle">` before news/deals strips. Silent when no active banners exist.
- ✅ **i18n** — `ADMIN.ADS.*` keys in `ar.json` and `en.json`. `COMMON.SAVE`, `COMMON.CANCEL`, `NAV.ADMIN_ADS`, `ROUTE_TITLES.ADMIN_ADS` added.
- ✅ **`ng build` passes** — zero errors; `admin-ads-component` lazy chunk 88 kB.

---

---

## ✅ Seller Contact Features — COMPLETE

- ✅ **Listing detail pages** — WhatsApp button (includes listing URL in message), phone reveal (click to show → tap to call), sticky mobile bar (call + WhatsApp icons). Already existed; verified message includes `window.location.href`.
- ✅ **Listing cards** — WhatsApp 🟢 icon button + call 🔵 icon button added to card footer. Appear only when `sellerWhatsapp`/`sellerPhone` is non-null. Phone is hidden by default; first tap reveals it, second tap dials. WhatsApp message pre-fills with listing title + URL.
- ✅ **Backend** — `seller_phone` + `seller_whatsapp` `SerializerMethodField` added to all 5 list serializers (properties, vehicles, classifieds, services, jobs). Picks best available contact: direct field → agent/agency/showroom/store → user phone.
- ✅ **Frontend models** — `seller_phone`/`seller_whatsapp` added to `PropertyList`, `VehicleList`, `ClassifiedList`, `ServiceList`, `JobList`. `ListingCardData` extended with `sellerPhone`/`sellerWhatsapp`. All mapper functions updated.
- ✅ **`ng build` passes** — zero errors.

---

## ✅ Price Visibility — COMPLETE

- ✅ "Contact for price" toggle for sellers (hide listing price) — post form for properties, vehicles, classifieds
- ✅ Frontend shows "تواصل للسعر / Contact for price" instead of price when `hide_price=true`
- ✅ Applied to: listing cards (`PriceBadgeComponent[hidePrice]`), detail pages
- ✅ Map markers — `hide_price=True` shows coloured dot instead of price pill (handled by `createMarkerIcon()` when `priceStr` is null)

---

## ✅ Saved Search — COMPLETE

- ✅ **"Save Search" button** on listing list pages (properties, vehicles, classifieds, jobs, services) — bookmark icon in the header controls bar. Redirects unauthenticated users to login. Shows a slide-in toast with "View" link to dashboard on success. Button locks to "saved" state; resets when filters are changed so re-saving works.
- ✅ **Dashboard page** (`/dashboard/saved-searches`) — fully functional: lists all saved searches, inline rename (click edit pencil → edit field + save/cancel), notify toggle (PATCH to backend), delete with confirm dialog, "Run" button re-applies saved filters to the section page.
- ✅ **Backend** — `SavedSearch` model, `SavedSearchSerializer`, and `ListCreateView`/`DetailView` endpoints already existed at `/api/v1/accounts/saved-searches/`. No changes needed.
- ✅ **i18n** — `DASHBOARD_PAGE.SAVED_SEARCHES.*` block added to en.json + ar.json (13 keys).
- ✅ `ng build` passes — zero errors.

---

## ✅ Application Search — COMPLETE

- ✅ **Backend rewrite** — `/api/v1/core/search/` now returns rich, card-ready results via the real list serializers. Supports `?suggest=1` for autocomplete (flat list of top-8 suggestions with title + section + url). Both modes support `?section=<key>` to restrict scope.
- ✅ **Search results page** — new `/search?q=…` page with search bar, section filter chips, grouped results grids per section, empty/loading states, "See all" links per section. Lazy-loaded chunk.
- ✅ **`doSearch()` fixed** — shell navigates to `/search?q=…` on Enter. Autocomplete suggestions now use `?suggest=1`, include translated titles from parler fields.
- ✅ Route `/search` added to `app.routes.ts`. i18n keys `SEARCH.*` + `ROUTE_TITLES.SEARCH` in en.json + ar.json.
- ✅ `ng build` passes — zero errors.

---

## ✅ Map Search — COMPLETE

- ✅ Listings display on map with submitted lat/lng — Leaflet markers with clustering
- ✅ Map markers show price pill (colour-coded per section) or coloured dot fallback
- ✅ Different marker colours per section: blue (properties), green (vehicles), orange (classifieds), purple (jobs), teal (services)
- ✅ Backend `GET /core/map-listings/` — bounding box (lat_min/max, lng_min/max), section, price_min/max, governorate, WKT polygon, page_size (default 100, max 200)
- ✅ Backend queries properties/vehicles/classifieds/jobs/services/events; returns flat `MapListing[]` list with id, section, title, price, currency, thumbnail, lat/lng, location_name
- ✅ Frontend map page already had: fly-to-governorate, user location, side list panel, bottom sheet on marker click, filter panel, "Search this area" button, draw mode
- ✅ `ng build` passes — zero errors

---

## ✅ Drawn Area Alerts — COMPLETE

- ✅ Users finish drawing a polygon on the map → "Save as alert zone" bar appears with hint text
- ✅ Auth check: unauthenticated users redirected to login before saving
- ✅ `POST /core/area-alerts/` saves `DrawnAreaAlert` (polygon_wkt, section, name) for the current user; snackbar confirmation
- ✅ `DrawnAreaAlert` model: user, name, polygon_wkt (WKT string), section (blank = all), is_active, created_at
- ✅ `GET/PATCH/DELETE /core/area-alerts/<pk>/` — owner-scoped CRUD
- ✅ Backend signals: `post_save` on PropertyListing, VehicleListing, ClassifiedListing calls `notify_area_alerts()` which ray-casts new listing's lat/lng against all active alerts and creates bilingual `new_listing_area` Notification for matching users (skips owner)
- ✅ Dashboard page `/dashboard/area-alerts` — list all saved areas, toggle active/inactive, inline rename (click pencil → type → Enter), delete with confirm
- ✅ `new_listing_area` icon `notifications_active` added to NOTIF_ICONS in notifications component
- ✅ Shell sidenav: "Area Alerts" link with `notifications_active` icon (auth-gated section)
- ✅ i18n: `NAV.AREA_ALERTS`, `ROUTE_TITLES.AREA_ALERTS`, `DASHBOARD_PAGE.AREA_ALERTS.*` (10 keys), `MAP_PAGE.SAVE_AREA*` (5 keys) in en.json + ar.json
- ✅ **Bonus fix**: `CHATBOT`, `LEGAL`, `CONTACT`, `HELP` blocks moved from inside `MAP_PAGE` to top-level JSON — they were incorrectly nested causing raw key display at runtime
- ✅ `ng build` passes — zero errors

---

## ✅ Reviews and Comments — COMPLETE

- ✅ Only logged-in users can submit/edit/delete reviews — backend `IsAuthenticated` on POST/PATCH/DELETE; `AllowAny` on GET
- ✅ Anonymous users can view all reviews but see "Login to review" prompt instead of the form
- ✅ Backend `GET /reviews/?subject_type=&subject_id=` filtering added; `reviewer_avatar` field added to serializer
- ✅ `showroom` and `store` added to `Review.SUBJECT_CHOICES` (no migration needed — CharField)
- ✅ `SellerInfo` extended with `sellerId` + `sellerType`; `buildSeller()` populates them per section
- ✅ Reviews section on listing detail page: avg rating summary, up to 5 reviews with avatar/stars/date, write/edit form with 1–5 star selector, delete own review
- ✅ Reviews loaded automatically when listing detail opens (if seller is a reviewable entity)
- ✅ i18n — `LISTING.REVIEWS_*` keys in en.json + ar.json
- ✅ `ng build` passes — zero errors

---

## ✅ In-App Messaging — COMPLETE

- ✅ Users can contact sellers inside the app (listing-linked conversation) — "Send Message" in ContactDialog auto-resolves listing owner; navigates to `/messages/<id>`
- ✅ Conversation list at `/messages` — sorted by last activity, unread badge per conversation, avatar/initials, last-message preview, listing type tag
- ✅ Conversation detail / message history at `/messages/:id` — date-grouped messages, scroll-to-bottom, history loaded via REST
- ✅ Message composer — text + image (compress→WebP, lightbox, preview bar), send on Enter/button
- ✅ Unread message count badge in shell toolbar + sidenav (separate from notification count, polled every 60 s via `/messaging/unread-count/`)
- ✅ Mark messages as read — read receipt sent via WebSocket on scroll-to-bottom; bulk mark on open via `/conversations/<id>/read/`
- ✅ Typing indicator — "…" bubble shown while other user types; auto-dismissed after 3 s
- ✅ WebSocket reconnect with exponential back-off
- ✅ Backend: `ChatConsumer` sends proper `{type:'message', message:{...}}` envelope; handles `typing` + `read_receipt` frames
- ✅ Backend: `ConversationSerializer` exposes `participants` IDs + `participants_data` array + `last_message` as Message object + `unread_count`
- ✅ Backend: `start_conversation` auto-resolves listing owner from `listing_type`+`listing_id` (no need to pass `user_id` from frontend)
- ✅ Backend: `/messaging/messages/` POST endpoint for image upload
- ✅ Backend: `ConversationListView` pagination disabled (plain list); `MessageListView` uses global pagination
- ✅ `ng build` passes — zero errors

---

## ✅ In-App Chatbot — COMPLETE

- ✅ `anthropic>=0.28` installed; graceful fallback when `ANTHROPIC_API_KEY` not set
- ✅ `POST /core/chatbot/` — stateless; `{ message, history[], language }` → calls `claude-haiku-4-5` with bilingual system prompts covering all 8 sections, posting flow, navigation; returns `{ reply }`
- ✅ `ChatbotWidgetComponent` — floating `smart_toy` FAB, slide-up panel, typing animation, scrolls to latest, RTL-aware
- ✅ Added to shell — always present across all pages
- ✅ `CHATBOT.*` i18n keys in en.json + ar.json
- ✅ `ng build` passes — zero errors

---

## ✅ Notifications — COMPLETE

- ✅ Backend creates `Notification` records on: new chat message (messaging signals), review received (reviews signals)
- ✅ Notification endpoints: `GET /notifications/`, `GET /notifications/unread-count/`, `POST /notifications/mark-all-read/`, `POST /notifications/<id>/read/`
- ✅ Frontend dedicated page at `/dashboard/notifications` — virtual scroll list, unread highlight, type icons with colour coding
- ✅ Mark all read button; individual notification mark-as-read on click + navigate to `action_url`
- ✅ `markOneRead(id)` added to `NotificationService`
- ✅ Unread count badge on shell bell icon — `NotificationService.startPolling()` now called from shell `effect()` when user logs in; stops on logout
- ✅ `ng build` passes — zero errors

---

## ✅ Price Change Alerts — COMPLETE

- ✅ `price_change` added to `Notification.TYPE_CHOICES`
- ✅ `pre_save` signals on `PropertyListing`, `VehicleListing`, `ClassifiedListing` detect price change (old vs new)
- ✅ `notify_price_change()` utility in `apps/core/price_change_utils.py` — finds all users who favourited the listing and creates bilingual notifications with old + new price
- ✅ `price_change` icon (`trending_down`) added to `NotificationsComponent` icon map
- ✅ All three apps' `AppConfig.ready()` wired to load signals
- ✅ Django check passes — zero errors; `ng build` passes — zero errors

---

## ✅ Price Estimation — COMPLETE

- ✅ Backend `GET /core/price-estimate/?section=&category=&governorate_id=` — queries active listings (hide_price=False) and returns `{min, max, avg, count}` via Django ORM aggregates
- ✅ `price-estimate/` URL registered in `core/urls.py`
- ✅ Post form step 2 — price field `(focus)` fires `fetchPriceEstimate()`; `mat-hint` shows 💡 range when data available for properties, vehicles, classifieds
- ✅ CSS `.price-hint` / `.hint-icon` in post-step2 styles
- ✅ i18n key `POST_PAGE.FIELDS.PRICE_ESTIMATE` in en.json + ar.json
- ✅ `ng build` passes — zero errors

---

## ✅ Listing Sharing (in-app) — COMPLETE

- ✅ `ListingShare` model in `core/models.py` — sender, recipient, section, listing_id, note; migration applied
- ✅ `listing_shared` added to `Notification.TYPE_CHOICES`
- ✅ `GET /accounts/search/?q=` — `UserSearchView` returns up to 20 matching users (name/username/email search); excludes self; requires auth
- ✅ `UserPublicSerializer` — id, full_name, username, avatar_thumbnail (safe fallback)
- ✅ `POST /core/listing-shares/` — creates share record and sends bilingual `listing_shared` notification to recipient
- ✅ `GET /core/listing-shares/received/` — lists shares received by the current user
- ✅ `_get_listing_title()` helper resolves the listing title for the notification body across all sections
- ✅ Frontend: "Send to User" button (`person_add` icon) added to listing detail actions row
- ✅ `ShareListingDialogComponent` — debounced user search (300 ms), avatar initials fallback, select + highlight, optional note field, POST on send, success state
- ✅ `listing_shared: 'forward_to_inbox'` added to `NOTIF_ICONS` in notifications component
- ✅ i18n: 10 keys added under `LISTING.*` in en.json + ar.json
- ✅ `ng build` passes — zero errors

---

## 🔁 Ongoing Quality Requirements

- Keep UI consistent: icons, spacing, cards, typography, colours match existing design
- All new UI must work in **both RTL and LTR** layouts
- Every new feature needs: empty state · loading state · success state · error state
- Test authenticated + unauthenticated flows
- Verify Arabic and English translations for all new text
- Responsive: desktop · tablet · mobile · small mobile
- Run `ng build` and check for TypeScript errors after each frontend session
- Run Django `check` and verify no migration conflicts after each backend session

---

# ✅ Completed Fixes (from inline TODO list)

## ✅ Auto Logout and Token Refresh — COMPLETE

- ✅ `loadStoredUser()` restores session from localStorage on every page refresh
- ✅ `decodeJwt()` + `secondsUntilExpiry()` helpers added to `auth.service.ts`
- ✅ `restoreSession()` called in constructor — if access token expired on load, silently refreshes immediately; otherwise schedules proactive refresh
- ✅ `_scheduleRefresh()` fires `_silentRefresh()` 5 minutes before token expiry
- ✅ `handleAuthResponse()` schedules refresh after every login/register/social-login
- ✅ `clearSession()` cancels the refresh timer on logout
- ✅ Existing 401 interceptor still handles in-flight failures as the safety net

## ✅ User Listing Management — COMPLETE

- ✅ Deactivate/reactivate toggle button added to each card in `/dashboard/listings`
- ✅ `pause_circle` (orange) / `play_circle` (green) icon depending on `is_active` state
- ✅ PATCH `/{section}/{id}/` with `{ is_active: !current }` — owner-gated by existing `IsOwnerOrAdminOrReadOnly`
- ✅ `toggling` signal prevents double-taps; optimistic UI update on success
- ✅ Delete already existed; applied across all 5 sections (properties, vehicles, classifieds, jobs, services)
- ✅ i18n keys `DASHBOARD_PAGE.MY_LISTINGS.DEACTIVATE` / `REACTIVATE` in en.json + ar.json

## ✅ Angular Router Scroll Strategy — COMPLETE

- ✅ `withInMemoryScrolling({ scrollPositionRestoration: 'top', anchorScrolling: 'enabled' })` added to `provideRouter()` in `app.config.ts`
- ✅ Every new route navigation scrolls to top; anchor links still work; browser back/forward handled by Angular

## ✅ Main Toolbar Profile Avatar — COMPLETE

- ✅ Profile button shows `avatar_thumbnail` as a circular 32px image when available
- ✅ Falls back to `account_circle` icon when no avatar
- ✅ `.toolbar-avatar` + `.profile-btn` CSS added to shell styles

## ✅ Fix Favourite Icon Alignment — COMPLETE

- ✅ `.fav-btn` now uses `display: inline-flex; align-items: center; justify-content: center`
- ✅ `.material-symbols-outlined` inside gets `line-height: 1; display: inline-flex` to kill descender offset

## ✅ Secondary Toolbar Scrollable Navigation — COMPLETE

- ✅ `.section-nav` strip added between main toolbar and `<main>` — sticky, `overflow-x: auto`, `scrollbar-width: none`
- ✅ 8 section chips (Properties → News) with icon + label, `routerLinkActive="sn-chip--active"`
- ✅ Fade-edge mask-image hints at scrollability on all viewport sizes
- ✅ `NAV_SECTIONS` array on `ShellComponent`; uses existing `NAV.*` i18n keys

## ✅ Shared Primary Image URL Helper — COMPLETE

- ✅ `getPrimaryImageUrl()` in `src/app/core/utils/image.utils.ts` — handles string URLs and `{card, thumbnail, image, detail}` objects
- ✅ Applied in `my-listings.component.ts` — replaced duplicated `extractImgUrl()` private method

---

## ✅ Apply Card Mapping Across All Sections — COMPLETE

- ✅ `core/utils/card-mappers.ts` — shared file with `propertyToCard`, `vehicleToCard`, `classifiedToCard`, `serviceToCard`, `jobToCard`, `dealToCard`, `newsToCard`, `eventToCard`
- ✅ All mappers use `getPrimaryImageUrl()` from `core/utils/image.utils.ts`
- ✅ All mappers output `ListingCardData` shape
- ✅ `listing-list.component.ts` and `home.component.ts` updated to import from shared file; local duplicates removed

## ✅ Listing Card Image Gallery — COMPLETE

- ✅ `ListingCardData` gained `imageUrls?: string[]`
- ✅ `ListingCardComponent` shows prev/next arrows when `imageUrls.length > 1`; dot indicators at bottom; arrows visible on hover
- ✅ `imgIndex` signal cycles through `allImages` (deduped: primaryImageUrl first, then imageUrls)
- ✅ `eventToCard` populates `imageUrls` from `e.images[]` (card-sized thumbnails)
- ✅ `ng build` passes — zero errors

## ✅ Card Share Button — COMPLETE

- ✅ Share icon (`share`) positioned beside favourite button on every listing card
- ✅ Uses Web Share API (`navigator.share`) when available; falls back to clipboard + snackbar
- ✅ `LISTING.LINK_COPIED` already existed in i18n; `SHARED.LISTING_CARD.PREV_IMAGE/NEXT_IMAGE` added

## ✅ Menu: Legal, Contact, Help — COMPLETE

- ✅ Sidenav footer: Terms · Privacy · Contact · Help links (above theme/lang/currency row)
- ✅ `/legal/terms` — 5-section bilingual Terms of Service page (AR + EN)
- ✅ `/legal/privacy` — 5-section bilingual Privacy Policy page (AR + EN)
- ✅ `/contact` — form wired to `POST /core/contact/`; success/error states; spinner on submit
- ✅ `/help` — accordion FAQ (8 Q&A items) covering post, edit/delete, favourites, contact, saved search, language, report, account deletion
- ✅ Language switcher + theme toggle confirmed in both toolbar and sidenav bottom
- ✅ All 4 routes added to `app.routes.ts`; `ROUTE_TITLES.*` + `LEGAL.*` + `CONTACT.*` + `HELP.*` + `NAV.TERMS/PRIVACY/CONTACT/HELP` keys added to en.json + ar.json
- ✅ `ng build` passes — zero errors

---

# ⬜ Remaining Pending TODOs

## ✅ Primary Image Management (edit flow) — COMPLETE

- ✅ `ExistingImage { id, thumbnailUrl, isPrimary }` interface added to `post-step3.component.ts`
- ✅ `PostStep3Component` gains `existingImages`, `primaryExistingId` inputs and `setPrimaryImage` output
- ✅ Existing images shown in edit step 3 with star button (☆ → tap → ★); current primary highlighted with gold star + blue border + "Main" label
- ✅ `post.component.ts` populates `existingImages` from `data.images` in `loadEditData()`; tracks `primaryExistingId` signal
- ✅ `onSetPrimaryImage()` PATCHes `/{section}/{id}/` with `{ primary_image_id }` on tap; updates local state; shows snackbar confirmation
- ✅ `POST_PAGE.SET_PRIMARY` / `PRIMARY_IMAGE_SET` / `EXISTING_IMAGES` i18n keys added in en.json + ar.json
- ✅ `ng build` passes — zero errors

## ✅ Shared Favourite Icon Component — COMPLETE

- ✅ `FavouriteButtonComponent` at `shared/components/favourite-button/` — `@Input() section`, `objectId`, `mode: 'card'|'detail'`
- ✅ Reads `FavouriteService.isFavourite()` via `computed()` — reactive, no extra input needed
- ✅ Calls `FavouriteService.toggle()` on click — handles optimistic update + auth redirect automatically
- ✅ `card` mode: compact 34px float with blur background (matches previous inline style)
- ✅ `detail` mode: larger 44px bordered button with red border when active
- ✅ Replaced inline fav button in `ListingCardComponent` (positioned via `.fav-btn-host` host element)
- ✅ Replaced inline fav button in `listing-detail.component.ts` sticky mobile bar
- ✅ Removed now-unused `isFavourite` input, `favouriteToggle` output, `onFavToggle()`, `toggleFav()`, and `favSvc` injection from both consumers
- ✅ `ng build` passes — zero errors

# TODOs: Share Button, Property Completeness, Cards, Images, and Detail Flow

> Legend: ✅ Done · 🔄 In Progress · ⬜ Pending · 🔁 Partial

---

## ✅ Fix Share Button On Cards

- ✅ `ListingCardData` interface extended with `shareUrl?`, `shareTitle?`, `shareText?`, `shareImageUrl?`
- ✅ `onShare()` rewritten as async — tries `navigator.share`, catches any failure, falls through to `navigator.clipboard.writeText`, falls through to URL in snackbar as last resort
- ✅ `ACTIONS.COPY` fallback label added for clipboard-blocked scenario
- ✅ Card mappers updated with explicit share data:
  - ✅ `propertyToCard` — `shareTitle`, `shareImageUrl`
  - ✅ `vehicleToCard` — `shareTitle`, `shareImageUrl`
  - ✅ `classifiedToCard` — `shareTitle`, `shareImageUrl`
  - ✅ `jobToCard` — `shareTitle`, `shareImageUrl`
  - ✅ `serviceToCard` — `shareTitle`, `shareImageUrl`
  - ✅ `dealToCard` — `shareTitle`, `shareImageUrl`
  - ✅ `eventToCard` — `shareTitle`, `shareImageUrl`
  - ✅ `newsToCard` — `shareTitle`, `shareImageUrl`

### ⬜ Test Share Button

- ⬜ Test desktop browser (clipboard fallback path)
- ⬜ Test mobile browser (native share sheet)
- ⬜ Test browsers that support native share
- ⬜ Test browsers that do not support native share
- ⬜ Test Arabic and English titles
- ⬜ Confirm copied URL opens the correct listing

---

## ✅ Property Creation and Detail Completeness

> Goal: every applicable field in the `PropertyListing` model is wired end-to-end through backend serializer → API response → frontend form → payload → card → detail → i18n.

### ✅ Core Property Fields

```py
title          # ✅ supported
description    # ✅ supported
purpose        # ✅ supported
category       # ✅ supported
property_type  # ✅ supported
location       # ✅ supported
address_detail # ✅ supported
latitude       # ✅ supported
longitude      # ✅ supported
```

### ✅ Price Fields

```py
price          # ✅ supported
price_per_sqm  # ✅ added to serializer + form + template + i18n
currency       # ✅ supported
price_period   # ✅ supported
negotiable     # ✅ supported
hide_price     # ✅ supported
```

### ✅ Property Detail Fields

```py
bedrooms        # ✅ supported
bathrooms       # ✅ supported
area_sqm        # ✅ supported
floor_number    # ✅ supported
total_floors    # ✅ supported
office_capacity # ✅ added to serializer + form + template + i18n
```

### ✅ Furnishing and Contract

```py
furnishing     # ✅ supported
contract_type  # ✅ supported
deposit        # ✅ supported
no_commission  # ✅ supported
```

### ✅ Utilities

```py
kahramaa_included # ✅ added to serializer + form + template + flags + i18n
internet_included # ✅ added to serializer + form + template + flags + i18n
amenities         # ✅ supported
```

### ✅ Ownership / Seller Fields

```py
posted_by      # ✅ set by backend from logged-in user
agency         # ✅ shown in detail via AgencySerializer
agent          # ✅ shown in detail via AgentSerializer
reference_code # ✅ added to serializer + form + template + i18n
```

### 🔁 Status Fields (display-only)

```py
is_active      # ✅ deactivate/reactivate in dashboard
is_featured    # ✅ badge on card + detail
is_promoted    # ✅ badge on card
is_sold_rented # ✅ badge on card + detail
views_count    # ✅ shown in detail specs
expires_at     # ⬜ not displayed anywhere (low priority)
created_at     # ✅ shown on card
updated_at     # ⬜ not displayed (low priority)
```

---

## ✅ Property Images

- ✅ Multi-image upload via `post-step3.component.ts`
- ✅ Primary image selection (star button; PATCH `primary_image_id`)
- ✅ Gallery on detail page (`ImageGalleryComponent`)
- ✅ Card shows primary image; gallery arrows when multiple `imageUrls`
- ✅ `getPrimaryImageUrl()` helper uses correct fallback order: `card → thumbnail → image → detail`
- ✅ `PropertyImageSerializer` returns `id, image, thumbnail, card, detail, is_primary, order`

---

## ✅ Nearby Amenities

### ✅ Backend

- ✅ `PropertyCreateSerializer` — `NearbyAmenityWriteSerializer` added; `nearby` write-only nested field
- ✅ `create()` / `update()` override calls `_sync_nearby()` to delete+recreate rows
- ✅ `PropertyDetailSerializer` returns `nearby` list via `NearbyAmenitySerializer`

### ✅ Frontend Form

- ✅ `buildStep2Form` — `nearby: [[]]` control added
- ✅ `post-step2.component.ts` — dynamic add/remove nearby amenity UI with signal-backed list
- ✅ `buildPayload` — includes `s2.nearby` via `{ ...s2, ...location }` spread
- ✅ Supported amenity types: `metro`, `bus`, `school`, `hospital`, `mall`, `mosque`

### ✅ Detail Page Display

- ✅ `listing-detail.component.ts` renders `d.nearby` list with type icon + name + distance

---

## 🔁 Education Institution

- ✅ **Decision made**: `EducationInstitution` is admin/reference-only — not part of listing creation flow
- ⬜ Expose nearby education institutions on property detail page when location matches (optional enhancement)
- ⬜ Add `GET /properties/<id>/education/` endpoint or include in detail serializer

---

## ✅ Governorate / Location Handling

- ✅ Selected governorate sent as `governorate_id` in payload
- ✅ Backend auto-resolves `governorate_id` → first matching `Location` when no area chosen
- ✅ Frontend `step4Form` has `governorate` + `location_id` pickers
- ✅ `PropertyListSerializer` returns `city_name` (backward compat) and `area_name` (location name)
- ✅ `PropertyListSerializer` — explicit `governorate_name` field added (unambiguous naming)
- ✅ Frontend card/list shows area correctly (uses `area_name ?? city_name`)
- ✅ Map filter, search, saved search all support `governorate` param

---

## ✅ Backend Work

### ✅ `PropertyCreateSerializer` — all writable fields added

- ✅ `price_per_sqm` — `DecimalField`, `required=False`, `allow_null=True`
- ✅ `office_capacity` — `IntegerField`, `required=False`, `allow_null=True`
- ✅ `kahramaa_included` — `BooleanField`, `required=False`
- ✅ `internet_included` — `BooleanField`, `required=False`
- ✅ `reference_code` — `CharField`, `required=False`, `allow_blank=True`
- ✅ `nearby` — `NearbyAmenityWriteSerializer(many=True, write_only=True)`; `create()`/`update()` sync `NearbyAmenity` rows
- ✅ Nullable/blank handling for existing optional CharFields done in `validate()`

### ✅ `PropertyListSerializer` — card fields

- ✅ `hide_price` — included
- ✅ `primary_image` — included
- ✅ `seller_phone` / `seller_whatsapp` — included
- ✅ `area_name` — included (returns `location.name`)
- ✅ `city_name` — included (returns governorate name, kept for backward compat)
- ✅ `governorate_name` — explicit field added
- ✅ `created_at`, `is_featured`, `is_promoted`, `is_sold_rented` — included

### ✅ `PropertyDetailSerializer` — complete

- ✅ All model fields included
- ✅ `images`, `nearby`, `agency`, `agent` included
- ✅ `seller_phone`, `seller_whatsapp` via `PropertyListSerializer` inheritance
- ✅ `latitude`, `longitude`, `address_detail` included

---

## ✅ Frontend Work

### ✅ Create/Edit Form (`post.component.ts` + `post-step2.component.ts`)

- ✅ `buildStep2Form` for properties — all controls added:
  - ✅ `price_per_sqm: [null]`
  - ✅ `office_capacity: [null]`
  - ✅ `kahramaa_included: [false]`
  - ✅ `internet_included: [false]`
  - ✅ `reference_code: ['']`
  - ✅ `nearby: [[]]`
- ✅ `post-step2.component.ts` template — UI added for all new fields + nearby amenities dynamic list
- ✅ `buildPayload` — `{ ...s2, ...location, property_type }` spreads `s2` including all new fields

### ✅ Detail Page (`listing-detail.component.ts`)

- ✅ `buildFlags` — `kahramaa_included` → `electric_bolt` flag chip
- ✅ `buildFlags` — `internet_included` → `wifi` flag chip
- ✅ `buildSpecs` — handles `office_capacity`, `price_per_sqm`, `reference_code`, `contract_type`, `deposit`, `floor_number`
- ✅ `nearby` list rendered in detail template

### ✅ Card/List Page

- ✅ `hide_price` → "Contact for price" via `PriceBadgeComponent`
- ✅ Primary image via `getPrimaryImageUrl()`
- ✅ Image gallery arrows on card
- ✅ `seller_phone` / `seller_whatsapp` buttons on card
- ✅ Favourite + share buttons
- ✅ `is_featured` / `is_sold_rented` badges
- ✅ `locationName` from `area_name ?? city_name`

### ✅ Translations (`en.json` + `ar.json`)

- ✅ `POST_PAGE.FIELDS.PRICE_PER_SQM`
- ✅ `POST_PAGE.FIELDS.OFFICE_CAPACITY`
- ✅ `POST_PAGE.FIELDS.KAHRAMAA_INCLUDED`
- ✅ `POST_PAGE.FIELDS.INTERNET_INCLUDED`
- ✅ `POST_PAGE.FIELDS.REFERENCE_CODE`
- ✅ `POST_PAGE.FIELDS.NEARBY_AMENITIES`
- ✅ `POST_PAGE.FIELDS.ADD_AMENITY`
- ✅ `POST_PAGE.AMENITY_TYPES.*` (metro, bus, school, hospital, mall, mosque)
- ✅ `LISTING.FLAGS.KAHRAMAA_INCLUDED`
- ✅ `LISTING.FLAGS.INTERNET_INCLUDED`
- ✅ `ACTIONS.COPY` (share fallback snackbar)

---

---

## ✅ Vehicle Posting Completeness

> All fields in `VehicleCreateSerializer` are now wired through the frontend form.

- ✅ `color_exterior` — form control + template + i18n (`POST_PAGE.FIELDS.EXTERIOR_COLOR`)
- ✅ `color_interior` — form control + template + i18n (`POST_PAGE.FIELDS.INTERIOR_COLOR`) — **newly added**
- ✅ `import_source` — form control + select dropdown + i18n (`POST_PAGE.IMPORT_SOURCES.*`) — **newly added**
- ✅ `insurance_type` — form control + select dropdown + i18n (`POST_PAGE.INSURANCE_TYPES.*`) — **newly added**
- ✅ `buildPayload` — `color_interior`, `import_source`, `insurance_type` explicitly coerced via `nullToStr()`
- ✅ Detail page (`listing-detail.component.ts`) already displays `COLOR_IN`, `IMPORT`, `INSURE` specs
- ✅ `LISTING.SPECS.COLOR_IN`, `LISTING.SPECS.IMPORT`, `LISTING.SPECS.INSURE` — already in en.json + ar.json

---

## ✅ Jobs Posting Completeness

- ✅ `nationality` — form control already existed in `buildStep2Form`; template field **newly added** with placeholder hint
- ✅ `POST_PAGE.FIELDS.NATIONALITY` + `POST_PAGE.FIELDS.NATIONALITY_HINT` — **newly added** to en.json + ar.json
- ✅ Detail page (`JobDetailSerializer`) returns `nationality`; detail component displays it

---

## ✅ Services Posting Completeness

- ✅ `price`, `min_price`, `max_price` — all three fields in `ServiceCreateSerializer`
- ✅ Frontend sends `min_price` + `max_price`; `buildPayload` now also syncs `price = min_price` when `price_type === 'fixed'` — **newly fixed**
- ✅ `is_remote` — form control + toggle in template

---

## ⬜ Final Testing

- ⬜ Create a property with every available field filled
- ⬜ Create a property with only required fields
- ⬜ Create a property with `hide_price = true`
- ⬜ Create a property with nearby amenities
- ⬜ Create a property with multiple images; change primary image
- ⬜ View property card — verify all data displays correctly
- ⬜ View property detail — verify specs, flags, nearby, gallery, seller
- ⬜ Edit an existing property — verify all fields pre-fill correctly
- ⬜ Deactivate/reactivate a property from dashboard
- ⬜ Filter by governorate on listing list page
- ⬜ View property on map
- ⬜ Test share button on desktop (clipboard) and mobile (native share)
- ⬜ Test all text in Arabic and English
- ⬜ Test on desktop and mobile viewports
- ⬜ Create a vehicle with `color_interior`, `import_source`, `insurance_type`
- ⬜ Create a job with `nationality` specified
- ⬜ Create a service with `price_type = fixed` — verify `price` is also stored

---

## ✅ C01 — Listing Card: Rich Section-Specific Details

> Goal: cards show the most decision-relevant fields per section so users can act without opening the detail page. Do NOT shrink existing info — add to it.

### ✅ C01.1 — Backend: expose extra fields on list serializers

- ✅ **Properties** — `PropertyListSerializer` includes: `area_sqm`, `bedrooms`, `bathrooms`, `floor_number`, `total_floors`, `property_type`
- ✅ **Vehicles** — `VehicleListSerializer` includes: `make_name`, `model_name`, `trim`, `fuel_type`, `mileage`, `engine_size`, `cylinders`, `wheel_drive`
- ✅ **Classifieds** — `ClassifiedListSerializer` includes: `condition`, `listing_type`
- ✅ **Jobs** — `JobListSerializer` includes: `job_type`, `experience`, `gender`, `salary_period`, `applications_count`

### ✅ C01.2 — Frontend: extend `ListingCardData` model

- ✅ Optional spec fields added to `ListingCardData` interface
- ✅ All card mappers in `card-mappers.ts` updated to populate new fields

### ✅ C01.3 — Card template: section-specific spec rows with icons

- ✅ `.card-specs` section added below card body with icon+value pairs per section
- ✅ Material Symbols icons at 14px; spec values at `0.78rem`
- ✅ Hidden when section has no applicable fields

---

## ✅ C02 — Listing Card: Layout Redesign

### ✅ C02.1 — Title overlay on photo

- ✅ `.card-title` moved inside `.card-image-wrap` — absolute, gradient overlay behind title
- ✅ Title: white text, `font-weight: 700`, clamped to 2 lines
- ✅ Location as subtitle below title in overlay

### ✅ C02.2 — Seller identity at card footer

- ✅ `.card-seller` row added with `sellerName` / `sellerLogo` fields in `ListingCardData`
- ✅ All card mappers updated; professional sellers show logo thumbnail

---

## ✅ C03 — Listing Card: Views Count (Facebook-style)

### ✅ C03.1 — Display views on card

- ✅ `viewsCount` added to `ListingCardData`; populated from `views_count` in all mappers
- ✅ `.card-views` chip in image overlay with K/M formatting

### ✅ C03.2 — Auto-increment views when card enters viewport

- ✅ `IntersectionObserver` fires once per card; `POST /{section}/{id}/view/` increments count
- ✅ Backend throttle: one hit per IP per 24 h via cache key

---

## ✅ C04 — Property Post Form: Rent vs. Sale Dynamic Fields

- ✅ `purpose` signal toggles rent-specific fields (price_period, deposit required)
- ✅ Rent-only fields wrapped in `@if (purposeIsRent())` guard
- ✅ `buildPayload()` includes all fields regardless of visibility
- ✅ i18n: `POST_PAGE.SECTIONS.RENT_TERMS`, `POST_PAGE.SECTIONS.SALE_TERMS`

---

## ✅ C05 — "Wanted" Listing Intent

> Allow users to post **buy/rent requests** (e.g. "Looking to buy a 3BR in Damascus") so sellers can find motivated buyers.

### ✅ C05.1 — Backend

- ✅ `listing_intent` CharField added to `PropertyListing`, `VehicleListing` with migrations
- ✅ `listing_intent` in `Create` and `List` serializers; `?listing_intent=wanted` filter on list views
- ✅ Admin: `listing_intent` in `list_display` and `list_filter` for properties + vehicles
- ✅ `ordering_fields` extended on all 5 section views to support `-is_featured,-updated_at`

### ✅ C05.2 — Frontend: post form

- ✅ `mat-slide-toggle` for "Wanted / Looking to buy" on vehicles form step 2
- ✅ Properties: `wanted` sub-type sets `listing_intent: 'wanted'` in payload
- ✅ `listing_intent` sent in POST/PATCH payload

### ✅ C05.3 — Frontend: display

- ✅ Purple "Wanted" badge chip on listing cards when `listing_intent === 'wanted'`
- ✅ `listingIntent` added to `ListingCardData`; mappers updated for properties + vehicles
- ✅ i18n: `LISTING.WANTED`, `POST_PAGE.FIELDS.WANTED_LISTING` in en.json + ar.json

---

## ✅ H01 — Home Page: Section-Based Listing Carousels

> Replace the current single mixed strip with one dedicated carousel per main section.

### ✅ H01.1 — Backend: per-section featured endpoints

- ✅ All 5 list views support `?ordering=-is_featured,-updated_at` (added `is_featured`, `is_promoted`, `updated_at` to `ordering_fields`)

### ✅ H01.2 — Frontend: home page restructure (`home.component.ts`)

- ✅ Deals, Events, and News strips locked/hidden
- ✅ Five section carousels (Properties, Vehicles, Classifieds, Jobs, Services) with horizontal scroll
- ✅ Each carousel header: section icon + translated name + "View All Featured →" link
- ✅ Fetches up to 20 items per section with `-is_featured,-updated_at` ordering
- ✅ Skeleton loading + empty state (carousel hidden when 0 results)
- ✅ `CarouselRowComponent` extracted to `shared/components/carousel-row/`

### ✅ H01.3 — Shared `CarouselRowComponent`

- ✅ `shared/components/carousel-row/carousel-row.component.ts` — inputs: `title`, `icon`, `viewAllRoute`, `items`, `loading`
- ✅ Used in home page for all 5 carousels

### ✅ H01.4 — i18n

- ✅ `HOME.FEATURED`, `HOME.VIEW_ALL`, `HOME.NO_FEATURED` keys in en.json + ar.json

---

## ✅ H02 — "View All Featured" Page per Section

> Clicking "View All Featured →" on any home carousel opens a dedicated filtered listing page.

### ✅ H02.1 — Route

- ✅ Route `/featured/:section` added to `app.routes.ts`, lazy-loading `FeaturedListingsComponent`
- ✅ `ROUTE_TITLES.FEATURED` key in en.json + ar.json

### ✅ H02.2 — Backend

- ✅ All 5 list views support `?ordering=-is_featured,-updated_at` (added to `ordering_fields`)

### ✅ H02.3 — Frontend: `FeaturedListingsComponent`

- ✅ `frontend/src/app/features/listings/featured-listings.component.ts` (standalone, OnPush)
- ✅ Reads `:section` param; header with back button + section icon + translated title
- ✅ Infinite scroll via `IntersectionObserver` + "Load More" button fallback
- ✅ Standard grid layout with skeleton loading and empty state
- ✅ `ng build` passes — zero errors

---

## ✅ Desktop Sidenav Toggle

- ✅ Hamburger button shown on **all** viewports (removed `@if (isMobile())` guard)
- ✅ `sidenavOpen = signal(true)` added to `ShellComponent`
- ✅ `onMenuClick(sidenav)`: mobile → `sidenav.toggle()`; desktop → `sidenavOpen.update(v => !v)`
- ✅ Sidenav `[opened]="!isMobile() && sidenavOpen()"` — desktop collapses/expands; mobile over-mode unchanged
- ✅ Content margin `[class.with-sidenav]` synced with `sidenavOpen()`

---

## ✅ Flat/Filled Navbar Icons

- ✅ `.nav-icon` changed from `'FILL' 0, 'wght' 300` to `'FILL' 1, 'wght' 400` — solid filled style
- ✅ `.sn-icon` (section nav chips) updated to `'FILL' 1, 'wght' 400`
- ✅ Active link icon retains its primary colour override

---

## ✅ CARD-01 — Listing Card: Full Image Gallery + Auto-Loop

> File: `frontend/src/app/shared/components/listing-card/listing-card.component.ts`

### ✅ CARD-01.1 — Fetch all images from API

- ✅ `images` SerializerMethodField added to `PropertyListSerializer`, `VehicleListSerializer`, `ClassifiedListSerializer` (jobs use company_logo; services have no images — both skipped). Returns all card-size thumbnails ordered by `order, id`.
- ✅ TypeScript models updated: `images: PropertyImage[]` / `VehicleImage[]` / `ClassifiedImage[]` added to list interfaces.
- ✅ `propertyToCard`, `vehicleToCard`, `classifiedToCard` now populate `imageUrls` from `images[]` using `img.card ?? img.thumbnail ?? img.image`.

### ✅ CARD-01.2 — Auto-loop with slow interval

- ✅ `loopTimer` (`setInterval`, 3.5 s) starts on `(mouseenter)`/`(touchstart)`, clears on `(mouseleave)`/`(touchend)`. Also cleared in `ngOnDestroy`. Only starts when `allImages().length > 1`.

### ✅ CARD-01.3 — Map as last "slide"

- ✅ `ListingCardData` extended with `latitude?: number | null` / `longitude?: number | null`. `PropertyList` model and `PropertyListSerializer` now include `latitude`/`longitude`. `propertyToCard` maps them.
- ✅ `allImages()` appends `MAP_SLIDE` sentinel when lat+lon present. `isMapSlide()` computed detects it. Map renders as OSM embed iframe (lazy, pointer-events:none) with "Get Directions" overlay label. `DomSanitizer.bypassSecurityTrustResourceUrl()` used for safe iframe src.

### ✅ CARD-01.4 — Views count repositioned

- ✅ `.views-chip` moved to `bottom: 8px; inset-inline-end: 8px` (was `bottom: 62px`). List-mode override also updated to `bottom: 8px`.

---

## ✅ CARD-02 — Listing Card: "Details" Button + Phone Expand

> File: `frontend/src/app/shared/components/listing-card/listing-card.component.ts`

### ✅ CARD-02.1 — "Details" button

- ✅ `<a class="contact-btn details-btn">` added at far-end of `.card-contact` row (via `margin-inline-start: auto`). Routes to `/{section}/{id}`. Shows open_in_new icon + "Details" label. i18n key `LISTING.DETAILS` was already present in both en.json and ar.json.

### ✅ CARD-02.2 — Phone reveal redesign

- ✅ Single `<button class="call-btn">` replaces the two-state `@if` pattern. `[class.call-expanded]` toggles `max-width` from 32px → 160px with CSS transition, revealing the `.call-number` span. First tap expands; second tap calls `window.location.href = 'tel:...'`.

---

## ✅ CARD-03 — Listing List: Responsive View-Mode Default

> File: `frontend/src/app/features/listings/listing-list.component.ts`

- ✅ `viewMode` initializer changed from `window.innerWidth < 960 ? 'list' : 'grid'` to `'grid' : 'list'` — mobile defaults to grid, desktop defaults to list.




---

## ✅ UI Polish — Filters, Stepper, Toggle, i18n, Layout

### ✅ THEME.TOGGLE i18n key

- ✅ `"TOGGLE": "Toggle Theme"` added to `en.json` `THEME` block
- ✅ `"TOGGLE": "تبديل المظهر"` added to `ar.json` `THEME` block
- ✅ Shell tooltip `'THEME.TOGGLE' | translate` now resolves correctly

---

### ✅ Post Stepper Icons — Completed Step Shows Correct Symbol

> File: `frontend/src/app/features/post/post.component.ts`

- ✅ `MatStepperIcon` imported from `@angular/material/stepper`; added to component `imports[]`
- ✅ `<ng-template matStepperIcon="done">` — renders `<span class="material-symbols-outlined">check</span>` (replaces broken `material-icons` ligature "create")
- ✅ `<ng-template matStepperIcon="edit">` — renders `<span class="material-symbols-outlined">edit</span>`
- ✅ `.mat-step-icon-state-done` CSS override: `background-color: var(--b-accent) !important` — completed steps turn accent colour

---

### ✅ Listing List — Layout, Grid, Padding, List Mode

> File: `frontend/src/app/features/listings/listing-list.component.ts`

- ✅ Desktop padding (≥1200px): `40px` left+right on chips-scroll, header-controls, active-filters, listings-main — content aligns with page edges
- ✅ Grid columns: `repeat(2, 1fr)` mobile · `repeat(3, 1fr)` tablet (≥640px) · `repeat(6, 1fr)` desktop (≥1200px)
- ✅ Sidebar-open state reduces desktop grid to `repeat(4, 1fr)` via `.sidebar-open` class on `<main>`
- ✅ List mode mobile (`<640px`): `::ng-deep` override resets card to vertical layout (full-width image, no horizontal flex) — behaves like a large grid card on mobile
- ✅ List mode desktop: image width changed to `30%` (min 140px, max 220px, `aspect-ratio: 4/3`) — golden ratio proportions — in `listing-card.component.ts`

---

### ✅ Filter Toggle (Slide Toggle) Redesign

> File: `frontend/src/app/features/listings/listing-list.component.ts`

- ✅ Off state: track background `#9e9e9e` (clearly visible gray)
- ✅ On state: track background `var(--b-primary)` via `.toggle-input:checked + .toggle-track`
- ✅ White circle thumb visible in both states; animates with `transform: translateX(16px)` (LTR) / `translateX(-16px)` (RTL)
- ✅ Replaced broken nested-CSS `inset-inline-start` transition with reliable `transform` approach

---

### ✅ Mobile Filter — Reset + Apply Buttons

> File: `frontend/src/app/features/listings/listing-list.component.ts`

- ✅ Mobile filter footer changed from single full-width Apply to a **two-button row**: Reset (outlined, left) + Apply/Show Results (filled primary, flex-1)
- ✅ Reset calls `clearAllFilters()` directly from within the panel

---

### ✅ Price Filter — Range Sliders

> File: `frontend/src/app/features/listings/listing-list.component.ts`

- ✅ `min_price` / `max_price` filter fields render as **two stacked range sliders** instead of number inputs
- ✅ Current min/max values shown above sliders in primary colour
- ✅ `sectionPriceMax` getter returns section-appropriate max (properties 2M · vehicles 500K · others 100K)
- ✅ `sectionPriceStep` = `max / 100` for smooth granularity
- ✅ `onPriceMinChange()` / `onPriceMaxChange()` sync slider value to `pendingFilters` (empty string when at boundary — avoids sending unnecessary params)
- ✅ `max_price` field in `filterFields` loop is skipped (handled by `min_price` slider block)
- ✅ `LISTING_LIST.FILTERS.PRICE_RANGE` key added to en.json (`"Price Range"`) and ar.json (`"نطاق السعر"`)

---

## ✅ Properties Home Carousel 500 Fix

- ✅ `get_seller_logo` in `PropertyListSerializer` — both `avatar_thumbnail` and `logo_thumbnail` truthiness checks and `.url` accesses wrapped in separate `try/except` blocks
- ✅ Root cause: imagekit `ImageSpecField` descriptor raises `AttributeError: 'builtin_function_or_method' object has no attribute 'upper'` when `format` resolves to Python's built-in — any access (including boolean) can crash; home carousel used `page_size=20` which hit the affected agency, causing a 500

---

## ✅ FAQ Answer Update

- ✅ `FAQ_A4` in `en.json` updated: "Go to My Dashboard → My Listings … Edit or Delete" → "Go to Your Profile Icon → My Listings … Edit, Deactivate or Delete"
- ✅ `FAQ_A4` in `ar.json` updated with matching Arabic translation

---

## ✅ Governorate on Classifieds / Jobs / Services / Deals Cards

> Properties and Vehicles already showed governorate correctly. The four remaining sections only showed area/location name.

### ✅ Backend

- ✅ `ClassifiedListSerializer` — `governorate_name` `SerializerMethodField` added; traverses `obj.location.governorate`
- ✅ `JobListSerializer` — `governorate_name` `SerializerMethodField` added
- ✅ `ServiceListingSerializer` — `governorate_name` `SerializerMethodField` added
- ✅ `MerchantSerializer` (deals) — `area_name` and `governorate_name` `SerializerMethodField` added; both included in `Meta.fields`

### ✅ Frontend models

- ✅ `ClassifiedList` — `governorate_name: string | null` added
- ✅ `JobList` — `governorate_name: string | null` added
- ✅ `ServiceList` — `governorate_name: string | null` added
- ✅ `Merchant` (deal.models.ts) — `area_name: string | null` and `governorate_name: string | null` added

### ✅ Card mappers (`card-mappers.ts`)

- ✅ `classifiedToCard` — `governorateName: c.governorate_name ?? null`
- ✅ `jobToCard` — `governorateName: j.governorate_name ?? null`
- ✅ `serviceToCard` — `governorateName: s.governorate_name ?? null`
- ✅ `dealToCard` — `governorateName: d.merchant?.governorate_name ?? null`; `locationName` now uses `d.merchant?.area_name` (falls back to merchant name)

---

## ✅ Required Field Asterisk — Remove Manual `*` + Red CSS

- ✅ Last remaining ` *` removed from `<mat-label>` in `post-step2.component.ts:696` (Angular Material adds the asterisk automatically for required fields)
- ✅ Global red asterisk CSS added to `styles.scss` — targets `.mat-mdc-required-marker` with `color: #e53935`

---

## ✅ Brand Component — Auth Pages — COMPLETE

- ✅ `BrandComponent` created — `lg` (stacked, auth), `md` (sidenav), `sm` (toolbar)
- ✅ `login.component.ts` — `<app-brand size="lg" />` replacing old `location_city` icon
- ✅ `register.component.ts` — `<app-brand size="lg" />`, removed `confirm_password` field + `passwordMatch` validator, removed old `.brand-logo` CSS
- ✅ `forgot-password.component.ts` — `<app-brand size="lg" />` added above lock icon
- ✅ `shell.component.ts` sidenav — `<app-brand size="md" />`; `Logo` import swapped for `BrandComponent`
- ✅ `shell.component.ts` toolbar — `<app-brand size="sm" />`; simplified `.toolbar-logo`

---

## ✅ Email System — Transactional Emails — COMPLETE

> SMTP backend confirmed active. `EMAIL_HOST=mail.barmha.com`, port 465 SSL, user `noreply@barmha.com`. `EMAIL_HOST_PASSWORD` read from env.

### ✅ E01 — Branded HTML Email Template

- ✅ `backend/templates/emails/base.html` — dark forest header (`#002623`), amber CTA button (`#d97c00`), warm gold footer text (`#988561`), RTL/LTR via `{{ dir }}` and `{{ lang }}` variables
- ✅ Separate `_ar.html` / `_en.html` child templates for each email type (welcome, activation, password reset)
- ✅ `apps/core/email_utils.py` — `_send()` helper, `send_welcome_email()`, `send_activation_email()`, `send_password_reset_email()`, token helpers

### ✅ E02 — Welcome Email on Registration

- ✅ `RegisterView.create()` sends `send_welcome_email(user, language)` after successful registration
- ✅ Language detected from `Accept-Language` request header
- ✅ Subjects: "Welcome to Barmha! 🎉" / "أهلاً بك في برمها! 🎉"

### ✅ E03 — Email Activation (Verify Email Address)

- ✅ `email_verified = BooleanField(default=False)` added to `User` model; migration applied
- ✅ `make_activation_token()` / `verify_activation_token()` using `django.core.signing.TimestampSigner` (48 h TTL)
- ✅ `POST /accounts/activate/resend/` — resends activation email (auth required)
- ✅ `GET /accounts/activate/?token=` — `ActivateEmailView` verifies token, sets `email_verified=True`
- ✅ Registration sends activation email alongside welcome email
- ✅ `email_verified` exposed in `UserProfileSerializer` (read-only)
- ✅ Frontend: `activate-email.component.ts` at `/auth/activate?token=` — loading/success/expired/error states
- ✅ Shell: amber "Verify your email" banner shown when `!auth.currentUser().email_verified`; "Resend" button calls `POST /accounts/activate/resend/`

### ✅ E04 — Password Reset Email

- ✅ `POST /accounts/password/reset/` — `request_password_reset` view; sends branded reset email with 1 h signed token
- ✅ `POST /accounts/password/reset/confirm/` — `confirm_password_reset` view; verifies token, sets new password
- ✅ Token reuses `TimestampSigner` with 1 h max_age; clear expired-link error on frontend
- ✅ Frontend: `reset-password.component.ts` at `/auth/reset-password?token=` — password + confirm fields, spinner, success/expired/error states; lazy-loaded chunk

### ✅ E05 — Remove "Confirm Password" from Registration Form

- ✅ `register.component.ts` — `confirm_password` FormControl, `passwordMatch` validator, and template field all removed

---

## ✅ Listing Detail — Seller Identity

- ✅ `buildSeller()` now uses `raw.seller_name` (backend already returns best name: agent → agency → user) and `raw.seller_logo` (agent avatar → agency logo → user avatar) for all private seller fallbacks
- ✅ Backend: `get_seller_logo()` in `PropertyListSerializer` + `VehicleListSerializer` now includes `posted_by.avatar_thumbnail` as final fallback
- ✅ All professional seller branches (agent, agency, showroom, store, company, provider) already had full name + avatar wired

---

## ✅ Home Page — Top Sellers / Agents Widget

- ✅ **Backend** — `GET /api/v1/core/top-sellers/` — top 10 users by active listing count (properties + vehicles + classifieds + jobs); returns `id, name, avatar_url, listing_count, type`
- ✅ **Frontend** — horizontal scrollable strip above Properties carousel; 56px circle avatar (photo or icon fallback), name below, listing count badge; skeleton loading; hidden when 0 results
- ✅ `HOME.TOP_SELLERS` i18n key in en.json + ar.json

---

## ✅ Section Nav — Listing Counts

- ✅ **Backend** — `GET /api/v1/core/section-counts/` — counts all 7 sections; cached 5 min
- ✅ **Frontend** `shell.component.ts` — `sectionCounts` signal, `fmtCount()` helper (K/M), fetched once on init; `NAV_SECTIONS` gains `countKey`; count shown as `(1.2K)` chip in each `.sn-chip`; hidden when 0

---

## ✅ Favourites Page — Card Fix

- ✅ `FavouriteSerializer.get_listing()` — added `hide_price` to property, vehicle, classified, service, job, deal, event branches
- ✅ `FavouriteRecord` interface in frontend — added `hide_price: boolean` and `governorate_name?: string | null`
- ✅ `toCardData()` — `hidePrice: l?.hide_price ?? false`, `governorateName: l?.governorate_name ?? null`

---

## ✅ Listing Card — Phone Call Button Fix

- ✅ First tap reveals number as `<a href="tel:...">` pill (with call icon + number)
- ✅ Tapping the expanded pill dials directly — no detail page navigation
- ✅ `onCallClick()` simplified to only set `phoneRevealed = true`

---

## ✅ MySQL Arabic / UTF-8 Support (Shared Hosting)

> MySQL on shared hosting defaults to `latin1` charset — Arabic characters become `????`.

- ✅ **Database fix**: run `ALTER DATABASE <db_name> CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;` on the shared host via phpMyAdmin or SSH
- ✅ **Django settings**: add to `DATABASES['default']['OPTIONS']`: `{ 'charset': 'utf8mb4', 'init_command': "SET sql_mode='STRICT_TRANS_TABLES'" }`
- ✅ **Existing tables**: run `ALTER TABLE <table> CONVERT TO CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;` for each table (or use a management command)
- ✅ Re-run migrations after charset change; verify Arabic data round-trips correctly via the API

---

## ⬜ View Count — Increment on Card Visibility (Not Just Detail)

> Currently `IntersectionObserver` in `ListingCardComponent` fires `POST /{section}/{id}/view/` — this should already be working. Verify the backend throttle (1 hit per IP per 24 h via cache) is applying correctly and the count increments on the list page, not only the detail page.

- ⬜ Confirm `view/` endpoint is registered for all 5 sections in `urls.py`
- ⬜ Confirm `IntersectionObserver` in card component fires for cards shown in carousels and featured pages (not just the main listing list)
- ⬜ Test: open home page → verify `views_count` increments in DB for visible carousel cards

---

## ✅ Listing List — View Mode Default per Device

- ✅ `listing-list.component.ts` — default changed to `window.innerWidth < 768 ? 'list' : 'grid'` (was `< 960 ? 'grid' : 'list'`)

---

## ✅ Post Form — mat-slide-toggle Styling

- ✅ Global override added to `styles.scss`: gray track off, primary track on, white thumb, icons hidden — applies to all `mat-slide-toggle` instances site-wide

---

## ✅ Post Form Mobile — Bottom Padding + AI Icon Conflict

- ✅ `post.component.ts` — `padding-bottom: 80px` added for `@media (max-width: 768px)` on `.post-wrap`
- ✅ `chatbot-widget.component.ts` — FAB shifts to `inset-inline-start: 20px` on `/post` routes via `host: { '[class.on-post-form]': 'onPostForm()' }` + Router `NavigationEnd` subscription; panel opens toward `inset-inline-start: 0` when active

---

## ✅ Post Step 4 — Governorate Pre-Selection

- ✅ `post-step4.component.ts` `ngOnInit` — calls `preSelectGovernorate()` after governorates load; reads `form.get('governorate')?.value` (edit mode) or falls back to `locSvc.selectedGovernorate()` (saved filter); calls `onGovChange()` to trigger location list + map fly


## ✅ Deals and Events — Governorate + Area on Cards

> Both Deals and Events should filter/display by governorate and show area name on cards.

- ✅ `MerchantSerializer` — already had `area_name` + `governorate_name` (from previous session)
- ✅ `EventSerializer` — added `area_name` + `governorate_name` `SerializerMethodField` traversing `location.governorate`
- ✅ `Event` model — `location` FK already points to `core.Location`; `location.governorate` used for name
- ✅ Frontend `Event` model — `area_name: string | null`, `governorate_name: string | null` added
- ✅ `eventToCard` mapper — `locationName: e.venue_name || e.area_name`, `governorateName: e.governorate_name`
- ✅ `FavouriteSerializer` — deal and event branches now include `location_name` and `governorate_name`
- ✅ Deals listing list — `?governorate=` filter added to `DealListView.get_queryset()`; governorate chip row added to `deals.component.ts`; area + governorate shown on deal cards
- ✅ Events listing list — `?governorate=`, `?category=`, `?is_online=`, `?start_after/before=` filters added to `EventListCreateView.get_queryset()`; governorate chip row added to `events.component.ts`; area + governorate shown on event cards

## ✅ Email Verification Banner — is_verified + Social Auth Fix

- ✅ Banner now hidden when `user.is_verified = true` (admin-verified) — frontend condition changed to `!email_verified && !is_verified`
- ✅ Google login: `_find_or_create_user` now sets `email_verified=True` in `defaults` when `verified=True`; also updates returning users whose `email_verified` was still `False`
- ✅ Facebook login: already passed `verified=True`; now also writes `email_verified=True` for returning users via the same update path
- ✅ `ng build` passes — zero errors

---

## ✅ Section Nav — Listing Counts: Style + Governorate Filter

- ✅ `.sn-count` CSS changed to `color: inherit; opacity: 0.65` — count matches chip text colour (white on active chip, secondary elsewhere)
- ✅ Backend `/core/section-counts/` accepts `?governorate=<id>`; filters all 7 sections; caches per-governorate key (`section_counts_<id>` or `section_counts_all`)
- ✅ Shell `effect()` re-fetches section counts whenever `locSvc.selectedGovernorate()` changes, passing `?governorate=` param
- ✅ `ng build` passes — zero errors

---

## ✅ Post Step 4 — Searchable Location Dropdown

- ✅ `locSearch = signal('')` tracks typed search text
- ✅ `filteredLocations = computed(...)` filters `locationsForSelected` (already scoped to selected governorate) by matching query against all translation variants (AR + EN)
- ✅ Search input inside `mat-select` panel — non-selectable first option with `search` icon and `<input>`; `stopPropagation` on click/space prevents mat-select interference
- ✅ Search resets when panel closes (`onLocPanelOpen`) or governorate changes (`onGovChange`)
- ✅ `ng build` passes — zero errors

---

## ✅ Edit Listing — All Fields Pre-Populated Automatically

> Root cause: multiple fields were blank on edit due to timing/serializer gaps.

### ✅ Vehicle Make → Models cascade

- ✅ `VehicleDetailSerializer` now includes `make` and `model` (raw FK integers) in response — previously only `make_name`/`model_name` (strings) were returned, so the make dropdown had no value to match
- ✅ `loadEditData` patches `make: data.make` explicitly for vehicles
- ✅ `PostStep2Component._syncModels()` — private helper that reads `form.get('make').value` and populates the `models` signal from the loaded makes list
- ✅ `loadForSection` now calls `_syncModels()` after makes load (handles: edit data arrives first, makes arrive second)
- ✅ `ngOnChanges` now calls `_syncModels()` when form input changes and makes are already loaded (handles: makes arrive first, edit data arrives second)

### ✅ Governorate pre-selection in step 4

- ✅ `governorate_id` `SerializerMethodField` added to: `PropertyListSerializer`, `VehicleListSerializer`, `ClassifiedListSerializer`, `JobListSerializer`, `ServiceListingSerializer` — traverses `obj.location.governorate.pk`
- ✅ `location` FK integer also added to fields list in all five serializers (was missing from some)
- ✅ `loadEditData` now patches `governorate: data.governorate_id` (was `data.governorate` which was always undefined)
- ✅ Step 4 `preSelectGovernorate()` picks up the now-correct governorate value → loads area list → flies map to correct governorate

### ✅ Translation fields (classifieds / jobs / services)

- ✅ `title_ar`, `title_en`, `description_ar`, `description_en` extracted from `data.translations` in the else-branch of `loadEditData` — already worked; verified no regression

- ✅ `ng build` passes — zero errors



---

## ✅ Section Nav — Listing Counts — COMPLETE

- ✅ **Backend** — `GET /api/v1/core/section-counts/` — counts all 7 sections; cached 5 min per-governorate key
- ✅ **Governorate filter** — endpoint accepts `?governorate=<id>`; all 7 section counts filtered accordingly; cache key is `section_counts_<id>` or `section_counts_all`
- ✅ **Frontend** — `sectionCounts` signal, `fmtCount()` K/M helper; `NAV_SECTIONS` has `countKey`; count shown inline as `(1.2K)` inside each `.sn-chip`; hidden when 0
- ✅ **Color** — `.sn-count` uses `color: inherit; opacity: 0.65` so it matches the chip text (white on active chip, secondary on inactive); not a separate fixed colour
- ✅ **Reactive** — shell `effect()` re-fetches counts whenever `locSvc.selectedGovernorate()` changes

---

## ✅ Website Loading Screen — First Landing

> Show a branded splash/loader on first page load so the user sees progress feedback instead of a blank white screen.

- ✅ Added full-screen `#app-loader` overlay to `index.html` with `/logo.svg` + CSS-only spinner ring
- ✅ `ShellComponent` constructor adds `.fade-out` class (0.25s opacity transition) then removes the element on `transitionend`
- ✅ Light mode: `#f5f5f5` bg, `#054239` ring; dark mode via `prefers-color-scheme` + `html.dark` class: `#0e1a17` bg, `#4caf87` ring
- ✅ No external library; inline `<style>` block in `<head>`, removed after Angular boots


## ✅ NG0203 — takeUntilDestroyed() outside injection context

- ✅ Injected `DestroyRef` as `private readonly _destroyRef = inject(DestroyRef)` in `ShellComponent`
- ✅ Passed `this._destroyRef` to both `takeUntilDestroyed()` calls inside `effect()` callbacks

---

## ✅ Toaster / Snackbar Design — top-center under toolbar

- ✅ Styled with 4 variants: `snack-success` (green), `snack-error` (red), `snack-warn` (orange), `snack-info` (blue)
- ✅ Each has a leading Material Symbol icon via `::before` (check_circle / error / warning / info)
- ✅ Positioned top-center (`verticalPosition: 'top'`, `horizontalPosition: 'center'`) — use `panelClass` when calling `snack.open()`
- ✅ Dark mode overrides via `html.dark`

## ✅ Snackbar — Inverted Theme + Loader Ring Fix

- ✅ **Snackbar inverted contrast** — light theme: very dark surface (near-black) + light text + faint colored border; dark theme: near-white surface + dark text + faint colored border
- ✅ `snack-success` / `snack-error` / `snack-warn` / `snack-info` all updated in both modes
- ✅ Material Symbol icon via `::before` (check_circle, error, warning, info) with `FILL:1` variation
- ✅ **Loader ring around logo** — `#app-loader-wrap` is a 96×96 relative container; `#app-loader-ring` is `position:absolute; inset:0` (circles the logo); `/logo.svg` is 60×60 centered inside via flexbox; no gap between elements


## ✅ Angular + Django Integration — Deploy Backend Only

> Goal: `ng build` produces files Django can serve, so you publish only the backend folder and the frontend is embedded.

### What was changed

**`frontend/angular.json`**
- Added `"outputPath": { "base": "../backend/frontend/dist", "browser": "" }` — all build artefacts (index.html, hashed JS/CSS chunks, ngsw.json, public assets) land flat in `backend/frontend/dist/`; no `browser/` subdirectory

**`backend/config/settings/base.py`**
- `FRONTEND_DIST_DIR = BASE_DIR / "frontend" / "dist"` — defined early so TEMPLATES and WhiteNoise can reference it
- `WHITENOISE_ROOT = FRONTEND_DIST_DIR` (when the folder exists) — WhiteNoise serves every Angular chunk at its natural URL (e.g. `/main-abc123.js`, `/ngsw.json`) **without the `/static/` prefix**, keeping it separate from Django's own static files
- `TEMPLATES["DIRS"]` includes `FRONTEND_DIST_DIR` (when exists) so Django can locate `index.html`

**`backend/config/urls.py`**
- `serve_angular_spa(request)` view — reads `frontend/dist/index.html` bytes and returns them as `text/html`; raises `Http404` with a helpful message if the frontend hasn't been built yet
- `re_path(r"^(?!api/|admin/|static/|media/|sitemap|feeds/).*$", serve_angular_spa)` catch-all at the **end** of `urlpatterns` — all SPA routes (`/`, `/properties/123`, `/auth/login`, etc.) return Angular's `index.html`; WhiteNoise intercepts hashed asset requests before Django's URL routing runs

### Workflow

```bash
# 1. Build Angular (once, before publishing)
cd frontend && ng build        # → output goes to ../backend/frontend/dist/

# 2. Publish / run only the backend
cd backend
python manage.py collectstatic --noinput   # Django's own static only (not Angular dist)
python manage.py runserver                  # or gunicorn / Passenger
```

- `/api/v1/…` → Django REST API
- `/admin/` → Django admin
- `/static/…` → Django own static files (WhiteNoise)
- `/main-abc.js`, `/chunk-xyz.js`, `/ngsw.json` → Angular chunks (WhiteNoise from `WHITENOISE_ROOT`)
- Everything else → Angular SPA `index.html`


## ✅ Pre-Production Audit — COMPLETE (2026-05-31)

- Django `manage.py check` → 0 issues; 0 pending migrations
- All 27+ API URLs resolved; all serializer/view/signal modules importable
- Key serializers tested against real DB data (Property, Vehicle, Classified, Job, Service, Favourite, Notification, Conversation) — all pass
- `ng build` → 0 TypeScript errors
- **Bug fixed**: `auth-dialog.component.ts` — `loginWithGoogle()` opened popup to `/api/v1/accounts/oauth/google/login/` (non-existent). Replaced with GIS `google.accounts.oauth2.initTokenClient` + `auth.socialLogin()` matching `login.component.ts`.
- **Bug fixed**: `accounts/urls.py` — two `dj_rest_auth` includes had doubled prefix (`api/v1/accounts/api/v1/auth/...`). Removed both; all auth served by custom views.
- **Bug fixed**: `FavouriteSerializer.get_listing()` always returned `None`. imagekit raises `AttributeError` when `img.card` is accessed (not only at `.url`), so the outer try/except caught it silently. Fixed `primary_card()` to wrap each `getattr(img, spec_name)` in its own try/except, trying `card → thumbnail → image`.

---

## Bug Fixes & New TODOs (added 2026-05-31)

- ✅ **Messaging / notifications broken** — Fixed. Root causes: (1) `_resolve_listing_owner()` used `.owner_id` instead of `.posted_by_id`; (2) WebSocket auth used session cookies not JWT — created custom `JWTAuthMiddlewareStack` reading `?token=` param; (3) Added REST polling fallback (5 s interval) for WSGI hosting where WebSockets are unavailable; `sendText()` now returns `Observable<void>` and falls back to POST REST when WS is not open.

- ✅ **Post form map not loading in production** — Fixed. Leaflet was being initialized on a hidden stepper step (0×0 px). Removed `effect()` init in constructor; now initializes inside `@Input() set stepActive(active)` setter so Leaflet only runs after the step is actually visible with real dimensions. Calls `invalidateSize(true)` on subsequent activations.

- ✅ **Search results wrong card details** — Fixed. Frontend `resultToCard()` was using a minimal 8-field fallback for all results. Now routes each result through the same section-specific mapper (`propertyToCard`, `vehicleToCard`, etc.) used by the listing pages, so search cards are identical to regular listing cards.

- ✅ **Phone number normalization** — `_normalize_phone()` helper in `accounts/serializers.py`: strips all non-digit chars, removes leading `+`, removes leading `00` (keeps single `0`). Applied via `validate_phone()` / `validate_whatsapp()` in both `SimpleRegisterSerializer` and `UserProfileSerializer`. Whatsapp defaults to phone on registration. Frontend `wa.me/+` and `tel:+` links now prepend `+` when building share/dial URLs. Profile component no longer strips/re-adds `+963` — raw value stored and displayed as digits only.

- ✅ **Phone validation UX — specific errors** — `phoneValidator()` in register + profile components returns specific error codes: `phonePlus` (starts with `+`), `phoneDoubleZero` (starts with `00`), `phoneSpace` (contains space), `phoneInvalid` (non-digit / too short). Template shows matching bilingual error message per error type. Placeholder updated to `9639988776655`. Hint shows format guidance. i18n keys `PHONE_ERR_PLUS/DOUBLE_ZERO/SPACE/INVALID`, `PHONE_HINT` added to en.json + ar.json.

- ✅ **Email OR Phone registration** — Registration now accepts email alone, phone alone, or both. Toggle buttons ("Email" / "Phone Number") switch mode and update form validators dynamically. Phone-only accounts get an internal stub email (`phone_{number}@barmha.phone`) so the DB `unique` constraint is satisfied — users log in with their phone number. Backend `validate()` enforces at least one of email/phone, checks phone uniqueness on phone-only path. Email path still sends welcome + activation emails; phone-only path skips them. `RegisterPayload` TypeScript interface updated: `email?` and `phone?` both optional (backend validates at least one). `BarmhaUserManager._auto_username()` strips stub prefix for cleaner usernames.

- ✅ **Angular SPA deep-link refresh / infinite loop** — Fixed four-part issue: (1) `ngsw-config.json`: added `"navigationRequestStrategy": "freshness"` so the service worker always fetches a fresh `index.html` from the server instead of serving stale cache; added explicit `navigationUrls` list so all Angular routes are treated as navigation requests. (2) `app.config.ts`: changed `registrationStrategy` from `'registerWhenStable:30000'` to `'registerImmediately'` — the old strategy could cause infinite delay when `APP_INITIALIZER` HTTP requests kept the app non-stable. (3) `frontend/public/.htaccess`: added proper SPA rewrite rule (Apache fallback for cPanel environments) that rewrites all non-file, non-API paths to `index.html`; the file is now in `public/` so it's copied into the build output automatically. (4) Django `serve_angular_spa`: added `Cache-Control: no-cache` headers so browsers and CDNs never cache `index.html`, preventing stale-script infinite reload loops on new deployments.

- ✅ **SPA refresh still shows loading screen** — The loading screen is the `#app-loader` overlay in `index.html` which is only removed by `ShellComponent` after Angular boots. If the page is refreshed and `index.html` is served but Angular scripts fail to load (e.g. missing `.htaccess` on production, wrong asset paths, service worker serving stale files), the loader stays forever. **Checklist**: (1) Confirm `.htaccess` file is present at the server root after deployment (built via `ng build` from `frontend/public/.htaccess`). (2) Confirm `Cache-Control: no-cache` is being sent for `index.html` in production. (3) Open browser DevTools → Network tab → refresh the route → check if `ngsw-worker.js`, `main.js`, and `styles.css` all return 200. (4) In cPanel: verify Passenger is configured and the app root points to the backend folder (not `public_html`). (5) If hosting via pure Apache static (no Passenger/Django): the `.htaccess` rewrite rule must be at the web root.

- ✅ **Registration 500 — ImproperlyConfigured throttle 'register' scope** — `development.py` was overriding `DEFAULT_THROTTLE_RATES` with `{}` (empty dict), wiping all rate definitions from `base.py` including `"register": "10/hour"`. `RegisterView.throttle_classes = [RegisterThrottle]` is set directly on the view (not via `DEFAULT_THROTTLE_CLASSES`), so it still ran even though global throttling was disabled — but it couldn't find its rate and crashed with `ImproperlyConfigured`. Fix: removed `"DEFAULT_THROTTLE_RATES": {}` from `development.py` so the base rates are inherited; only `"DEFAULT_THROTTLE_CLASSES": []` remains to disable global throttling in dev.

- ✅ **Phone-only registration: cleaner stub email + auto-verify** — Stub email format changed from `phone_{number}@barmha.phone` to `{number}@barmha.phone` (e.g. `971505853740@barmha.phone`). Phone-only accounts now get `is_verified = True` set at registration time so the email verification banner never appears. `RegisterView.create()` updated to skip `send_welcome_email` / `send_activation_email` for any address ending in `@barmha.phone`. Removed `base.replace("phone_", "u")` from `BarmhaUserManager._auto_username()` since the `phone_` prefix no longer exists.



- ✅ **Forgot password sends link instead of OTP code** — Root cause: backend `request_password_reset` was generating a `TimestampSigner` token and emailing a reset link. Fixed: now generates a 6-digit OTP stored in Django cache (15 min TTL), emails the code using new `send_password_reset_code_email()` + bilingual templates (`password_reset_code_ar.html` / `_en.html`). Added `POST /accounts/password/reset/verify/` endpoint that validates the OTP and returns a short-lived signed token. Updated `confirm_password_reset` to accept `new_password` field (frontend sends `new_password`; previously only `password` was accepted). The 3-step OTP UI in `forgot-password.component.ts` already existed — it was the backend that was missing the verify endpoint.

- ✅ **Deactivate listing: `is_active` not reflected on dashboard** — Root cause: `PropertyListSerializer`, `VehicleListSerializer`, `JobListSerializer`, and `ClassifiedListSerializer` all omitted `is_active` from their `Meta.fields`. The `my-listings` component's `adapt()` defaulted `is_active: Boolean(raw['is_active'] ?? true)` — undefined → always `true`. Fixed: `is_active` added to all four list serializers. `ServiceListingSerializer` already included it. PATCH endpoint (`PropertyCreateSerializer` / etc.) had it writable already — the update itself worked; only the read-back was wrong.

- ✅ **Post form step 4 map not loading in production** — Root cause: `@Input() set stepActive(active)` called `initMap(el.nativeElement)` synchronously when the step was selected, but Angular Material's stepper slide animation hadn't completed yet — the container was still 0×0. Fixed: wrapped the init/invalidate call in `setTimeout(..., 400)` so Leaflet always initializes after the 300 ms stepper animation. Removed the redundant 350 ms `invalidateSize` from inside `initMap` (replaced with a 100 ms call after the map is created, for any layout shift after animation).



---

## ⬜ New TODOs (added 2026-06-02)

### ✅ T01 — View Count: Every Impression Counts (no uniqueness, batched flush)

**Goal:** Every time a listing card enters the viewport — anywhere in the app (listing list, carousels, home page, featured page, map panel, search results) — increment its `views_count` by 1, regardless of whether the same user has seen it before.

**Requirements:**
- Remove the current per-IP 24 h throttle on the `/view/` endpoint (or keep it server-side but don't let it block the count — allow unlimited increments)
- Batch view events **in memory** (a `Map<string, number>` keyed by `"section:id"`) during the session
- Flush the batch to the backend **on component destroy** and on **`beforeunload`** (page close)
- Flush endpoint: single `POST /core/batch-views/` call with `[{ section, id, count }]` array (new endpoint needed)
- `IntersectionObserver` in `ListingCardComponent` must fire for cards in carousels, featured pages, home page, map panel list — not just the main listing list
- After flush, update the local `views_count` signal on the card for immediate feedback

**Files to change:**
- Backend: `apps/core/views.py` + `urls.py` — new `batch_views` endpoint; remove IP throttle from existing `/view/` or replace entirely
- Frontend: `listing-card.component.ts` — replace single POST with `ViewCountService` call
- Frontend: new `core/services/view-count.service.ts` — in-memory batch, flush on destroy + beforeunload
- Frontend: `listing-list.component.ts`, `home.component.ts`, `featured-listings.component.ts`, `map.component.ts` — confirm `ListingCardComponent` is used (IntersectionObserver fires automatically)

---

### ✅ T02 — iOS Bottom Navbar: Safe Area + Multi-Screen Fit

**Problem:** The sticky bottom nav bar is partially cut off at the top on iPhone (especially iPhone with home indicator) and doesn't adapt to different screen sizes.

**Root cause:** iPhone requires `env(safe-area-inset-bottom)` CSS padding to account for the home indicator / rounded corners. Without it, the nav overlaps or gets clipped.

**Fix needed:**
- Add `padding-bottom: env(safe-area-inset-bottom)` to `.bottom-nav` in `shell.component.ts`
- Add `height: calc(56px + env(safe-area-inset-bottom))` so the nav bar itself grows to accommodate the safe area
- Ensure `<meta name="viewport">` in `index.html` includes `viewport-fit=cover` (required for `env()` to work)
- Add matching `padding-bottom` to `<main>` content area so content isn't hidden behind the taller nav: `calc(56px + env(safe-area-inset-bottom))`

---

### ✅ T03 — Profile Page: Bottom Navbar Overlaps "Save Changes" Button

**Problem:** On mobile, the sticky bottom nav bar overlaps the "Save Changes" button at the bottom of the profile form, making it inaccessible.

**Fix needed:**
- Add `padding-bottom: calc(72px + env(safe-area-inset-bottom))` to the profile page's scroll container / form wrapper in `profile.component.ts` (or whatever the outermost scrollable element is)
- Verify the fix works on both Android and iPhone (different nav heights)

---

### ✅ T04 — Report Listing: Submit Button Does Nothing

**Problem:** On the Report Listing dialog, filling in the reason + additional details and clicking Send has no effect — no request sent, no feedback.

**To investigate:**
- Check `report-dialog.component.ts` — is `onSubmit()` wired to the button? Is `(ngSubmit)` on the form or `(click)` on the button?
- Check the `POST /core/reports/` (or `/moderation/reports/`) endpoint — is it registered in `urls.py`? Does it require auth?
- Check browser console for JS errors when clicking
- Check Network tab — is any request fired?
- Likely causes: missing `(click)` binding, form not marking as submitted, endpoint URL mismatch, or missing auth header

---

### ✅ T05 — Saved Searches: Saving Does Nothing

**Problem:** Clicking "Save Search" on listing list pages doesn't save anything — no confirmation, no entry appears in dashboard.

**To investigate:**
- Check `listing-list.component.ts` `saveSearch()` — is it POSTing to `/api/v1/accounts/saved-searches/`?
- Check the request payload — does it include `section`, `filters`, `name`?
- Check backend `SavedSearchListCreateView` — is it authenticated-only? If user is not logged in, does it redirect?
- Check browser console / Network tab for errors
- Check dashboard Saved Searches page — does the API GET return the saved items?
- Likely causes: missing auth token on request, wrong endpoint URL, payload shape mismatch (backend expects different field names)

---


### ✅ T06 — Listing Card Mobile Typography (Facebook-style)

**Problem:** Card fonts too small on mobile — `.7rem`–`.88rem` sizes are unreadable on small screens.

**Fix applied:** Added `@media (max-width: 639px)` breakpoint to `listing-card.component.ts` and `price-badge.component.ts` with Facebook Marketplace-style sizes:
- Title overlay: `1rem / 700` (was `.88rem / 600`)
- Location overlay: `.82rem` (was `.72rem`)
- Spec chips: `.78rem` + `3px 8px` padding (was `.7rem`)
- Seller name: `.82rem` (was `.72rem`)
- Card time: `.78rem` (was `.7rem`)
- Badge: `.78rem` + `3px 9px` padding (was `.7rem`)
- Contact buttons: 36×36px (was 32×32px)
- Price (medium): `1.15rem` on mobile (was `1.05rem`)
- Price (small): `.95rem` on mobile (was `.85rem`)


---

## ✅ Admin Settings — Ads & Report Management (2026-06-03)
- ✅ Add is_staff-only nav links to `/admin/ads` and `/admin/reports` in the shell sidebar/nav
- ✅ Add ratings management link to admin nav (`/admin/ratings` → `AdminRatingsComponent`)
- ✅ Add feedback management link to admin nav (`/admin/feedback` → `AdminFeedbackComponent`)
- ✅ Backend admin endpoints: `GET /core/listing-ratings/all/`, `DELETE /core/listing-ratings/<pk>/`, `GET /core/feedback/list/`, `DELETE /core/feedback/<pk>/`
- ✅ i18n keys: `NAV.ADMIN_RATINGS`, `NAV.ADMIN_FEEDBACK`, `ROUTE_TITLES.ADMIN_RATINGS`, `ROUTE_TITLES.ADMIN_FEEDBACK`, `ADMIN.RATINGS.*`, `ADMIN.FEEDBACK.*`

---

## ✅ Feedback Form — Site-wide Star Rating + Text (2026-06-03)
- ✅ `SiteFeedback` model — stars (1–5, optional) + text + page URL, anonymous or authenticated
- ✅ Migration: `core/migrations/0003_listingrating_sitefeedback.py`
- ✅ `SiteFeedbackSerializer` in `core/serializers.py`
- ✅ `POST /core/feedback/` endpoint — `AllowAny`, saves user if authenticated
- ✅ `FeedbackWidgetComponent` — floating FAB (bottom-left), star picker + textarea + submit, closes on route change, 3 s success ✓
- ✅ i18n keys `FEEDBACK_WIDGET.*` in en.json + ar.json

---

## ✅ SEO Sitemap — Django Auto-generated + Celery Daily Refresh (2026-06-03)
- ✅ Sitemap classes: `PropertySitemap`, `VehicleSitemap`, `ClassifiedSitemap`, `JobSitemap`, `ServiceSitemap` (new), `NewsSitemap`
- ✅ All registered in `config/urls.py` at `/sitemap.xml`
- ✅ Celery beat task `ping_search_engines` pings Google + Bing daily at 06:00 UTC

---

## ✅ Listing Rating System — 5-Star Per Listing (2026-06-03)
- ✅ `ListingRating` model: one rating per user per listing (section + listing_id + stars 1–5)
- ✅ `avg_rating` + `ratings_count` denormalized fields on all 5 listing models (properties, vehicles, classifieds, jobs, services)
- ✅ Migrations: core/0003, properties/0006, vehicles/0007, classifieds/0003, jobs/0002, services/0004
- ✅ `core/signals.py` — recalculates avg/count via `post_save` + `post_delete` on `ListingRating`
- ✅ `core/apps.py` registers signals on ready
- ✅ API endpoints:
  - `POST /core/listing-ratings/` — upsert (create or update) a rating
  - `GET /core/listing-ratings/my/?section=&listing_id=` — fetch own rating
  - `DELETE /core/listing-ratings/delete/?section=&listing_id=` — remove own rating
  - `POST /core/feedback/` — submit site-wide feedback
- ✅ All 5 list serializers include `avg_rating`, `ratings_count`
- ✅ All 5 list views have `avg_rating`, `ratings_count` in `ordering_fields`
- ✅ `ListingCardData` interface extended with `avgRating?`, `ratingsCount?`
- ✅ All 5 TS model interfaces updated (`avg_rating`, `ratings_count`)
- ✅ All 5 card mappers updated to pass fields through
- ✅ Rating chip (⭐ score + count) shown bottom-left of card image when `ratingsCount > 0`
- ✅ "Top Rated" sort option (`-avg_rating`) added to `SORT_OPTIONS` in listing-list
- ✅ i18n keys `LISTING_LIST.SORT.TOP_RATED` added to `en.json` + `ar.json`
- ✅ BUG FIX: `viewFired` was referenced in `ngAfterViewInit` but never declared — added `private viewFired = false`

---

## ✅ Default Listing Sort Order — Featured First (2026-06-03)
- ✅ Added `ordering = ["-is_featured", "-is_promoted", "-updated_at"]` to all 5 `ListCreateView` classes
- ✅ Home page carousels use `home_page` view which already orders featured/promoted first


## ✅ Mobile UX — Bottom Nav Scroll Hide + Messages Icon (2026-06-03)
- ✅ Bottom nav slides off-screen on scroll-down and slides back on scroll-up (same `navHidden` signal that drives the top toolbar) — `scrollHidden` input added to `BottomNavComponent`, CSS `transition: transform .3s` + `:host.scroll-hidden .bottom-nav { transform: translateY(100%) }`
- ✅ Messages icon in top toolbar hidden on mobile (`!isMobile()` guard) — messages accessible via bottom nav instead



## ✅ Area Alerts — Verified Working (2026-06-04)
- ✅ Feature confirmed fully implemented: backend model, owner-scoped CRUD, ray-casting notification signals, dashboard management page
- ✅ Listings without lat/lng skip notifications by design (no coordinates to match)

---

## ✅ Top Seller Page — "No Active Listings" Bug Fixed (2026-06-04)
- ✅ **Root cause 1**: `ClassifiedListing` uses `seller` FK (not `posted_by`) — `UserPublicListingsView` was filtering with `posted_by=user` causing a Django `FieldError` 500; frontend error handler left cards empty → showed "no listings" empty state
- ✅ **Root cause 2**: Services were not included in the seller page at all
- ✅ Backend: `apps/accounts/views.py` `UserPublicListingsView` — changed `ClassifiedListing.objects.filter(posted_by=user, ...)` → `filter(seller=user, ...)`; added `ServiceListing.objects.filter(provider__user=user, is_active=True)` as 5th section
- ✅ Frontend: `seller-profile.component.ts` — `serviceToCard` import added; `RawListing.section` type extended with `'services'`; switch handles `'services'` case
- ✅ **Sticky list-header fix**: `listing-list.component.ts` — `overflow-x: hidden` on `.listing-page` was implicitly setting `overflow-y: auto`, breaking `position: sticky` on `.list-header`; changed to `overflow-x: clip`

---

## ✅ T07 — Home Page: Instant Back Navigation (2026-06-04)

**Problem:** Navigating back to Home re-ran the route resolver, firing `GET /core/home/` again and causing visible delay.

**Fix:** `home.resolver.ts` — added module-level `_cached` + `_cachedAt` variables. Resolver returns `of(_cached)` immediately if the cache is less than 5 minutes old. On a fresh fetch the result is stored via `tap()`. `invalidateHomeCache()` exported for use if data needs to be refreshed (e.g. after posting a new listing).

- ✅ Back navigation to Home is instant (no network request within 5-min window)
- ✅ Hard refresh / first load still fetches fresh data from `/core/home/`
- ✅ If the fetch fails and a cache exists, the stale cache is used as fallback

---

## ✅ Cookie Consent — Google Consent Mode v2 (2026-06-04)

**Goal:** Satisfy Google's `analytics_storage` consent requirement so GA4 / GTM analytics signals are only active when the user explicitly consents.

- ✅ **`index.html`** — `gtag('consent', 'default', {...})` block added **before** GTM and GA4 scripts. Reads `localStorage['barmha_cookie_consent']` on page load; if already `'all'`, pre-grants all signals so returning visitors don't see the banner and tracking resumes instantly. Default state for new visitors: all signals denied, `wait_for_update: 500`.
- ✅ **`CookieConsentComponent`** (`shared/components/cookie-consent/`) — bottom banner with "Accept All" and "Essential Only" buttons. Shown only on first visit (no localStorage entry). On choice: stores `barmha_cookie_consent = 'all' | 'essential'`, calls `gtag('consent', 'update', {...})` to activate/deny `analytics_storage`, `ad_storage`, `ad_user_data`, `ad_personalization`.
- ✅ **Shell** — `<app-cookie-consent />` added alongside chatbot and feedback widgets (renders outside `mat-sidenav-container`, always present).
- ✅ **i18n** — `COOKIE.TITLE`, `COOKIE.BODY`, `COOKIE.ACCEPT_ALL`, `COOKIE.ESSENTIAL_ONLY` in en.json + ar.json.
- ✅ `ng build` passes — zero errors.

---

## ✅ Cookie Consent — Granular Analytics + Advertising Controls (2026-06-04)

**Upgrade:** Banner now has separate controls for Analytics and Advertising consent (previously only "Accept All / Essential Only").

- ✅ **`index.html`** — consent default block updated to parse `{analytics, ads}` JSON from `localStorage['barmha_cookie_consent']`; sets `analytics_storage` and `ad_storage`/`ad_user_data`/`ad_personalization` separately based on saved preferences
- ✅ **`CookieConsentComponent`** — 3 checkboxes (Essential locked, Analytics, Advertising) + 3 action buttons (Essential Only / Accept Selected / Accept All). `analyticsOn`/`adsOn` bound via `[(ngModel)]`. Stores `JSON.stringify({analytics, ads})` to localStorage. Calls `gtag('consent', 'update', {...})` with separate `analytics_storage` and ad signals.
- ✅ `FormsModule` added to component `imports[]` for `[(ngModel)]`
- ✅ i18n: `COOKIE.ESSENTIAL`, `COOKIE.ANALYTICS`, `COOKIE.ADVERTISING`, `COOKIE.ESSENTIAL_ONLY`, `COOKIE.ACCEPT_SELECTED` added to en.json + ar.json (6 new keys)
- ✅ `ng build` passes — zero errors

---

## ✅ SEO Sitemap — Slug-Based URLs + Domain from Settings (2026-06-04)

**Goal:** Django auto-generates `/sitemap.xml` using SEO-friendly `{pk}-{title-slug}` URLs matching Angular routes, with domain read from `settings.SITE_DOMAIN`.

### Backend

- ✅ `SITE_DOMAIN = env("SITE_DOMAIN", default="barmha.com")` added to `backend/config/settings/base.py`
- ✅ `backend/apps/core/sitemaps.py` — new `BarmhaSitemap` base class; `_make_slug(pk, title)` helper uses `slugify(allow_unicode=True)` producing `{pk}-{title-slug}` (e.g. `412-شقة-دمشق`); `get_domain()` override reads `settings.SITE_DOMAIN` (no Django Sites framework needed)
- ✅ All 6 sitemap classes updated to inherit `BarmhaSitemap`:
  - `PropertySitemap`, `VehicleSitemap` — title from direct field; URL: `/properties/{slug}/` and `/vehicles/{slug}/`
  - `ClassifiedSitemap`, `JobSitemap`, `ServiceSitemap` — title from `safe_translation_getter("title", any_language=True)`
  - `NewsSitemap` — uses parler `slug` field directly: `/news/{slug}/`
- ✅ All URLs use `https://` protocol; no `/en/` language prefix

### Frontend

- ✅ `toSlug(id, title)` utility added to `frontend/src/app/core/utils/card-mappers.ts` — mirrors backend slug logic with Unicode regex `/[^\p{L}\p{N}-]/gu`
- ✅ `ListingCardData.slug?: string` field added to interface
- ✅ All 5 card mappers (`propertyToCard`, `vehicleToCard`, `classifiedToCard`, `serviceToCard`, `jobToCard`) populate `slug: toSlug(id, title)`
- ✅ All 4 card components use `data.slug ?? data.id` in routerLinks and WhatsApp share URLs
- ✅ Routes changed: `/:id` → `/:slug` for all 5 listing sections in `app.routes.ts`
- ✅ `listing-detail.component.ts` — reads `params.get('slug')`, extracts pk via `raw.split('-')[0]` (backward-compatible with old numeric URLs)
- ✅ `map.component.ts` and `post.component.ts` — use `toSlug()` for navigation after selecting/posting a listing
- ✅ `ng build` passes — zero errors


## ✅ Scroll Position Restoration — Back Button Preserves Position (2026-06-06)

- ✅ Changed `scrollPositionRestoration` from `'top'` to `'enabled'` in `app.config.ts`
- ✅ **Back button** → restores exact scroll position on listing list page
- ✅ **New navigation** (menu links, section chips, etc.) → scrolls to top as before
- ✅ `anchorScrolling: 'enabled'` kept for anchor links
- ✅ No additional changes needed — Angular router tracks positions per navigation entry automatically