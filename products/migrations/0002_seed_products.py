"""
Data migration: loads 5 categories and 25 sample products.

It runs automatically with `python manage.py migrate`, so the database is
never empty, locally or on PythonAnywhere.
"""
from decimal import Decimal

from django.db import migrations

CATEGORIES = [
    ("Electronics", "electronics", "Phones, laptops, audio and smart gadgets."),
    ("Clothing", "clothing", "Everyday wear, shoes and accessories."),
    ("Home & Kitchen", "home-kitchen", "Appliances, cookware and home essentials."),
    ("Books", "books", "Bestsellers, programming and self-improvement titles."),
    ("Sports & Outdoors", "sports-outdoors", "Fitness gear and outdoor equipment."),
]

# (name, category slug, brand, price, stock, rating, available, description)
PRODUCTS = [
    # Electronics
    ("Wireless Noise-Cancelling Headphones", "electronics", "SoundMax", "4999.00", 35, "4.6", True,
     "Over-ear Bluetooth headphones with active noise cancellation and 30-hour battery life."),
    ("Smartphone X12 128GB", "electronics", "Nova", "18999.00", 20, "4.4", True,
     "6.5-inch AMOLED display, triple camera and 5000 mAh battery."),
    ("14-inch Ultrabook Laptop", "electronics", "Zentro", "42999.00", 8, "4.5", True,
     "Lightweight laptop with 16GB RAM, 512GB SSD and all-day battery."),
    ("Smartwatch Fit Pro", "electronics", "Pulse", "3499.00", 50, "4.2", True,
     "Fitness tracker with heart-rate monitor, GPS and sleep tracking."),
    ("Portable Bluetooth Speaker", "electronics", "SoundMax", "1899.00", 0, "4.3", False,
     "Waterproof speaker with deep bass and 12-hour playtime."),
    ("10,000 mAh Power Bank", "electronics", "ChargeUp", "899.00", 120, "4.1", True,
     "Slim fast-charging power bank with USB-C and two USB-A ports."),
    # Clothing
    ("Classic Cotton T-Shirt", "clothing", "Basics Co.", "399.00", 200, "4.3", True,
     "Breathable 100% cotton crew-neck tee, available in several colors."),
    ("Slim-Fit Denim Jeans", "clothing", "Indigo", "1299.00", 75, "4.2", True,
     "Stretch denim jeans with a modern slim fit."),
    ("Running Shoes Aero", "clothing", "Stride", "3299.00", 40, "4.7", True,
     "Lightweight running shoes with responsive cushioning."),
    ("Waterproof Rain Jacket", "clothing", "Outbound", "1999.00", 30, "4.4", True,
     "Packable hooded jacket built for the rainy season."),
    ("Leather Belt", "clothing", "Basics Co.", "599.00", 90, "4.0", True,
     "Genuine leather belt with a brushed metal buckle."),
    # Home & Kitchen
    ("Air Fryer 4L", "home-kitchen", "CookEase", "2999.00", 25, "4.6", True,
     "Oil-less air fryer with digital controls and 8 cooking presets."),
    ("Rice Cooker 1.8L", "home-kitchen", "CookEase", "1499.00", 60, "4.5", True,
     "Non-stick rice cooker with keep-warm function and steamer tray."),
    ("Stainless Steel Cookware Set", "home-kitchen", "ChefLine", "4599.00", 15, "4.4", True,
     "10-piece induction-ready pots and pans set."),
    ("Electric Kettle 1.7L", "home-kitchen", "BrewWell", "999.00", 0, "4.2", False,
     "Fast-boil kettle with auto shut-off and boil-dry protection."),
    ("Memory Foam Pillow", "home-kitchen", "DreamRest", "799.00", 80, "4.3", True,
     "Contoured pillow with a removable, washable cover."),
    # Books
    ("Python Crash Course", "books", "No Starch Press", "1850.00", 22, "4.8", True,
     "A hands-on, project-based introduction to programming in Python."),
    ("Django for Beginners", "books", "WelcomeToCode", "1650.00", 18, "4.6", True,
     "Build websites with Python and Django, step by step."),
    ("Atomic Habits", "books", "Avery", "899.00", 55, "4.8", True,
     "A practical guide to building good habits and breaking bad ones."),
    ("Clean Code", "books", "Prentice Hall", "2100.00", 12, "4.7", True,
     "A handbook of agile software craftsmanship."),
    ("The Pragmatic Programmer", "books", "Addison-Wesley", "2250.00", 10, "4.7", True,
     "Timeless advice for becoming a better software developer."),
    # Sports & Outdoors
    ("Yoga Mat 6mm", "sports-outdoors", "FlexFit", "699.00", 100, "4.4", True,
     "Non-slip, extra-thick mat with a carrying strap."),
    ("Adjustable Dumbbell Set 20kg", "sports-outdoors", "IronCore", "3999.00", 14, "4.5", True,
     "Space-saving dumbbells with quick-change weight plates."),
    ("Insulated Water Bottle 1L", "sports-outdoors", "HydroPeak", "749.00", 150, "4.6", True,
     "Keeps drinks cold for 24 hours or hot for 12."),
    ("2-Person Camping Tent", "sports-outdoors", "Outbound", "2799.00", 9, "4.3", True,
     "Lightweight, weather-resistant dome tent that sets up in minutes."),
]


def load_data(apps, schema_editor):
    Category = apps.get_model("products", "Category")
    Product = apps.get_model("products", "Product")

    categories = {}
    for name, slug, description in CATEGORIES:
        categories[slug], _ = Category.objects.get_or_create(
            slug=slug, defaults={"name": name, "description": description}
        )

    for name, cat, brand, price, stock, rating, available, description in PRODUCTS:
        Product.objects.get_or_create(
            name=name,
            defaults={
                "category": categories[cat],
                "brand": brand,
                "price": Decimal(price),
                "stock": stock,
                "rating": Decimal(rating),
                "is_available": available,
                "description": description,
            },
        )


def remove_data(apps, schema_editor):
    Category = apps.get_model("products", "Category")
    Product = apps.get_model("products", "Product")
    Product.objects.filter(name__in=[p[0] for p in PRODUCTS]).delete()
    Category.objects.filter(slug__in=[c[1] for c in CATEGORIES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("products", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(load_data, remove_data),
    ]
