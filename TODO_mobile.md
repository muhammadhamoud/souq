# barmha.com — Mobile Application Plan (Ionic + Angular + Capacitor)

> Legend: ⬜ Pending · 🔄 In Progress · ✅ Done
>
> Target: iOS + Android app sharing the same Angular codebase and services as the web frontend.
> The Django + DRF backend is already complete — zero backend changes required (except FCM wiring).

---

## Why Ionic + Angular + Capacitor for barmha

| Criterion | Flutter | Ionic + Angular + Capacitor |
|---|---|---|
| Language | Dart (new to learn) | TypeScript — already used |
| Code reuse from web | 0% — rewrite everything | ~40% — copy models, services, interceptors |
| Angular signals / RxJS | Not applicable | Works identically |
| `WsChatService`, `AuthService`, etc. | Rewrite in Dart | Copy and use as-is |
| RTL Arabic | Good | Excellent — same browser engine as web |
| Performance for classifieds | Native | WebView — fine for content browsing |
| Map (Leaflet) | Must port to Flutter | Runs identically inside WebView |
| Push notifications (FCM) | firebase_messaging | @capacitor/push-notifications — same FCM |
| Camera / GPS | Plugins | @capacitor/camera, @capacitor/geolocation |
| App Store approval | Yes | Yes (Ionic apps approved daily) |
| Estimated dev time | ~10 weeks | **~6 weeks** |

**Decision: Ionic 8 + Angular 20 (standalone, signals) + Capacitor 6**
Separate mobile project under `mobile/` — core models and services copied from `frontend/src/app/core/`.

---

## What Can Be Copied Directly from the Web Frontend

These files require **zero or minimal changes** — copy them into `mobile/src/app/core/`:

| Web file | Reuse status |
|---|---|
| `core/models/*.ts` — all model interfaces | ✅ Copy as-is |
| `core/services/auth.service.ts` | ✅ Copy as-is (HttpClient same) |
| `core/services/api.service.ts` | ✅ Copy as-is |
| `core/services/ws-chat.service.ts` | ✅ Copy as-is |
| `core/services/notification.service.ts` | ✅ Copy as-is |
| `core/services/post-draft.service.ts` | 🔄 Swap `localStorage` → Capacitor `Preferences` |
| `core/interceptors/auth.interceptor.ts` | ✅ Copy as-is |
| `core/services/auth-events.service.ts` | ✅ Copy as-is |
| `environments/environment.ts` | 🔄 Update API URL |
| `assets/i18n/ar.json` + `en.json` | ✅ Copy as-is |
| `shared/pipes/relative-time.pipe.ts` | ✅ Copy as-is |
| `shared/pipes/currency-format.pipe.ts` | ✅ Copy as-is |

---

## Project Structure

```
barmha/
├── backend/                        ← (existing Django — shared, no changes)
├── frontend/                       ← (existing Angular web)
└── mobile/                         ← NEW Ionic Angular project
    ├── android/                    ← Capacitor Android project (auto-generated)
    ├── ios/                        ← Capacitor iOS project (auto-generated)
    ├── capacitor.config.ts
    ├── ionic.config.json
    ├── package.json
    ├── angular.json
    ├── src/
    │   ├── main.ts
    │   ├── app/
    │   │   ├── app.component.ts    ← IonApp root, StatusBar, SplashScreen setup
    │   │   ├── app.routes.ts       ← Ionic lazy routes + tab structure
    │   │   ├── core/               ← COPIED from web frontend (see table above)
    │   │   │   ├── models/
    │   │   │   ├── services/
    │   │   │   ├── interceptors/
    │   │   │   └── guards/
    │   │   ├── features/
    │   │   │   ├── auth/
    │   │   │   │   ├── login/
    │   │   │   │   ├── register/
    │   │   │   │   └── forgot-password/
    │   │   │   ├── tabs/           ← IonTabs shell (bottom nav)
    │   │   │   ├── home/
    │   │   │   ├── listings/
    │   │   │   │   ├── list/
    │   │   │   │   ├── detail/
    │   │   │   │   └── filter/     ← IonModal filter sheet
    │   │   │   ├── map/
    │   │   │   ├── post/
    │   │   │   │   ├── step1-category/
    │   │   │   │   ├── step2-details/
    │   │   │   │   ├── step3-images/
    │   │   │   │   ├── step4-location/
    │   │   │   │   └── step5-preview/
    │   │   │   ├── messages/
    │   │   │   │   ├── list/
    │   │   │   │   └── chat/
    │   │   │   ├── notifications/
    │   │   │   ├── search/
    │   │   │   ├── profile/
    │   │   │   ├── dashboard/
    │   │   │   │   ├── my-listings/
    │   │   │   │   ├── favourites/
    │   │   │   │   ├── saved-searches/
    │   │   │   │   └── applications/
    │   │   │   ├── deals/
    │   │   │   ├── news/
    │   │   │   └── events/
    │   │   └── shared/
    │   │       ├── components/
    │   │       │   ├── listing-card/     ← Ionic version of ListingCardComponent
    │   │       │   ├── price-badge/      ← Copy from web
    │   │       │   ├── image-slider/     ← Swiper (same as web)
    │   │       │   └── skeleton-card/    ← ion-skeleton-text loading state
    │   │       └── pipes/               ← Copied from web
    │   ├── assets/
    │   │   ├── i18n/                    ← Copied ar.json + en.json from web
    │   │   ├── icon/                    ← App icons
    │   │   └── fonts/                   ← Cairo + Inter
    │   ├── theme/
    │   │   └── variables.css            ← Ionic CSS variables (barmha brand colors)
    │   ├── global.scss
    │   └── index.html
    └── resources/                       ← Icon + splash source for Capacitor
        ├── icon.png                     ← 1024×1024
        └── splash.png                   ← 2732×2732
```

---

## Capacitor Plugins (package.json)

```json
{
  "dependencies": {
    "@ionic/angular": "^8.0.0",
    "@ionic/angular-toolkit": "^11.0.0",
    "@capacitor/core": "^6.0.0",
    "@capacitor/android": "^6.0.0",
    "@capacitor/ios": "^6.0.0",
    "@capacitor/app": "^6.0.0",
    "@capacitor/camera": "^6.0.0",
    "@capacitor/geolocation": "^6.0.0",
    "@capacitor/push-notifications": "^6.0.0",
    "@capacitor/preferences": "^6.0.0",
    "@capacitor/share": "^6.0.0",
    "@capacitor/network": "^6.0.0",
    "@capacitor/status-bar": "^6.0.0",
    "@capacitor/splash-screen": "^6.0.0",
    "@capacitor/haptics": "^6.0.0",
    "@capacitor/browser": "^6.0.0",
    "@capacitor/keyboard": "^6.0.0",
    "@capacitor-community/fcm": "^3.0.0",
    "leaflet": "^1.9.4",
    "@types/leaflet": "^1.9.0",
    "@ngx-translate/core": "^15.0.0",
    "@ngx-translate/http-loader": "^8.0.0",
    "swiper": "^11.0.0"
  }
}
```

---

## M01 — Project Scaffold & Core Infrastructure ⬜

- ⬜ `ionic start barmha-mobile tabs --type=angular --standalone` (inside `mobile/`)
- ⬜ Install all Capacitor plugins (`npm install` list above)
- ⬜ `npx cap add android && npx cap add ios`
- ⬜ Configure `capacitor.config.ts`: `appId: "com.barmha.app"`, `appName: "بـرمـها"`, `webDir: "www"`
- ⬜ Set up `angular.json` build configurations: `development` / `production` (different `environment.ts`)
- ⬜ Configure `environment.development.ts` and `environment.production.ts` with correct API base URLs
- ⬜ Set up `@ngx-translate` with `ar.json` / `en.json` (copy from web frontend `assets/i18n/`)
- ⬜ Apply barmha brand colors to `src/theme/variables.css` (copy CSS custom properties from web)
- ⬜ Set RTL as default in `index.html`: `<html lang="ar" dir="rtl">`; `IonApp` respects this
- ⬜ Register `HTTP_INTERCEPTORS` with the copied `authInterceptor` (same as web)
- ⬜ Add `IonRouterOutlet` in `app.component.ts`; set up `SplashScreen` and `StatusBar` on init
- ⬜ Configure `@capacitor/status-bar`: dark background, white icons
- ⬜ Import Cairo font (Google Fonts or local `assets/fonts/`)
- ⬜ Replace `PostDraftService.save()` / `.clear()` to use `@capacitor/preferences` instead of `localStorage` (everything else in the service stays the same)
- ⬜ Copy `core/interceptors/`, `core/guards/`, `core/services/`, `core/models/` from web
- ⬜ Generate app icon + splash screen: place 1024×1024 `icon.png` and 2732×2732 `splash.png` in `resources/`; run `npx @capacitor/assets generate`

---

## M02 — Authentication ⬜

> `AuthService`, `AuthEventsService`, and `authInterceptor` copied from web — no changes needed.

### Screens
- ⬜ **Onboarding** (`/onboarding`) — `IonSlides` / Swiper with 3 intro slides; shown once (Preferences flag); "Skip" + "Get Started" buttons
- ⬜ **Login** (`/login`) — `IonInput` email + password; Google button (Capacitor Browser OAuth popup → POST `/accounts/social/google/`); Apple Sign-In button (iOS only via `@capacitor/sign-in-with-apple`); "Forgot Password" link
- ⬜ **Register** (`/register`) — username, email, phone (+963 prefix), password, user type selector
- ⬜ **Forgot Password** (`/forgot-password`) — 3-step flow identical to web component (email → OTP → new password); can copy component logic directly, replace Angular Material with Ionic components
- ⬜ **Change Password** — inside settings page

### Logic
- ⬜ Store access + refresh tokens in `@capacitor/preferences` (not `localStorage`) for security
- ⬜ Route guard: `AuthGuard` copied from web; `redirect` unauthenticated users to `/login`
- ⬜ `@capacitor/app` `backButton` listener: on login/register screens, `App.exitApp()` instead of going back

---

## M03 — Tab Shell & Navigation ⬜

- ⬜ Bottom tab bar with 5 tabs using `IonTabs`:
  ```
  [ Home 🏠 ]  [ Browse 🔍 ]  [ + Post ]  [ Messages 💬 ]  [ Profile 👤 ]
  ```
- ⬜ "Post" tab button is oversized centre button (like Instagram); tapping navigates to `/post/step1` (auth-gated)
- ⬜ Messages tab shows unread count badge (from `WsChatService.unreadCount` signal — copied as-is)
- ⬜ Profile tab shows avatar thumbnail when logged in
- ⬜ `IonRouterOutlet` per tab so each tab maintains its own navigation stack (standard Ionic pattern)
- ⬜ Back button behavior: `@capacitor/app` `backButton` listener pops Ionic nav stack; exits app if at root

---

## M04 — Home Feed ⬜

### Screen: `/tabs/home`
- ⬜ `IonRefresher` (pull-to-refresh) at top
- ⬜ Full-width search bar (`IonSearchbar`) → tapping navigates to `/search`
- ⬜ Section category chips row (`IonChip` × 5: Properties · Vehicles · Classifieds · Jobs · Services)
- ⬜ "Latest Properties" — `IonSlides` horizontal carousel (5 cards) + "See all" link
- ⬜ "Latest Vehicles" — same pattern
- ⬜ Ad banner slot (`home_top`) — fetched from `/ads/placements/home_top/active/`; auto-rotate every 8 s
- ⬜ "Deals of the Day" — horizontal scroll strip (DealCard × 5) + "See all"
- ⬜ "Latest News" — horizontal scroll strip (NewsCard × 5) + "See all"
- ⬜ "Latest Events" — EventCard × 3 + "See all"
- ⬜ Governorate quick-filter grid (14 `IonButton` tiles in 4-col grid)
- ⬜ Skeleton loading state (`ion-skeleton-text`) for each section while fetching

---

## M05 — Listing Browse & Filter ⬜

### Screen: `/tabs/browse/:section`
- ⬜ `IonToolbar` with section title + filter icon button + map toggle button
- ⬜ **Grid view** (default): 2-column `IonGrid` of `ListingCardComponent` (Ionic version)
- ⬜ **List view**: single-column full-width cards
- ⬜ **Map view**: toggle → shows Leaflet map full-screen (same Leaflet code as web step4; already runs in WebView)
- ⬜ `IonInfiniteScroll` at bottom for pagination (replaces Angular CDK virtual scroll)
- ⬜ `IonRefresher` for pull-to-refresh
- ⬜ Skeleton card grid while first page loads

### Filter Bottom Sheet
- ⬜ Tap filter icon → `IonModal` slides up from bottom (breakpoints: 0, 0.5, 0.9)
- ⬜ Inside modal: section-specific filter fields (same logic as web `listing-filter.component`)
- ⬜ `IonRange` for price + area range sliders
- ⬜ `IonSelect` for governorate / location pickers
- ⬜ `IonToggle` for boolean filters (furnished, remote, etc.)
- ⬜ "Apply" (`IonButton`) + "Reset" (`IonButton` clear) at bottom
- ⬜ Active filter count badge on the filter icon button

### ListingCard Component (Ionic version)
- ⬜ `IonCard` with `IonCardContent`
- ⬜ `IonImg` for cover image (lazy loading built-in)
- ⬜ Favourite heart button (top-right overlay) — copy toggle logic from web `FavouriteService`
- ⬜ Price badge — copy `PriceBadgeComponent` from web (CSS-only, no Material dependency)
- ⬜ WhatsApp + Call icon buttons in card footer — same logic as web (`url_launcher` equivalent: `window.open('tel:...')` / `window.open('https://wa.me/...')`)

---

## M06 — Listing Detail ⬜

### Screen: `/:section/:id`
- ⬜ `IonHeader` with back button + share button (`@capacitor/share`) + favourite heart
- ⬜ **Image slider**: Swiper (`ion-slides` / Swiper.js — same package as web) with dot indicators; tap → full-screen lightbox (`IonModal` with pinch-to-zoom via CSS `touch-action`)
- ⬜ Title, price badge (copy from web), age
- ⬜ Specs chips row (scrollable `IonChip` list)
- ⬜ Description with "Show more / Show less" toggle
- ⬜ **Seller card**: avatar, name, rating stars, WhatsApp + Call + "Send Message" buttons
  - WhatsApp: `window.open('https://wa.me/...')` — Capacitor deep-links into WhatsApp natively
  - Call: `window.open('tel:...')` — triggers native phone dialer
  - Message: → navigate to `/messages` chat (creates conversation if needed)
- ⬜ **Map snippet**: small Leaflet map showing pin at listing lat/lng; tap → opens Maps app via `window.open('maps:...')`
- ⬜ Similar listings horizontal strip at bottom
- ⬜ **Sticky bottom bar** (mobile CTA): Call + WhatsApp + Message buttons — same pattern as web mobile bar

---

## M07 — Map View ⬜

### Screen: `/tabs/browse/map`
- ⬜ Full-screen Leaflet map (same `initMap()` code as web `post-step4.component.ts`, adapted for browse)
- ⬜ Fetch listings with lat/lng in current map bounds: `GET /properties/?lat_min=…&lat_max=…&lng_min=…&lng_max=…`
- ⬜ Price-pill markers (copy `createMarkerIcon()` from web)
- ⬜ Leaflet MarkerCluster for zoom-out clustering
- ⬜ Tap marker → `IonPopover` mini card (image + title + price); tap card → detail screen
- ⬜ "Search this area" `IonButton` appears on map drag (same as web map page)
- ⬜ "My Location" FAB: `@capacitor/geolocation` → request permission → `map.setView()`
- ⬜ Governorate filter chips at top (scrollable `IonChip` row)
- ⬜ Map view toggle button in Browse screen switches grid ↔ map

---

## M08 — Post a Listing ⬜

> Multi-step wizard. Form logic and `PostDraftService` copied from web; Ionic replaces Angular Material.

### Screens
- ⬜ **Step 1 — Section & Category** (`/post/step1`)
  - `IonGrid` of 5 section tiles (`IonCard` with icon + label)
  - Sub-type `IonChip` row for Properties / Vehicles / Jobs
  - "Next" `IonButton`; "Back" navigates to tabs
- ⬜ **Step 2 — Details** (`/post/step2`)
  - Section-specific fields using `IonInput`, `IonSelect`, `IonTextarea`, `IonToggle`, `IonRange`
  - Same form group structure as web `buildStep2Form()`
  - `IonAccordion` to collapse optional spec fields
- ⬜ **Step 3 — Images** (`/post/step3`)
  - `IonGrid` 3-col image grid with add/remove
  - `@capacitor/camera` for camera capture OR gallery pick
  - Compress to WebP using `Canvas.toBlob('image/webp', 0.82)` in browser context (same as web `_compressImage()`) — Capacitor WebView supports this
  - Drag-to-reorder via `@ionic/angular` `IonReorderGroup`
  - "Primary" star tap sets first image
  - Max 5 MB / image warning
- ⬜ **Step 4 — Location** (`/post/step4`)
  - Same Leaflet map code as web `post-step4.component.ts` — copy directly
  - "Use my location" button: `@capacitor/geolocation` → request permission → set pin
  - Governorate + Area `IonSelect` dropdowns below map
- ⬜ **Step 5 — Preview & Publish** (`/post/step5`)
  - Summary card, first image preview, specs chips
  - `IonProgressBar` during upload
  - Submit → POST to backend → success → `IonToast` + navigate to new listing detail

### Draft Logic
- ⬜ `PostDraftService` modified: `save()` calls `Preferences.set()`, `clear()` calls `Preferences.remove()`, `_read()` calls `Preferences.get()`
- ⬜ Draft cleared on successful submit (already wired in `submit()`)
- ⬜ On app open: if draft exists → `IonAlert` "لديك مسودة غير مكتملة — هل تريد متابعتها؟"

---

## M09 — My Dashboard ⬜

### Screens (accessible from Profile tab → Dashboard)
- ⬜ **My Listings** (`/dashboard/listings`)
  - `IonSegment` tabs: All / Active / Inactive / Sold
  - `IonList` with `IonItemSliding`: swipe right → Activate/Deactivate; swipe left → Edit / Delete
  - Each row: `IonThumbnail`, title, status badge (`IonBadge`), view count
  - `IonToggle` for active state; confirmation `IonAlert` for delete
- ⬜ **My Favourites** (`/dashboard/favourites`)
  - 2-col `IonGrid` of ListingCard; `IonItemSliding` swipe-left to remove
- ⬜ **Saved Searches** (`/dashboard/saved-searches`)
  - `IonList`; tap to run (navigate to browse with saved filters); rename inline; notify `IonToggle`; delete with confirm
- ⬜ **My Applications** (`/dashboard/applications`) — job applications with status badge
- ⬜ **Payment History** (`/dashboard/payments`) — Stripe receipts list

---

## M10 — Messaging ⬜

> `WsChatService` copied as-is — WebSocket, polling, read receipt, unread count all work identically.

### Screen: Conversations List (`/tabs/messages`)
- ⬜ `IonList` of conversations: avatar, other user name, last message preview, timestamp, unread `IonBadge`
- ⬜ `IonRefresher` to reload conversations
- ⬜ Swipe-left → Archive (future) / Delete (future)

### Screen: Chat (`/messages/:id`)
- ⬜ `IonContent` with custom message bubbles (copy HTML + CSS from web `chat.component.ts`)
- ⬜ Sent bubbles right / received bubbles left (same LTR layout trick as web)
- ⬜ Date separators, typing indicator (copy exactly from web)
- ⬜ Read receipt ✓ / ✓✓ grey / ✓✓ blue (copy exactly from web)
- ⬜ `IonFooter` with `IonToolbar`: image attach button + `IonInput` text + send button
- ⬜ Image attach: `@capacitor/camera` → compress → `FormData` upload (same as web `_compressImage()`)
- ⬜ Tap image in bubble → `IonModal` lightbox
- ⬜ On enter: call `POST /conversations/{id}/read/` + update local signal + refresh unread count (copy `_bulkMarkRead()` from web)
- ⬜ Keyboard open: `@capacitor/keyboard` listener → scroll to bottom

---

## M11 — Push Notifications ⬜

- ⬜ Initialize `PushNotifications` on app start (after login)
- ⬜ Request permission: `PushNotifications.requestPermissions()` → if granted, call `.register()`
- ⬜ On registration: POST FCM token to `POST /accounts/fcm/register/` (backend `FCMDevice` model already exists)
- ⬜ On logout: DELETE token via `DELETE /accounts/fcm/unregister/`
- ⬜ `PushNotifications.addListener('pushNotificationReceived')` (foreground): show `IonToast` with notification title + action button
- ⬜ `PushNotifications.addListener('pushNotificationActionPerformed')` (background/killed): parse `data` payload → deep-link to `/messages/:id` or `/:section/:id` or `/notifications`
- ⬜ **Notification Centre** (`/notifications`): `IonList` of in-app notifications from `/core/notifications/`; unread count badge on bell icon; mark all read via `NotificationService` (copied from web)

### Notification deep-link payload convention (backend side)
```json
{ "type": "message",  "conversation_id": 42 }   → /messages/42
{ "type": "listing",  "section": "properties", "listing_id": 99 } → /properties/99
{ "type": "generic" }                             → /notifications
```

---

## M12 — Search ⬜

### Screen: `/search`
- ⬜ `IonSearchbar` autofocused on enter
- ⬜ Recent searches stored in `@capacitor/preferences`; shown as `IonChip` list below bar
- ⬜ Autocomplete suggestions: `GET /core/search/?suggest=1&q=…` → `IonList` dropdown while typing (debounce 300 ms)
- ⬜ Results grouped by section; each section: label + 2-col grid of ListingCard; "See all →" link
- ⬜ Section filter `IonSegment` chips at top
- ⬜ Empty state illustration + "لا توجد نتائج" message

---

## M13 — Profile & Settings ⬜

### Screen: Profile Tab (`/tabs/profile`)
- ⬜ Avatar (tap → `IonActionSheet`: Take Photo / Choose from Library → crop with `IonModal` canvas crop → upload to `PATCH /accounts/profile/`)
- ⬜ Name, email (read-only), phone, WhatsApp, bio — `IonInput` fields
- ⬜ "Save" `IonButton` → `PATCH /accounts/profile/`
- ⬜ Links to: My Listings, Favourites, Saved Searches, Subscription, Payment History, Settings
- ⬜ "Logout" at bottom → `IonAlert` confirm → `POST /accounts/logout/` → clear tokens → navigate to `/login`

### Screen: Settings (`/settings`)
- ⬜ **Language**: `IonSegment` AR / EN → switches `@ngx-translate` locale + `document.dir`; persisted in `@capacitor/preferences`
- ⬜ **Dark Mode**: `IonToggle` → toggles `prefers-color-scheme` / Ionic dark class; persisted
- ⬜ **Notifications**: `IonToggle` per type (messages, saved searches, listing updates)
- ⬜ **About**: app version, terms of service link, privacy policy link
- ⬜ **Contact Support**: `IonButton` → `POST /core/contact/`

---

## M14 — Deals, News & Events ⬜

- ⬜ **Deals** (`/deals`): `IonList` of DealCard (image, merchant, discount %, expiry countdown); detail page with "Get Coupon" → `IonAlert` showing code
- ⬜ **News** (`/news`): `IonList` of NewsCard (image, headline, date); detail page renders article HTML in `IonContent` (sanitized `innerHTML`)
- ⬜ **Events** (`/events`): list + map toggle; EventCard with date badge; detail page with "Add to Calendar" (`@capacitor/calendar` or URL scheme)
- ⬜ All three accessible from Home "See all" links and via bottom sheet/drawer from Home tab

---

## M15 — Offline & Performance ⬜

- ⬜ **Network detection**: `@capacitor/network` → `IonToast` banner "لا يوجد اتصال بالإنترنت" when offline; hides when back online
- ⬜ **Image lazy loading**: `IonImg` handles this natively — images outside viewport are not loaded
- ⬜ **API response caching**: choices, governorates, makes stored in `@capacitor/preferences` with 1-hour TTL (same logic as web `cache_page`)
- ⬜ **Optimistic UI**: favourite toggle and read receipts update locally before API response (copy from web)
- ⬜ **Virtual scroll**: `IonVirtualScroll` (or `@angular/cdk/scrolling`) for long listing lists — only renders visible items
- ⬜ **Lazy loading routes**: all feature modules loaded on demand via Angular `loadComponent()` (same pattern as web)

---

## M16 — Build, Signing & App Store ⬜

### Android
- ⬜ `ionic build --prod && npx cap sync android`
- ⬜ Generate keystore: `keytool -genkey -v -keystore barmha.keystore …`
- ⬜ Configure `android/app/build.gradle` with signing config
- ⬜ `npx cap build android` → AAB for Play Store, APK for direct install
- ⬜ App metadata: package `com.barmha.app`, minSdk 26, targetSdk 35
- ⬜ Play Console: internal track → closed testing → production
- ⬜ Configure `/.well-known/assetlinks.json` on the server for Android App Links (deep links)

### iOS
- ⬜ `ionic build --prod && npx cap sync ios`
- ⬜ Open `ios/App/App.xcworkspace` in Xcode
- ⬜ Set Bundle ID `com.barmha.app`, signing team, push notification capability
- ⬜ `NSCameraUsageDescription`, `NSLocationWhenInUseUsageDescription`, `NSPhotoLibraryUsageDescription` in `Info.plist`
- ⬜ Archive → upload to App Store Connect → TestFlight → App Review
- ⬜ Configure `/.well-known/apple-app-site-association` on the server for Universal Links

### CI/CD (GitHub Actions)
- ⬜ On push to `main`: `npm ci && ionic build --prod && ionic cap build android --no-open` → upload APK artifact
- ⬜ On release tag: build signed AAB + IPA → upload to Play Console internal track + TestFlight

---

## Backend Additions Required

> The Django backend is complete. Only these small additions are needed:

- ⬜ **Verify FCM endpoints exist** — `POST /accounts/fcm/register/` and `DELETE /accounts/fcm/unregister/` in `core/urls.py` (models + tasks already written)
- ⬜ **`/.well-known/assetlinks.json`** — serve from Django for Android App Links
- ⬜ **`/.well-known/apple-app-site-association`** — serve from Django for iOS Universal Links
- ⬜ **App version endpoint** — `GET /core/app-version/` returns `{ min_version, latest_version }` so old app versions can show a force-upgrade prompt
- ⬜ **Push notification payload** — ensure FCM notifications sent by backend include `data` object with `type`, `conversation_id` / `listing_id` / `section` keys (for deep-link routing in app)

---

## Screen Inventory (40 screens)

| # | Screen | Route | Copied from web |
|---|---|---|---|
| 1 | Onboarding | `/onboarding` | No |
| 2 | Login | `/login` | Partial |
| 3 | Register | `/register` | Partial |
| 4 | Forgot Password | `/forgot-password` | Yes — copy logic |
| 5 | Tab Shell | `/tabs` | No |
| 6 | Home Feed | `/tabs/home` | Partial |
| 7 | Browse / Listing List | `/tabs/browse/:section` | Partial |
| 8 | Filter Modal | (IonModal) | Yes — copy filter logic |
| 9 | Map View | `/tabs/browse/map` | Yes — copy Leaflet code |
| 10 | Listing Detail | `/:section/:id` | Partial |
| 11 | Search | `/search` | Yes — copy service logic |
| 12 | Post Step 1 | `/post/step1` | Yes — copy form logic |
| 13 | Post Step 2 | `/post/step2` | Yes — copy form logic |
| 14 | Post Step 3 | `/post/step3` | Partial |
| 15 | Post Step 4 | `/post/step4` | Yes — copy Leaflet code |
| 16 | Post Step 5 | `/post/step5` | Yes — copy submit logic |
| 17 | Edit Listing | `/post/:section/:id/edit` | Yes — copy loadEditData() |
| 18 | Conversations List | `/tabs/messages` | Partial |
| 19 | Chat Screen | `/messages/:id` | Yes — copy bubble HTML/CSS |
| 20 | Notifications | `/notifications` | Yes — copy service |
| 21 | Profile | `/tabs/profile` | Partial |
| 22 | Edit Profile | `/profile/edit` | Partial |
| 23 | Change Password | `/profile/password` | Yes |
| 24 | Settings | `/settings` | No |
| 25 | My Listings | `/dashboard/listings` | Partial |
| 26 | My Favourites | `/dashboard/favourites` | Partial |
| 27 | Saved Searches | `/dashboard/saved-searches` | Yes — copy logic |
| 28 | My Applications | `/dashboard/applications` | No |
| 29 | Payment History | `/dashboard/payments` | Yes |
| 30 | Subscription | `/dashboard/subscription` | No |
| 31 | Deals List | `/deals` | No |
| 32 | Deal Detail | `/deals/:id` | No |
| 33 | News List | `/news` | No |
| 34 | News Article | `/news/:slug` | No |
| 35 | Events List | `/events` | No |
| 36 | Event Detail | `/events/:id` | No |
| 37 | Public Seller Profile | `/users/:id` | Partial |
| 38 | Agency Profile | `/agencies/:id` | No |
| 39 | About / Support | `/about` | No |
| 40 | Force Update | (IonAlert, app launch) | No |

---

## Estimated Timeline

| Milestone | Effort | Notes |
|---|---|---|
| M01 Scaffold & Core | 3 days | Copy web services — fast start |
| M02 Auth | 3 days | Logic reused from web |
| M03 Tab Shell & Nav | 1 day | |
| M04 Home Feed | 2 days | |
| M05 Browse & Filter | 4 days | Filter sheet is the bulk |
| M06 Listing Detail | 3 days | |
| M07 Map View | 2 days | Leaflet code copied |
| M08 Post Wizard | 5 days | Heaviest screen; camera + Leaflet |
| M09 Dashboard | 3 days | |
| M10 Messaging | 3 days | WsChatService copied; UI is the work |
| M11 Push Notifications | 2 days | |
| M12 Search | 1 day | |
| M13 Profile & Settings | 2 days | |
| M14 Deals / News / Events | 2 days | |
| M15 Offline & Performance | 2 days | |
| M16 Build & App Store | 3 days | |
| **Total** | **~41 days (~6 weeks)** | vs 10 weeks for Flutter |
