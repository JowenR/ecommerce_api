from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    """
    Product categories.

    GET /api/categories/                 list all categories
    GET /api/categories/{id}/            one category
    GET /api/categories/{id}/products/   products in that category
    """

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    search_fields = ["name", "description"]
    ordering_fields = ["name"]

    @action(detail=True, methods=["get"])
    def products(self, request, pk=None):
        category = self.get_object()
        queryset = category.products.select_related("category")
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = ProductSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        return Response(ProductSerializer(queryset, many=True).data)


class ProductViewSet(viewsets.ModelViewSet):
    """
    Products in the store.

    Filters (combine freely):
      ?search=phone          search name, description and brand
      ?category=electronics  filter by category slug or id
      ?min_price=100&max_price=500
      ?available=true        only products in stock / for sale
      ?ordering=price        sort by price, rating, name or created_at
                             (prefix with - for descending, e.g. -rating)
    """

    serializer_class = ProductSerializer
    search_fields = ["name", "description", "brand"]
    ordering_fields = ["price", "rating", "name", "created_at", "stock"]

    def get_queryset(self):
        queryset = Product.objects.select_related("category")
        params = self.request.query_params

        category = params.get("category")
        if category:
            if category.isdigit():
                queryset = queryset.filter(category_id=category)
            else:
                queryset = queryset.filter(category__slug=category)

        min_price = params.get("min_price")
        if min_price:
            try:
                queryset = queryset.filter(price__gte=float(min_price))
            except ValueError:
                pass

        max_price = params.get("max_price")
        if max_price:
            try:
                queryset = queryset.filter(price__lte=float(max_price))
            except ValueError:
                pass

        available = params.get("available")
        if available is not None:
            if available.lower() in ("true", "1", "yes"):
                queryset = queryset.filter(is_available=True, stock__gt=0)
            elif available.lower() in ("false", "0", "no"):
                queryset = queryset.exclude(is_available=True, stock__gt=0)

        return queryset
