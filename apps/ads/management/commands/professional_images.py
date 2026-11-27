from django.core.management.base import BaseCommand
from django.conf import settings
from apps.ads.models import Ad
import os
from PIL import Image, ImageDraw, ImageFont
import math


class Command(BaseCommand):
    help = "Generate professional fashion placeholder images"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Generating professional fashion images..."))

        # Background gradients for fashion theme
        gradients = [
            ((240, 240, 240), (200, 200, 200)),     # Light gray
            ((255, 248, 240), (255, 230, 200)),     # Warm beige
            ((240, 248, 255), (200, 230, 255)),     # Light blue
            ((255, 240, 245), (255, 200, 210)),     # Light pink
            ((245, 245, 245), (220, 220, 220)),     # Gray
            ((255, 255, 240), (255, 255, 200)),     # Light yellow
            ((240, 255, 255), (200, 240, 240)),     # Cyan tint
            ((255, 240, 255), (255, 200, 255)),     # Magenta tint
            ((245, 255, 250), (200, 240, 230)),     # Mint
            ((255, 250, 240), (255, 230, 180)),     # Peach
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

            # Draw horizontal gradient background
            for x in range(width):
                ratio = x / width
                r = int(start_color[0] + (end_color[0] - start_color[0]) * ratio)
                g = int(start_color[1] + (end_color[1] - start_color[1]) * ratio)
                b = int(start_color[2] + (end_color[2] - start_color[2]) * ratio)
                draw.line([(x, 0), (x, height)], fill=(r, g, b))

            # Add subtle pattern - diagonal lines
            for offset in range(-height, width, 40):
                draw.line([(offset, 0), (offset + height, height)],
                         fill=(255, 255, 255, 30), width=1)

            # Draw clothing silhouette based on ad index
            cx, cy = 400, 280

            # Determine clothing type from index
            clothing_type = i % 8

            if clothing_type == 0:
                # T-shirt / blouse shape
                draw.polygon([
                    (cx - 80, cy - 60),  # left shoulder
                    (cx - 120, cy - 20),  # left sleeve end
                    (cx - 110, cy + 20),  # left sleeve start
                    (cx - 70, cy + 10),   # left arm
                    (cx - 60, cy + 120),  # bottom left
                    (cx + 60, cy + 120),  # bottom right
                    (cx + 70, cy + 10),   # right arm
                    (cx + 110, cy + 20),  # right sleeve start
                    (cx + 120, cy - 20),  # right sleeve end
                    (cx + 80, cy - 60),   # right shoulder
                    (cx + 30, cy - 70),   # right neck
                    (cx, cy - 65),        # center neck
                    (cx - 30, cy - 70),   # left neck
                ], fill="white", outline="#333333", width=2)

            elif clothing_type == 1:
                # Dress shape
                draw.polygon([
                    (cx - 60, cy - 60),  # left shoulder
                    (cx - 90, cy - 20),  # left sleeve
                    (cx - 70, cy + 10),  # left arm
                    (cx - 50, cy + 50),  # waist left
                    (cx - 100, cy + 150), # dress bottom left
                    (cx + 100, cy + 150), # dress bottom right
                    (cx + 50, cy + 50),  # waist right
                    (cx + 70, cy + 10),  # right arm
                    (cx + 90, cy - 20),  # right sleeve
                    (cx + 60, cy - 60),  # right shoulder
                    (cx + 25, cy - 70),  # right neck
                    (cx, cy - 65),       # center neck
                    (cx - 25, cy - 70),  # left neck
                ], fill="white", outline="#333333", width=2)

            elif clothing_type == 2:
                # Pants / jeans shape
                draw.polygon([
                    (cx - 70, cy - 80),  # left waist
                    (cx + 70, cy - 80),  # right waist
                    (cx + 70, cy - 60),  # right waistband
                    (cx + 60, cy + 50),  # right thigh
                    (cx + 50, cy + 150), # right leg bottom
                    (cx + 20, cy + 150), # right ankle
                    (cx + 25, cy + 50),  # inner right leg
                    (cx, cy + 50),       # crotch
                    (cx - 25, cy + 50),  # inner left leg
                    (cx - 20, cy + 150), # left ankle
                    (cx - 50, cy + 150), # left leg bottom
                    (cx - 60, cy + 50),  # left thigh
                    (cx - 70, cy - 60),  # left waistband
                ], fill="white", outline="#333333", width=2)

            elif clothing_type == 3:
                # Jacket / coat shape
                draw.polygon([
                    (cx - 70, cy - 70),  # left shoulder
                    (cx - 110, cy - 30), # left sleeve
                    (cx - 100, cy + 30), # left sleeve end
                    (cx - 60, cy + 20),  # left arm
                    (cx - 50, cy + 140), # bottom left
                    (cx, cy + 140),      # bottom center
                    (cx + 50, cy + 140), # bottom right
                    (cx + 60, cy + 20),  # right arm
                    (cx + 100, cy + 30), # right sleeve end
                    (cx + 110, cy - 30), # right sleeve
                    (cx + 70, cy - 70),  # right shoulder
                    (cx + 30, cy - 80),  # right collar
                    (cx, cy - 70),       # center collar
                    (cx - 30, cy - 80),  # left collar
                ], fill="white", outline="#333333", width=2)
                # Jacket opening
                draw.line([(cx, cy - 70), (cx, cy + 140)], fill="#333333", width=2)

            elif clothing_type == 4:
                # Skirt shape
                draw.polygon([
                    (cx - 60, cy - 60),  # waist left
                    (cx + 60, cy - 60),  # waist right
                    (cx + 80, cy + 20),  # hip right
                    (cx + 120, cy + 120), # skirt bottom right
                    (cx - 120, cy + 120), # skirt bottom left
                    (cx - 80, cy + 20),  # hip left
                ], fill="white", outline="#333333", width=2)

            elif clothing_type == 5:
                # Sweater shape
                draw.polygon([
                    (cx - 70, cy - 60),  # left shoulder
                    (cx - 100, cy - 20), # left sleeve
                    (cx - 90, cy + 30),  # left sleeve end
                    (cx - 60, cy + 20),  # left arm
                    (cx - 65, cy + 100), # bottom left
                    (cx + 65, cy + 100), # bottom right
                    (cx + 60, cy + 20),  # right arm
                    (cx + 90, cy + 30),  # right sleeve end
                    (cx + 100, cy - 20), # right sleeve
                    (cx + 70, cy - 60),  # right shoulder
                    (cx + 35, cy - 70),  # right neck
                    (cx, cy - 60),       # center neck
                    (cx - 35, cy - 70),  # left neck
                ], fill="white", outline="#333333", width=2)
                # Ribbed collar
                draw.ellipse([cx - 40, cy - 75, cx + 40, cy - 55],
                           fill="white", outline="#333333", width=2)

            elif clothing_type == 6:
                # Suit / formal wear
                draw.polygon([
                    (cx - 65, cy - 70),  # left shoulder
                    (cx - 100, cy - 30), # left sleeve
                    (cx - 90, cy + 30),  # left sleeve end
                    (cx - 55, cy + 20),  # left arm
                    (cx - 45, cy + 130), # bottom left
                    (cx, cy + 130),      # bottom center
                    (cx + 45, cy + 130), # bottom right
                    (cx + 55, cy + 20),  # right arm
                    (cx + 90, cy + 30),  # right sleeve end
                    (cx + 100, cy - 30), # right sleeve
                    (cx + 65, cy - 70),  # right shoulder
                    (cx + 25, cy - 80),  # right lapel
                    (cx, cy - 60),       # center
                    (cx - 25, cy - 80),  # left lapel
                ], fill="white", outline="#333333", width=2)
                # Tie
                draw.polygon([
                    (cx - 5, cy - 60),
                    (cx + 5, cy - 60),
                    (cx + 8, cy + 20),
                    (cx, cy + 30),
                    (cx - 8, cy + 20),
                ], fill="#666666", outline="#333333", width=1)

            else:
                # Scarf / accessory shape
                draw.ellipse([cx - 80, cy - 80, cx + 80, cy + 80],
                           fill="white", outline="#333333", width=2)
                # Scarf drape
                draw.polygon([
                    (cx - 40, cy + 50),
                    (cx + 40, cy + 50),
                    (cx + 50, cy + 150),
                    (cx + 20, cy + 160),
                    (cx, cy + 100),
                    (cx - 20, cy + 160),
                    (cx - 50, cy + 150),
                ], fill="white", outline="#333333", width=2)

            # Add brand-like text at bottom
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
            except (IOError, OSError):
                font = ImageFont.load_default()

            # Semi-transparent text background
            text_y = 520
            text_bg = draw.textbbox((0, 0), "CLOTHING RENTAL", font=font)
            text_w = text_bg[2] - text_bg[0]
            draw.rectangle(
                [(400 - text_w//2 - 20, text_y - 20), (400 + text_w//2 + 20, text_y + 30)],
                fill="white",
                outline="#333333",
            )
            draw.text((400 - text_w//2, text_y), "CLOTHING RENTAL", fill="#333333", font=font)

            # Save image
            filename = f"ad_{ad.pk}.jpg"
            filepath = os.path.join(media_ads_dir, filename)
            img.save(filepath, "JPEG", quality=92, optimize=True)

            # Update ad
            ad.image = f"ads/{filename}"
            ad.save(update_fields=["image"])
            count += 1
            self.stdout.write(f"  ✓ Generated: {ad.title}")

        self.stdout.write(self.style.SUCCESS(f"\nSuccessfully generated {count} professional images!"))
