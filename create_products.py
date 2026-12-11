from shop.models import Product

items = [
    ("Basic T-Shirt", "Comfortable cotton t-shirt", 9.99, "/static/shop/images/tshirt.svg"),
    ("Denim Jeans", "Classic blue jeans", 39.99, "/static/shop/images/jeans.svg"),
    ("Sneakers", "Lightweight running shoes", 59.99, "/static/shop/images/sneaker.svg"),
    ("Coffee Mug", "12oz ceramic mug", 7.50, "/static/shop/images/mug.svg"),
    ("Notebook", "Hardcover notebook, 200 pages", 12.00, "/static/shop/images/notebook.svg"),
]

for title, desc, price, image in items:
    Product.objects.update_or_create(
        title=title,
        defaults={
            'description': desc,
            'price': price,
            'image_url': image,
        }
    )

print('Sample products added. Total products:', Product.objects.count())
