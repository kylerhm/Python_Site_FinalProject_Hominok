from django.core.management.base import BaseCommand
from django.conf import settings
from apps.ads.models import Ad
import os
import urllib.request
import ssl
from PIL import Image
from io import BytesIO


class Command(BaseCommand):
    help = "Download real clothing images from loremflickr"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Downloading real clothing images..."))

        # Keywords for real clothing photos
        keywords = [
            "dress,fashion", "suit,mens", "dress,fashion", "watch,luxury",
            "handbag,luxury", "skirt,fashion", "shirt,linen", "sweater,winter",
            "dress,summer", "jeans,fashion", "sneakers,sport", "tshirt,nike",
            "jacket,sport", "leggings,yoga", "tracksuit,adidas", "tuxedo,evening",
            "suit,party", "tuxedo,formal", "blazer,womens", "suit,business",
            "dress,wedding", "dress,sequin", "dress,cocktail", "dress,prom",
            "dress,evening",
        ]

        # Create media directory
        media_ads_dir = os.path.join(settings.MEDIA_ROOT, "ads")
        os.makedirs(media_ads_dir, exist_ok=True)

        ads = list(Ad.objects.all())
        count = 0
        errors = 0

        # SSL context that ignores verification (for dev only)
        ssl_ctx = ssl.create_default_context()
        ssl_ctx.check_hostname = False
        ssl_ctx.verify_mode = ssl.CERT_NONE

        for i, ad in enumerate(ads):
            keyword = keywords[i % len(keywords)]
            url = f"https://loremflickr.com/800/600/{keyword}?random={i}"

            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=15, context=ssl_ctx) as response:
                    content = response.read()

                if not content:
                    raise ValueError("Empty response")

                img = Image.open(BytesIO(content))
                img = img.convert("RGB")

                filename = f"ad_{ad.pk}.jpg"
                filepath = os.path.join(media_ads_dir, filename)
                img.save(filepath, "JPEG", quality=85, optimize=True)

                ad.image = f"ads/{filename}"
                ad.save(update_fields=["image"])
                count += 1
                self.stdout.write(f"  ✓ Downloaded: {ad.title}")

                # Small delay to avoid rate limiting
                import time
                time.sleep(0.3)

            except Exception as e:
                errors += 1
                self.stdout.write(self.style.ERROR(f"  ✗ Error for {ad.title}: {str(e)}"))

        self.stdout.write(self.style.SUCCESS(f"\nSuccessfully downloaded {count} images!"))
        if errors:
            self.stdout.write(self.style.ERROR(f"Errors: {errors}"))
