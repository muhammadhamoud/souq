# Milestone 8 — Messaging, Reviews & Moderation

**Depends on:** M02, M03  
**Goal:** Real-time WebSocket chat between users, reviews & ratings system, and the full moderation stack — reports, spam detection, and IP/user blocking.

---

## Part A — Messaging & Chat (`apps/messaging/`)

### Models

- [ ] `Conversation` — M2M to User (participants); listing_type + listing_id (generic FK); last_message, last_message_at; ordering: `-last_message_at`
- [ ] `Message` — FK to Conversation, FK to User (sender); body, image (optional); is_read; is_deleted_by_sender, is_deleted_by_receiver; ordering: `created_at`

### REST Endpoints (`apps/messaging/urls.py`)

- [ ] `GET /api/v1/messaging/conversations/` — authenticated user's thread list
- [ ] `POST /api/v1/messaging/conversations/start/` — get-or-create conversation for a listing
- [ ] `GET /api/v1/messaging/conversations/<pk>/`
- [ ] `GET /api/v1/messaging/conversations/<pk>/messages/`
- [ ] `POST /api/v1/messaging/conversations/<pk>/read/` — marks all messages as read
- [ ] `GET /api/v1/messaging/unread-count/`

### WebSocket Consumer (`apps/messaging/consumers.py`)

- [ ] `ChatConsumer` (AsyncWebsocketConsumer)
  - `connect()` — verify user is a participant; join channel group `chat_<id>`
  - `disconnect()` — leave group
  - `receive()` — save message, broadcast to group via `group_send`
  - `chat_message()` — send JSON to WebSocket client
  - `is_participant()` — DB check (async)
  - `save_message()` — creates Message, updates Conversation.last_message + last_message_at (async)

### Routing

- [ ] `config/routing.py` — `ws/chat/<conversation_id>/` → `ChatConsumer`
- [ ] `config/asgi.py` — `ProtocolTypeRouter` with `AuthMiddlewareStack` for WebSocket

### Channel Layer

```python
# config/settings/base.py
CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {"hosts": [env("REDIS_URL")]},
    }
}
```

---

## Part B — Reviews & Ratings (`apps/reviews/`)

### Models

- [ ] `Review`
  - FK to User (reviewer)
  - subject_type: agent / agency / provider / merchant / freelancer / company
  - subject_id (PositiveIntegerField — generic FK pattern)
  - rating (1–5, validated)
  - title, body, is_verified, is_approved
  - unique on (reviewer, subject_type, subject_id)
  - DB index on (subject_type, subject_id)

### Celery Task (`apps/reviews/tasks.py`)

- [ ] `update_avg_rating(subject_type, subject_id)` — recalculates and persists `avg_rating` + `review_count` on the target profile model (uses `model_map` to resolve correct model)

### URLs (`apps/reviews/urls.py`)

- [ ] `GET|POST /api/v1/reviews/`
- [ ] `GET|PUT|DELETE /api/v1/reviews/<pk>/`
- [ ] `GET /api/v1/reviews/subject/<type>/<id>/` — all reviews for a given profile

### Post-save Signal

- [ ] On `Review.save()` / `Review.delete()` → trigger `update_avg_rating.delay(subject_type, subject_id)`

---

## Part C — Moderation (`apps/moderation/`)

### Models

- [ ] `Report` — reporter (FK User nullable), content_type + object_id (generic), reason (spam/fake/inappropriate/scam/wrong_category/other), description, status (pending/reviewed/action_taken/dismissed), reviewed_by, reviewed_at, ip_address; index on (status, content_type)
- [ ] `SpamPattern` — pattern, pattern_type (keyword/regex/phone/url), action (flag/block), is_active
- [ ] `SpamLog` — FK to SpamPattern, content_type, object_id, matched_text, ip_address, FK to User (nullable)
- [ ] `BlockedIP` — ip_address (unique), reason, note, blocked_by, is_permanent, expires_at; `is_active()` method
- [ ] `BlockedUser` — OneToOne to User, reason, note, blocked_by, is_permanent, expires_at
- [ ] `UserBlock` — blocker + blocked (FK User pair); unique on (blocker, blocked)

### IP Blocking Middleware (`apps/moderation/middleware.py`)

- [ ] `IPBlockMiddleware` — first in `MIDDLEWARE` list; extracts real IP from `X-Forwarded-For`; returns 403 JSON if IP is blocked

### Spam Detection Service (`apps/moderation/services.py`)

- [ ] `check_spam(text, user, ip, content_type, object_id)` — loads active SpamPatterns, runs keyword/regex match, creates SpamLog, returns action (flag/block/ok)
- [ ] Called from listing create/update views before saving

### URLs (`apps/moderation/urls.py`)

- [ ] `POST /api/v1/moderation/reports/` — authenticated users can file a report
- [ ] `GET /api/v1/moderation/reports/` — admin only
- [ ] `PATCH /api/v1/moderation/reports/<pk>/` — admin updates status
- [ ] `POST /api/v1/moderation/block-user/<id>/` — admin blocks a user
- [ ] `POST /api/v1/moderation/block-ip/` — admin blocks an IP
- [ ] `POST /api/v1/moderation/user-block/<id>/toggle/` — user blocks/unblocks another user (personal block, not admin)

### Admin

- [ ] Report list with filter by status and content_type; bulk action: "Mark as reviewed"
- [ ] SpamPattern CRUD with test button
- [ ] BlockedIP / BlockedUser list with "Unblock" action

---

## Acceptance Criteria

- WebSocket connection to `ws://localhost:8000/ws/chat/<id>/` succeeds for a participant; rejected for non-participants
- Sending a message via WebSocket broadcasts to the other participant in real time
- `GET /api/v1/messaging/unread-count/` returns correct count
- `POST /api/v1/reviews/` creates a review and triggers `update_avg_rating` Celery task
- `GET /api/v1/reviews/subject/agent/1/` returns all approved reviews for agent 1
- A blocked IP receives `{"error": "access_denied"}` 403 on every request
- Filing a report twice for the same object returns 400 or silently deduplicates
- Spam pattern match on listing creation flags the listing instead of saving it as active
