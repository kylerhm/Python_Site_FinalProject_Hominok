from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.ads.models import Ad, Category
from apps.reviews.models import Review

User = get_user_model()


class Command(BaseCommand):
    help = "Fill database with test data"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Starting data seeding..."))

        # Create categories
        categories_data = [
            ("Вечерние платья", "Элегантные платья для особых случаев"),
            ("Костюмы", "Деловые и праздничные костюмы"),
            ("Спортивная одежда", "Для тренировок и активного отдыха"),
            ("Повседневная одежда", "На каждый день"),
            ("Аксессуары", "Сумки, украшения, обувь"),
        ]
        categories = []
        for name, desc in categories_data:
            cat, _ = Category.objects.get_or_create(name=name, defaults={"description": desc})
            categories.append(cat)
        self.stdout.write(f"Created {len(categories)} categories")

        # Create test users
        users_data = [
            ("user_ivan", "Иван Петров", "ivan@test.com"),
            ("user_marina", "Марина Сидорова", "marina@test.com"),
            ("user_alex", "Алексей Козлов", "alex@test.com"),
            ("user_olga", "Ольга Новикова", "olga@test.com"),
            ("user_dmitry", "Дмитрий Волков", "dmitry@test.com"),
        ]
        users = []
        for username, name, email in users_data:
            user, _ = User.objects.get_or_create(
                username=username,
                defaults={"email": email, "password": "TestPass123!"},
            )
            if not user.check_password("TestPass123!"):
                user.set_password("TestPass123!")
                user.save()
            users.append(user)
        self.stdout.write(f"Created {len(users)} users")

        # Ads data
        ads_data = [
            # Вечерние платья (categories[0])
            ("Вечернее платье в пол", "Роскошное чёрное платье из шёлка, размер S-M", 3500, "Москва", "+7 (999) 111-11-11", categories[0]),
            ("Красное платье на выпускной", "Яркое красное платье, идеально для выпускного", 2800, "Санкт-Петербург", "+7 (999) 222-22-22", categories[0]),
            ("Синее коктейльное платье", "Элегантное платье миди для коктейля", 2200, "Казань", "+7 (999) 333-33-33", categories[0]),
            ("Золотое платье с пайетками", "Блестящее платье для вечеринки", 4000, "Москва", "+7 (999) 444-44-44", categories[0]),
            ("Белое платье невесты", "Арендуйте платье мечты для свадьбы", 8000, "Сочи", "+7 (999) 555-55-55", categories[0]),

            # Костюмы (categories[1])
            ("Деловой костюм мужской", "Классический тёмно-синий костюм, размер L", 3000, "Москва", "+7 (999) 666-66-66", categories[1]),
            ("Женский костюм-двойка", "Стильный бежевый костюм для офиса", 2500, "Санкт-Петербург", "+7 (999) 777-77-77", categories[1]),
            ("Вечерний смокинг", "Чёрный смокинг для торжества", 4500, "Казань", "+7 (999) 888-88-88", categories[1]),
            ("Праздничный костюм", "Костюм с серебряной вышивкой", 3800, "Новосибирск", "+7 (999) 999-99-99", categories[1]),
            ("Костюм ведущего", "Яркий костюм для мероприятия", 2000, "Москва", "+7 (999) 100-10-10", categories[1]),

            # Спортивная одежда (categories[2])
            ("Спортивный костюм Adidas", "Оригинальный костюм для бега", 1500, "Москва", "+7 (999) 200-20-20", categories[2]),
            ("Легинсы для йоги", "Удобные легинсы, размер S", 800, "Санкт-Петербург", "+7 (999) 300-30-30", categories[2]),
            ("Беговая куртка", "Лёгкая куртка для бега", 1200, "Казань", "+7 (999) 400-40-40", categories[2]),
            ("Футболка с логотипом Nike", "Спортивная футболка, размер M", 600, "Сочи", "+7 (999) 500-50-50", categories[2]),
            ("Кроссовки для бега", "Профессиональные кроссовки, 42 размер", 2000, "Новосибирск", "+7 (999) 600-60-60", categories[2]),

            # Повседневная одежда (categories[3])
            ("Джинсы классические", "Синие джинсы прямого кроя, 32 размер", 900, "Москва", "+7 (999) 700-70-70", categories[3]),
            ("Летнее платье", "Лёгкое цветочное платье", 1100, "Санкт-Петербург", "+7 (999) 800-80-80", categories[3]),
            ("Свитер вязаный", "Тёплый шерстяной свитер, размер M", 1300, "Казань", "+7 (999) 900-90-90", categories[3]),
            ("Рубашка льняная", "Летняя белая рубашка", 800, "Сочи", "+7 (999) 150-15-15", categories[3]),
            ("Юбка плиссированная", "Стильная юбка миди", 1000, "Новосибирск", "+7 (999) 250-25-25", categories[3]),

            # Аксессуары (categories[4])
            ("Сумка Louis Vuitton", "Классическая сумка-тоут", 5000, "Москва", "+7 (999) 350-35-35", categories[4]),
            ("Часы Rolex", "Элегантные часы, мужские", 10000, "Санкт-Петербург", "+7 (999) 450-45-45", categories[4]),
            ("Шерстяной шарф", "Итальянский кашемировый шарф", 1500, "Казань", "+7 (999) 550-55-55", categories[4]),
            ("Солнцезащитные очки Ray-Ban", "Классика авиатор", 2000, "Сочи", "+7 (999) 650-65-65", categories[4]),
            ("Браслет Pandora", "Серебряный браслет с подвесками", 3000, "Новосибирск", "+7 (999) 750-75-75", categories[4]),
        ]

        ads_created = 0
        ads_approved = 0
        ads_pending = 0
        for title, desc, price, location, contact, category in ads_data:
            owner = users[ads_created % len(users)]
            # First 20 approved, last 5 pending
            is_approved = ads_created < 20
            Ad.objects.create(
                title=title,
                description=desc,
                price=price,
                location=location,
                contact_info=contact,
                category=category,
                owner=owner,
                is_approved=is_approved,
                is_active=True,
            )
            if is_approved:
                ads_approved += 1
            else:
                ads_pending += 1
            ads_created += 1
        self.stdout.write(self.style.SUCCESS(f"Created {ads_created} ads ({ads_approved} approved, {ads_pending} pending)"))

        # Create reviews for approved ads
        reviews_data = [
            (0, 5, "Платье просто потрясающее! Все были в восторге."),
            (1, 4, "Хорошее платье, но немного маломерит."),
            (3, 5, "Идеальный костюм для деловой встречи."),
            (5, 5, "Смокинг сел как влитой, спасибо!"),
            (7, 4, "Качественная спортивная одежда."),
            (9, 5, "Кроссовки отличные, бежал весь день."),
            (11, 3, "Джинсы нормальные, но цвет чуть другой."),
            (13, 5, "Свитер тёплый и мягкий, рекомендую."),
            (15, 4, "Сумка красивая, состояние отличное."),
            (17, 5, "Часы пришли в идеальном состоянии."),
            (2, 4, "Коктейльное платье очень стильное."),
            (4, 5, "Платье невесты — мечта! Спасибо огромное."),
            (6, 3, "Костюм хороший, но есть небольшие пятна."),
            (8, 5, "Праздничный костюм — огонь!"),
            (10, 4, "Спортивный костюм удобный, но ткань тонковата."),
        ]

        reviews_created = 0
        for ad_idx, rating, comment in reviews_data:
            ad = Ad.objects.filter(is_approved=True)[ad_idx] if ad_idx < Ad.objects.filter(is_approved=True).count() else None
            if ad:
                author = users[reviews_created % len(users)]
                Review.objects.get_or_create(
                    ad=ad,
                    author=author,
                    defaults={"rating": rating, "comment": comment},
                )
                reviews_created += 1
        self.stdout.write(self.style.SUCCESS(f"Created {reviews_created} reviews"))

        self.stdout.write(self.style.SUCCESS("Data seeding completed!"))
