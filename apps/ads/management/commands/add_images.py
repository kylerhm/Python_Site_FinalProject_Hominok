from django.core.management.base import BaseCommand
from apps.ads.models import Ad


class Command(BaseCommand):
    help = "Add images to existing ads"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Adding images to ads..."))

        # Image URLs from picsum (fashion/clothing related)
        image_urls = [
            "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=800&h=600&fit=crop",  # Dress
            "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=800&h=600&fit=crop",  # Suit
            "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=800&h=600&fit=crop",  # Fashion
            "https://images.unsplash.com/photo-1551488831-00ddcb6c6bd3?w=800&h=600&fit=crop",  # Accessories
            "https://images.unsplash.com/photo-1542272604-787c3835535d?w=800&h=600&fit=crop",  # Jeans
            "https://images.unsplash.com/photo-1434389677669-e08b4cac3105?w=800&h=600&fit=crop",  # White dress
            "https://images.unsplash.com/photo-1509631179647-0177331693ae?w=800&h=600&fit=crop",  # Fashion model
            "https://images.unsplash.com/photo-1558171813-4c088753af8f?w=800&h=600&fit=crop",  # Sweater
            "https://images.unsplash.com/photo-1487222477894-8943e31ef7b2?w=800&h=600&fit=crop",  # Elegant
            "https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=800&h=600&fit=crop",  # Summer dress
            "https://images.unsplash.com/photo-1539109136881-3be0616acf4b?w=800&h=600&fit=crop",  # Black fashion
            "https://images.unsplash.com/photo-1485968579580-b6d095142e6e?w=800&h=600&fit=crop",  # Minimal
            "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=800&h=600&fit=crop",  # Pink dress
            "https://images.unsplash.com/photo-1525507119028-ed4c629a60a3?w=800&h=600&fit=crop",  # Bag
            "https://images.unsplash.com/photo-1469334031218-e382a71b716b?w=800&h=600&fit=crop",  # Fashion
            "https://images.unsplash.com/photo-1525507119028-ed4c629a60a3?w=800&h=600&fit=crop",  # Shoes
            "https://images.unsplash.com/photo-1519058082700-08a0b56da9b4?w=800&h=600&fit=crop",  # Scarf
            "https://images.unsplash.com/photo-1550614000-4b9519e02a48?w=800&h=600&fit=crop",  # Coat
            "https://images.unsplash.com/photo-1525450824786-227cbef707f3?w=800&h=600&fit=crop",  # Blouse
            "https://images.unsplash.com/photo-1551854838-212c50b4c184?w=800&h=600&fit=crop",  # Jacket
            "https://images.unsplash.com/photo-1548624149-f3ca1f43a9d3?w=800&h=600&fit=crop",  # Winter
            "https://images.unsplash.com/photo-1516762689617-e1cffcef479d?w=800&h=600&fit=crop",  # Vintage
            "https://images.unsplash.com/photo-1520975954732-35dd22299614?w=800&h=600&fit=crop",  # Casual
            "https://images.unsplash.com/photo-1483985988355-763728e1935b?w=800&h=600&fit=crop",  # Shopping
            "https://images.unsplash.com/photo-1445205170230-053b83016050?w=800&h=600&fit=crop",  # Fashion show
        ]

        ads = Ad.objects.all()
        count = 0

        for i, ad in enumerate(ads):
            if i < len(image_urls):
                ad.image = image_urls[i]
                ad.save()
                count += 1
                self.stdout.write(f"  Added image to: {ad.title}")

        self.stdout.write(self.style.SUCCESS(f"Successfully added images to {count} ads!"))
