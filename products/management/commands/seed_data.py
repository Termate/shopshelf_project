from django.core.management.base import BaseCommand
from products.models import Category, Product


class Command(BaseCommand):
    help = 'Добавляет тестовые категории и товары'

    def handle(self, *args, **options):
        data = [
            ('electronics', 'Электроника', [
                ('noise-canceling-headphones', 'Наушники AirBeat Pro', 'Беспроводные наушники с активным шумоподавлением, мягкими амбушюрами и временем работы до 30 часов.', 12990, True, 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=900&q=80'),
                ('smart-lamp', 'Умная лампа Glow Home', 'Лампа с регулировкой яркости и тёплого света для рабочего стола или спальни.', 3490, True, 'https://images.unsplash.com/photo-1513506003901-1e6a229e2d15?auto=format&fit=crop&w=900&q=80'),
                ('tablet-stand', 'Алюминиевая подставка для планшета', 'Компактная подставка для планшета и телефона, подходит для учёбы и видеозвонков.', 1990, True, 'https://images.unsplash.com/photo-1611532736597-de2d4265fba3?auto=format&fit=crop&w=900&q=80'),
            ]),
            ('workspace', 'Рабочее место', [
                ('minimal-desk-chair', 'Кресло SoftWork', 'Эргономичное кресло с мягкой посадкой и лаконичным дизайном для домашнего офиса.', 18990, True, 'https://images.unsplash.com/photo-1586023492125-27b2c045efd7?auto=format&fit=crop&w=900&q=80'),
                ('desk-organizer', 'Органайзер Walnut Desk', 'Деревянный органайзер для ручек, заметок, кабелей и мелочей на рабочем столе.', 2490, True, 'https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=900&q=80'),
                ('notebook-set', 'Набор блокнотов Study Pack', 'Три блокнота в спокойных цветах для конспектов, планов и идей.', 1490, True, 'https://images.unsplash.com/photo-1517842645767-c639042777db?auto=format&fit=crop&w=900&q=80'),
            ]),
            ('home', 'Дом', [
                ('ceramic-mug', 'Керамическая кружка Morning', 'Минималистичная кружка для кофе или чая, приятная матовая поверхность.', 990, True, 'https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?auto=format&fit=crop&w=900&q=80'),
                ('cotton-plaid', 'Хлопковый плед Cozy', 'Мягкий плед для дивана, чтения и уютных вечеров.', 3990, False, 'https://images.unsplash.com/photo-1519710164239-da123dc03ef4?auto=format&fit=crop&w=900&q=80'),
                ('aroma-candle', 'Аромасвеча Calm Room', 'Свеча с лёгким древесным ароматом для спокойной атмосферы дома.', 1290, True, 'https://images.unsplash.com/photo-1602874801007-bd458bb1b8b6?auto=format&fit=crop&w=900&q=80'),
            ]),
        ]

        for slug, category_name, products in data:
            category, _ = Category.objects.get_or_create(slug=slug, defaults={'name': category_name})
            for product_slug, title, description, price, in_stock, image_url in products:
                Product.objects.update_or_create(
                    slug=product_slug,
                    defaults={
                        'category': category,
                        'title': title,
                        'description': description,
                        'price': price,
                        'in_stock': in_stock,
                        'image_url': image_url,
                    }
                )

        self.stdout.write(self.style.SUCCESS('Тестовые данные добавлены.'))
