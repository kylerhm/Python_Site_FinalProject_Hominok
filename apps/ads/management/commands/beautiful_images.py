from django.core.management.base import BaseCommand
from django.conf import settings
from apps.ads.models import Ad
import os
from PIL import Image, ImageDraw, ImageFont
import math


class Command(BaseCommand):
    help = "Generate beautiful gradient images for ads"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Generating beautiful gradient images..."))

        # Beautiful color gradients (start_color, end_color)
        gradients = [
            ((0, 184, 148), (0, 139, 130)),     # Emerald
            ((253, 203, 110), (255, 165, 0)),   # Gold to Orange
            ((108, 92, 231), (162, 155, 254)),  # Purple
            ((0, 184, 215), (116, 185, 255)),   # Cyan to Light Blue
            ((255, 107, 107), (255, 159, 243)), # Red to Pink
            ((46, 213, 115), (0, 184, 148)),    # Green to Emerald
            ((255, 165, 2), (253, 203, 110)),   # Orange to Gold
            ((30, 144, 255), (0, 184, 215)),    # Blue to Cyan
            ((199, 21, 133), (250, 177, 160)),  # Pink to Peach
            ((139, 69, 19), (205, 133, 63)),    # Brown
            ((70, 130, 180), (176, 196, 222)),  # Steel Blue
            ((255, 140, 0), (255, 215, 0)),     # Dark Orange to Gold
            ((47, 79, 79), (105, 105, 105)),    # Dark Slate
            ((128, 0, 128), (199, 21, 133)),    # Purple to Pink
            ((0, 100, 140), (70, 130, 180)),    # Teal to Steel Blue
            ((218, 112, 147), (255, 182, 193)), # Pale Violet to Light Pink
            ((34, 139, 34), (50, 205, 50)),     # Forest Green to Lime
            ((255, 99, 71), (255, 165, 0)),     # Tomato to Orange
            ((75, 0, 130), (147, 112, 219)),    # Indigo to Purple
            ((0, 128, 128), (64, 224, 208)),    # Teal to Turquoise
            ((178, 34, 34), (220, 20, 60)),     # Maroon to Crimson
            ((255, 215, 0), (255, 165, 0)),     # Gold to Orange
            ((148, 0, 211), (199, 21, 133)),    # Violet to Pink
            ((0, 255, 127), (50, 205, 50)),     # Spring Green to Lime
            ((255, 140, 0), (255, 69, 0)),      # Orange Red
        ]

        # Create media directory
        media_ads_dir = os.path.join(settings.MEDIA_ROOT, "ads")
        os.makedirs(media_ads_dir, exist_ok=True)

        ads = list(Ad.objects.all())
        count = 0

        for i, ad in enumerate(ads):
            start_color, end_color = gradients[i % len(gradients)]

            # Create image
            width, height = 800, 600
            img = Image.new("RGB", (width, height))
            draw = ImageDraw.Draw(img)

            # Draw diagonal gradient
            for y in range(height):
                ratio = y / height
                r = int(start_color[0] + (end_color[0] - start_color[0]) * ratio)
                g = int(start_color[1] + (end_color[1] - start_color[1]) * ratio)
                b = int(start_color[2] + (end_color[2] - start_color[2]) * ratio)
                draw.line([(0, y), (width, y)], fill=(r, g, b))

            # Add decorative circles
            import random
            random.seed(i)  # Consistent random for each ad
            for _ in range(5):
                x = random.randint(50, 750)
                y = random.randint(50, 550)
                radius = random.randint(30, 100)
                alpha_color = (
                    min(end_color[0] + 80, 255),
                    min(end_color[1] + 80, 255),
                    min(end_color[2] + 80, 255),
                )
                draw.ellipse(
                    [x - radius, y - radius, x + radius, y + radius],
                    fill=alpha_color,
                    outline="white",
                )

            # Add clothing hanger icon in center
            cx, cy = 400, 280
            # Hook
            draw.arc([cx - 30, cy - 80, cx + 30, cy - 20], 180, 360, fill="white", width=5)
            draw.line([(cx, cy - 20), (cx, cy + 30)], fill="white", width=5)
            # Hanger body
            draw.arc([cx - 100, cy + 30, cx + 100, cy + 120], 0, 180, fill="white", width=5)
            # T-shirt shape
            draw.polygon([
                (cx - 60, cy + 80), (cx - 80, cy + 120), (cx - 40, cy + 140),
                (cx, cy + 130), (cx + 40, cy + 140), (cx + 80, cy + 120),
                (cx + 60, cy + 80),
            ], fill="white", outline="white")

            # Add subtle shadow
            shadow_color = (0, 0, 0, 50)
            draw.rectangle([50, 500, 750, 560], fill=shadow_color)

            # Save image
            filename = f"ad_{ad.pk}.jpg"
            filepath = os.path.join(media_ads_dir, filename)
            img.save(filepath, "JPEG", quality=90, optimize=True)

            # Update ad
            ad.image = f"ads/{filename}"
            ad.save(update_fields=["image"])
            count += 1
            self.stdout.write(f"  ✓ Generated: {ad.title}")

        self.stdout.write(self.style.SUCCESS(f"\nSuccessfully generated {count} beautiful images!"))
