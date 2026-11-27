from django.core.management.base import BaseCommand
from django.conf import settings
from apps.ads.models import Ad
import os
from PIL import Image, ImageDraw, ImageFont


class Command(BaseCommand):
    help = "Generate placeholder images for ads"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Generating placeholder images..."))

        # Color palette for variety
        colors = [
            (0, 184, 148),    # emerald green
            (253, 203, 110),  # yellow
            (108, 92, 231),   # purple
            (0, 184, 215),    # cyan
            (255, 107, 107),  # red
            (116, 185, 255),  # light blue
            (162, 155, 254),  # lavender
            (250, 177, 160),  # peach
            (129, 236, 236),  # mint
            (255, 159, 243),  # pink
            (46, 213, 115),   # green
            (255, 165, 2),    # orange
            (30, 144, 255),   # dodger blue
            (255, 140, 0),    # dark orange
            (139, 69, 19),    # brown
            (128, 0, 128),    # purple
            (0, 100, 140),    # teal
            (184, 134, 11),   # dark golden
            (199, 21, 133),   # medium violet
            (34, 139, 34),    # forest green
            (70, 130, 180),   # steel blue
            (219, 112, 147),  # pale violet red
            (85, 107, 47),    # dark olive
            (112, 128, 144),  # slate gray
            (205, 133, 63),   # peru
        ]

        # Create media directory
        media_ads_dir = os.path.join(settings.MEDIA_ROOT, "ads")
        os.makedirs(media_ads_dir, exist_ok=True)

        ads = list(Ad.objects.all())
        count = 0

        for i, ad in enumerate(ads):
            color = colors[i % len(colors)]

            # Create image with gradient-like effect
            img = Image.new("RGB", (800, 600), color)
            draw = ImageDraw.Draw(img)

            # Draw simple decorative pattern (clothing hanger icon)
            # Center circle
            cx, cy = 400, 250
            radius = 80
            draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                         outline="white", width=4)

            # Hanger hook
            draw.line([(cx, cy - radius), (cx, cy - radius - 60)],
                      fill="white", width=4)
            draw.arc([cx - 20, cy - radius - 80, cx + 20, cy - radius - 40],
                     0, 180, fill="white", width=4)

            # Add text overlay with ad title
            try:
                # Try to use a system font
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
            except (IOError, OSError):
                font = ImageFont.load_default()

            # Get text bounding box
            bbox = draw.textbbox((0, 0), ad.title, font=font)
            text_width = bbox[2] - bbox[0]
            text_x = (800 - text_width) // 2
            text_y = 450

            # Text background
            draw.rectangle(
                [text_x - 15, text_y - 25, text_x + text_width + 15, text_y + 45],
                fill="white",
                outline="white",
            )

            # Text
            draw.text((text_x, text_y), ad.title, fill="#333333", font=font)

            # Price text
            try:
                price_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28)
            except (IOError, OSError):
                price_font = font

            price_text = f"{ad.price} ₽"
            bbox_price = draw.textbbox((0, 0), price_text, font=price_font)
            price_width = bbox_price[2] - bbox_price[0]
            price_x = (800 - price_width) // 2
            price_y = 510

            draw.rectangle(
                [price_x - 10, price_y - 15, price_x + price_width + 10, price_y + 30],
                fill="white",
                outline="white",
            )
            draw.text((price_x, price_y), price_text, fill="#333333", font=price_font)

            # Save image
            filename = f"ad_{ad.pk}_{i + 1}.jpg"
            filepath = os.path.join(media_ads_dir, filename)
            img.save(filepath, "JPEG", quality=85, optimize=True)

            # Update ad with relative path
            ad.image = f"ads/{filename}"
            ad.save(update_fields=["image"])
            count += 1
            self.stdout.write(f"  ✓ Generated: {ad.title}")

        self.stdout.write(self.style.SUCCESS(f"\nSuccessfully generated {count} images!"))
