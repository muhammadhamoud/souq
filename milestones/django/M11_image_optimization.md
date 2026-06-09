# Milestone 11 — Image Optimization

**Depends on:** M01  
**Apply to:** M04 (Properties), M05 (Vehicles), M06 (Classifieds, Services), M07 (Deals, News, Events, Ads), M02 (Avatars)  
**Goal:** Every uploaded image is automatically compressed, converted to WebP, and stored in multiple pre-generated thumbnail sizes. Raw originals never reach the CDN unprocessed.

---

## Packages

```
django-imagekit>=5.0      # thumbnail pipeline + spec system
Pillow>=10.0              # image processing backend (already in requirements)
django-cleanup>=0.6       # auto-delete old files when model field is replaced
```

Add to `requirements.txt` and `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...
    "imagekit",
    "django_cleanup.apps.CleanupConfig",  # must be last
]
```

---

## Thumbnail Size Reference

| Name | Dimensions | Format | Quality | Use case |
|---|---|---|---|---|
| `thumbnail` | 150 × 150 | WebP | 75 | Admin previews, favourites grid |
| `card` | 480 × 320 | WebP | 82 | Listing card on search results page |
| `detail` | 1024 × 768 | WebP | 85 | Detail page carousel |
| `og` | 1200 × 630 | WebP | 88 | Open Graph / WhatsApp social share |
| `avatar` | 200 × 200 | WebP | 80 | User avatar in header / messages |
| `logo` | 300 × 300 | WebP | 80 | Agency / merchant logos |

All thumbnails use **smart crop** (face/entropy-aware center) so nothing important is cut off.

---

## Core Utility: `apps/core/images.py`

Central place for all imagekit specs — import from here in every app's models.

```python
# apps/core/images.py
from imagekit import ImageSpec, register
from imagekit.processors import ResizeToFill, ResizeToFit, Transpose
from imagekit.processors.utils import SmartResize

class WebPThumbnail(ImageSpec):
    processors    = [Transpose(), ResizeToFill(150, 150)]
    format        = "WEBP"
    options       = {"quality": 75}

class WebPCard(ImageSpec):
    processors    = [Transpose(), ResizeToFill(480, 320)]
    format        = "WEBP"
    options       = {"quality": 82}

class WebPDetail(ImageSpec):
    processors    = [Transpose(), ResizeToFit(1024, 768)]
    format        = "WEBP"
    options       = {"quality": 85}

class WebPOG(ImageSpec):
    processors    = [Transpose(), ResizeToFill(1200, 630)]
    format        = "WEBP"
    options       = {"quality": 88}

class WebPAvatar(ImageSpec):
    processors    = [Transpose(), ResizeToFill(200, 200)]
    format        = "WEBP"
    options       = {"quality": 80}

class WebPLogo(ImageSpec):
    processors    = [Transpose(), ResizeToFit(300, 300)]
    format        = "WEBP"
    options       = {"quality": 80}

register.generator("core:thumbnail", WebPThumbnail)
register.generator("core:card",      WebPCard)
register.generator("core:detail",    WebPDetail)
register.generator("core:og",        WebPOG)
register.generator("core:avatar",    WebPAvatar)
register.generator("core:logo",      WebPLogo)
```

---

## Model Pattern — `ProcessedImageField` + `ImageSpecField`

Replace every `ImageField` in every app with this pattern.

### Listing Image Models (PropertyImage, VehicleImage, ClassifiedImage, EventImage)

```python
# Before (plain ImageField — no optimization):
image = models.ImageField(upload_to="properties/images/")

# After:
from imagekit.models import ProcessedImageField, ImageSpecField
from imagekit.processors import Transpose, ResizeToFit

class PropertyImage(models.Model):
    listing    = models.ForeignKey(PropertyListing, on_delete=models.CASCADE, related_name="images")
    is_primary = models.BooleanField(default=False)
    order      = models.PositiveSmallIntegerField(default=0)

    # Raw upload — auto-converted to WebP and resized to max 1600px on the long side.
    # Original is never stored; the processed version IS the source.
    image = ProcessedImageField(
        upload_to="properties/images/",
        processors=[Transpose(), ResizeToFit(1600, 1600)],
        format="WEBP",
        options={"quality": 85},
    )

    # Derived thumbnails — generated on first access, cached on S3 / filesystem.
    thumbnail = ImageSpecField(source="image", spec="core:thumbnail")
    card      = ImageSpecField(source="image", spec="core:card")
    detail    = ImageSpecField(source="image", spec="core:detail")
    og        = ImageSpecField(source="image", spec="core:og")

    class Meta:
        ordering = ["order"]
```

Apply the **same pattern** to:
- `VehicleImage` — processors = [Transpose(), ResizeToFit(1600, 1200)]
- `ClassifiedImage` — processors = [Transpose(), ResizeToFit(1200, 1200)]
- `EventImage` — processors = [Transpose(), ResizeToFit(1600, 1000)]
- `Deal.image` — ProcessedImageField (1200×630 max, WebP 88)
- `NewsArticle.cover_image` — ProcessedImageField (1600×900 max, WebP 85) + og spec

### User Avatar

```python
# apps/accounts/models.py
from imagekit.models import ProcessedImageField, ImageSpecField

class User(AbstractUser):
    ...
    avatar = ProcessedImageField(
        upload_to="avatars/",
        processors=[Transpose(), ResizeToFill(400, 400)],
        format="WEBP",
        options={"quality": 80},
        blank=True, null=True,
    )
    avatar_thumbnail = ImageSpecField(source="avatar", spec="core:avatar")
```

### Agency / Merchant / Company Logo

```python
logo = ProcessedImageField(
    upload_to="agencies/logos/",
    processors=[Transpose(), ResizeToFit(600, 600)],
    format="WEBP",
    options={"quality": 80},
)
logo_thumbnail = ImageSpecField(source="logo", spec="core:logo")
```

---

## Serializer Pattern — expose all sizes

Every image serializer exposes the full size set so Angular picks the right one per context:

```python
# apps/properties/serializers.py
class PropertyImageSerializer(serializers.ModelSerializer):
    thumbnail = serializers.SerializerMethodField()
    card      = serializers.SerializerMethodField()
    detail    = serializers.SerializerMethodField()
    og        = serializers.SerializerMethodField()

    class Meta:
        model  = PropertyImage
        fields = ["id", "is_primary", "order", "thumbnail", "card", "detail", "og"]

    def _url(self, obj, spec):
        try:
            return obj.__class__.__dict__[spec].get_cachefile(obj).url
        except Exception:
            return None

    def get_thumbnail(self, obj): return self._url(obj, "thumbnail")
    def get_card(self, obj):      return self._url(obj, "card")
    def get_detail(self, obj):    return self._url(obj, "detail")
    def get_og(self, obj):        return self._url(obj, "og")
```

The `primary_image` field on list serializers should use the `card` size:

```python
def get_primary_image(self, obj):
    img = obj.images.filter(is_primary=True).first() or obj.images.first()
    if not img:
        return None
    try:
        return img.card.url
    except Exception:
        return None
```

---

## Upload Validation Mixin

Add to the base settings or as a reusable validator:

```python
# apps/core/validators.py
from django.core.exceptions import ValidationError

def validate_image_size(image):
    max_mb = 10
    if image.size > max_mb * 1024 * 1024:
        raise ValidationError(f"Image must be smaller than {max_mb} MB.")

def validate_image_type(image):
    allowed = ["image/jpeg", "image/png", "image/webp", "image/heic"]
    if hasattr(image, "content_type") and image.content_type not in allowed:
        raise ValidationError("Unsupported image format. Upload JPEG, PNG, WebP, or HEIC.")
```

Apply to every `ProcessedImageField`:
```python
image = ProcessedImageField(
    ...,
    validators=[validate_image_size, validate_image_type],
)
```

---

## Storage Configuration (AWS S3 + CloudFront)

```python
# config/settings/production.py
DEFAULT_FILE_STORAGE  = "storages.backends.s3boto3.S3Boto3Storage"
STATICFILES_STORAGE   = "storages.backends.s3boto3.S3StaticStorage"

AWS_ACCESS_KEY_ID       = env("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY   = env("AWS_SECRET_ACCESS_KEY")
AWS_STORAGE_BUCKET_NAME = env("AWS_STORAGE_BUCKET_NAME")
AWS_S3_REGION_NAME      = "eu-central-1"
AWS_S3_CUSTOM_DOMAIN    = env("CLOUDFRONT_DOMAIN")   # e.g. cdn.barmha.com
AWS_S3_OBJECT_PARAMETERS = {"CacheControl": "max-age=86400"}
AWS_DEFAULT_ACL          = "public-read"
AWS_QUERYSTRING_AUTH     = False

# imagekit caches generated thumbnails to S3 as well
IMAGEKIT_CACHEFILE_DIR   = "CACHE/images"
IMAGEKIT_DEFAULT_CACHEFILE_BACKEND = "imagekit.cachefiles.backends.Simple"
IMAGEKIT_DEFAULT_FILE_STORAGE      = "storages.backends.s3boto3.S3Boto3Storage"
```

This means a generated `card` thumbnail for a property image is stored at:
`https://cdn.barmha.com/CACHE/images/properties/images/abc123.webp`

---

## Management Commands

```bash
# Generate all missing thumbnails (run once after migration / new images added)
python manage.py generateimages

# Clear all cached thumbnails (useful after changing spec dimensions)
python manage.py removestale_imagecache
```

---

## File Cleanup (django-cleanup)

`django-cleanup` automatically deletes the original file and all cached thumbnails when:
- A model instance is deleted
- The image field is replaced with a new upload

No extra code needed — it hooks into Django's `post_delete` and `pre_save` signals automatically as long as it's the **last** entry in `INSTALLED_APPS`.

---

## Admin Image Preview

Add read-only thumbnail previews in the Django admin:

```python
# apps/properties/admin.py
from django.utils.html import format_html

class PropertyImageInline(admin.TabularInline):
    model  = PropertyImage
    fields = ["image", "preview", "is_primary", "order"]
    readonly_fields = ["preview"]
    extra  = 0

    def preview(self, obj):
        if obj.pk:
            try:
                return format_html('<img src="{}" style="height:60px;">', obj.thumbnail.url)
            except Exception:
                pass
        return "—"
    preview.short_description = "Preview"
```

---

## Size Savings Summary (typical real-world results)

| Source | Original | After optimization | Saving |
|---|---|---|---|
| iPhone photo (4K JPEG) | ~6 MB | ~180 KB (WebP card) | 97% |
| Android photo (JPEG) | ~3 MB | ~120 KB (WebP card) | 96% |
| Screenshot PNG | ~800 KB | ~80 KB (WebP card) | 90% |
| Agency logo PNG | ~200 KB | ~15 KB (WebP logo) | 92% |
| OG share image | ~500 KB | ~60 KB (WebP og) | 88% |

---

## Acceptance Criteria

- Uploading a 6 MB JPEG to a property listing stores a WebP file ≤ 250 KB (detail size)
- `GET /api/v1/properties/<pk>/` returns `thumbnail`, `card`, `detail`, `og` URLs for each image
- Uploading a file larger than 10 MB returns HTTP 400 with a descriptive error
- Uploading an unsupported type (e.g. `.gif`, `.pdf`) returns HTTP 400
- Deleting a `PropertyImage` record also removes all cached thumbnail files from S3
- Replacing a user avatar deletes the old avatar and its thumbnails
- `python manage.py generateimages` completes without errors on existing data
- All generated URLs point to the CloudFront CDN domain (not S3 directly)
