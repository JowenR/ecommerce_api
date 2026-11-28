from django.contrib import admin

from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "brand", "price", "stock", "rating", "is_available"]
    list_filter = ["category", "is_available"]
    search_fields = ["name", "brand", "description"]
    list_editable = ["price", "stock", "is_available"]
