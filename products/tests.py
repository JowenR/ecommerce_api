"""
Run with:  python manage.py test
"""
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Product


class ProductAPITests(APITestCase):
    def test_seed_data_has_at_least_20_products(self):
        self.assertGreaterEqual(Product.objects.count(), 20)

    def test_list_products(self):
        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(response.data["count"], 20)
        self.assertEqual(len(response.data["results"]), 10)  # page size

    def test_product_detail(self):
        product = Product.objects.first()
        response = self.client.get(f"/api/products/{product.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], product.name)
        self.assertEqual(response.data["category_name"], product.category.name)

    def test_filter_by_category(self):
        response = self.client.get("/api/products/?category=books")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        for item in response.data["results"]:
            self.assertEqual(item["category_name"], "Books")

    def test_filter_by_price_range(self):
        response = self.client.get("/api/products/?min_price=1000&max_price=2000")
        for item in response.data["results"]:
            self.assertTrue(1000 <= float(item["price"]) <= 2000)

    def test_search(self):
        response = self.client.get("/api/products/?search=python")
        names = [item["name"] for item in response.data["results"]]
        self.assertIn("Python Crash Course", names)

    def test_anonymous_user_cannot_create(self):
        response = self.client.post("/api/products/", {"name": "Hack"})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_logged_in_user_can_create(self):
        user = User.objects.create_user("tester", password="pass12345")
        self.client.force_authenticate(user)
        category = Category.objects.get(slug="electronics")
        response = self.client.post(
            "/api/products/",
            {"name": "USB-C Cable", "price": "199.00", "stock": 10, "category": category.id},
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["category_name"], "Electronics")

    def test_negative_price_rejected(self):
        user = User.objects.create_user("tester", password="pass12345")
        self.client.force_authenticate(user)
        category = Category.objects.first()
        response = self.client.post(
            "/api/products/",
            {"name": "Bad", "price": "-5.00", "stock": 1, "category": category.id},
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_categories_and_category_products(self):
        response = self.client.get("/api/categories/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 5)
        cat = Category.objects.get(slug="books")
        response = self.client.get(f"/api/categories/{cat.id}/products/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 5)
