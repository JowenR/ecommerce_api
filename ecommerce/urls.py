from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    # Visiting the site root takes you straight to the API.
    path("", RedirectView.as_view(url="/api/", permanent=False)),
    path("admin/", admin.site.urls),
    path("api/", include("products.urls")),
    # Adds "Log in" / "Log out" links to the browsable API.
    path("api-auth/", include("rest_framework.urls")),
]
