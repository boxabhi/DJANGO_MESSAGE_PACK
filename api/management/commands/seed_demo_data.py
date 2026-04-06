from decimal import Decimal

from django.core.management.base import BaseCommand

from api.models import Product


class Command(BaseCommand):
    help = 'Seed demo product data'

    def handle(self, *args, **options):
        demo_products = [
            {
                'name': 'Notebook',
                'description': 'A ruled notebook for daily notes',
                'price': Decimal('3.99'),
                'quantity': 120,
            },
            {
                'name': 'Wireless Mouse',
                'description': 'Compact Bluetooth mouse',
                'price': Decimal('19.50'),
                'quantity': 45,
            },
            {
                'name': 'Water Bottle',
                'description': '750ml stainless steel bottle',
                'price': Decimal('12.00'),
                'quantity': 60,
            },
        ]

        created_count = 0
        for item in demo_products:
            _, created = Product.objects.get_or_create(
                name=item['name'],
                defaults={
                    'description': item['description'],
                    'price': item['price'],
                    'quantity': item['quantity'],
                },
            )
            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Seed complete. Created {created_count} new product(s).'
            )
        )
