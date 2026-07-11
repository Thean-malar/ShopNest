import os
from django.core.files import File
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Load sample products and attach images'

    def handle(self, *args, **kwargs):
        cats = [('Electronics', 'electronics'), ('Clothing', 'clothing'),
                ('Books', 'books'), ('Home & Garden', 'home-garden'), ('Sports', 'sports')]
        cat_objs = {}
        for name, slug in cats:
            c, _ = Category.objects.get_or_create(name=name, slug=slug)
            cat_objs[slug] = c

        # 6th item in each tuple = image filename to look for in seed_images/
        products = [
            ('Wireless Headphones', 'wireless-headphones', 'electronics',
             'Premium noise-cancelling headphones with 30hr battery.', 149.99, 25, 'headphones.jpg'),
            ('Smart Watch', 'smart-watch', 'electronics',
             'Health tracking, GPS, heart rate monitor.', 299.99, 15, 'smartwatch.jpg'),
            ('Mechanical Keyboard', 'mechanical-keyboard', 'electronics',
             'RGB mechanical keyboard with Cherry MX switches.', 89.99, 30, 'keyboard.jpg'),
            ('Laptop', 'laptop', 'electronics',
             'Lightweight laptop for work and everyday use.', 899.99, 12, 'laptop.jpg'),
            ('Oxford Shirt', 'oxford-shirt', 'clothing',
             '100% cotton Oxford shirt, button-down collar.', 45.00, 50, 'shirt.jpg'),
            ('Slim Chinos', 'slim-chinos', 'clothing',
             'Modern slim-fit stretch cotton chinos.', 59.99, 40, 'chinos.jpg'),
            ('Atomic Habits', 'atomic-habits', 'books',
             'Build good habits and break bad ones.', 16.99, 80, 'book.jpg'),
            ('Ergonomic Chair', 'ergonomic-chair', 'home-garden',
             'Fully adjustable ergonomic office chair.', 349.99, 8, 'chair.jpg'),
            ('Yoga Mat', 'yoga-mat', 'sports',
             'Extra-thick non-slip yoga mat with carry strap.', 34.99, 60, 'yogamat.jpg'),
        ]

        # Folder where you drop your raw image files (backend/seed_images/)
        # __file__ = backend/store/management/commands/seed_data.py
        # go up 4 levels to reach backend/, then into seed_images/
        commands_dir = os.path.dirname(__file__)
        management_dir = os.path.dirname(commands_dir)
        store_dir = os.path.dirname(management_dir)
        backend_dir = os.path.dirname(store_dir)
        image_dir = os.path.join(backend_dir, 'seed_images')

        for name, slug, cat, desc, price, stock, image_filename in products:
            p, created = Product.objects.get_or_create(slug=slug, defaults={
                'name': name, 'category': cat_objs[cat],
                'description': desc, 'price': price, 'stock': stock, 'is_active': True
            })
            status = 'Created' if created else 'Exists'

            # Attach image if not already set and the source file exists
            if not p.image:
                image_path = os.path.join(image_dir, image_filename)
                if os.path.exists(image_path):
                    with open(image_path, 'rb') as f:
                        p.image.save(image_filename, File(f), save=True)
                    status += ' + image attached'
                else:
                    status += f' (no image found: seed_images/{image_filename})'

            self.stdout.write(f"  {status}: {name}")

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@shopnest.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('  Admin created: admin / admin123'))

        self.stdout.write(self.style.SUCCESS('\n✅ Done!'))