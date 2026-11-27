from django.core.management.base import BaseCommand
from django.conf import settings
from apps.ads.models import Ad
import os
import urllib.request
import ssl
from PIL import Image
from io import BytesIO


class Command(BaseCommand):
    help = "Download images from URLs and save to media folder"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Downloading images..."))

        # Image URLs from picsum (reliable placeholder images)
        image_urls = [
            "https://picsum.photos/seed/dress1/800/600",
            "https://picsum.photos/seed/suit1/800/600",
            "https://picsum.photos/seed/fashion1/800/600",
            "https://picsum.photos/seed/accessories1/800/600",
            "https://picsum.photos/seed/jeans1/800/600",
            "https://picsum.photos/seed/whitedress1/800/600",
            "https://picsum.photos/seed/model1/800/600",
            "https://picsum.photos/seed/sweater1/800/600",
            "https://picsum.photos/seed/elegant1/800/600",
            "https://picsum.photos/seed/summerdress1/800/600",
            "https://picsum.photos/seed/blackfashion1/800/600",
            "https://picsum.photos/seed/minimal1/800/600",
            "https://picsum.photos/seed/pinkdress1/800/600",
            "https://picsum.photos/seed/bag1/800/600",
            "https://picsum.photos/seed/fashion2/800/600",
            "https://picsum.photos/seed/shoes1/800/600",
            "https://picsum.photos/seed/scarf1/800/600",
            "https://picsum.photos/seed/coat1/800/600",
            "https://picsum.photos/seed/blouse1/800/600",
            "https://picsum.photos/seed/jacket1/800/600",
            "https://picsum.photos/seed/winter1/800/600",
            "https://picsum.photos/seed/vintage1/800/600",
            "https://picsum.photos/seed/casual1/800/600",
            "https://picsum.photos/seed/shopping1/800/600",
            "https://picsum.photos/seed/fashionshow1/800/600",
        ]

        # Create media directory
        media_ads_dir = os.path.join(settings.MEDIA_ROOT, "ads")
        os.makedirs(media_ads_dir, exist_ok=True)

        ads = Ad.objects.all()
        count = 0
        errors = 0

        for i, ad in enumerate(ads):
            if i < len(image_urls):
                url = image_urls[i]
                try:
                    # Create SSL context that ignores verification (for dev only)
                    ssl_ctx = ssl.create_default_context()
                    ssl_ctx.check_hostname = False
                    ssl_ctx.verify_mode = ssl.CERT_NONE

                    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=10, context=ssl_ctx) as response:
                        content = response.read()

                    if not content:
                        raise ValueError("Empty response")

                    # Save image
                    img = Image.open(BytesIO(content))
                    img = img.convert("RGB")  # Convert to RGB for JPEG

                    # Generate filename
                    filename = f"ad_{ad.pk}_{i + 1}.jpg"
                    filepath = os.path.join(media_ads_dir, filename)

                    # Save with optimization
                    img.save(filepath, "JPEG", quality=85, optimize=True)

                    # Update ad with relative path
                    ad.image = f"ads/{filename}"
                    ad.save(update_fields=["image"])
                    count += 1
                    self.stdout.write(f"  ✓ Downloaded: {ad.title}")

                except Exception as e:
                    errors += 1
                    self.stdout.write(self.style.ERROR(f"  ✗ Error for {ad.title}: {str(e)}"))

        self.stdout.write(self.style.SUCCESS(f"\nSuccessfully downloaded {count} images!"))
        if errors:
            self.stdout.write(self.style.ERROR(f"Errors: {errors}"))
