"""test_b2b URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from rest_framework import permissions

from apps.core.swagger import CustomSchemaGenerator

urlpatterns = [
    path("_status/", include("health_check.urls")),
]

# API URLs
urlpatterns += [
    path("api/v1/wallets/", include("apps.wallets.api.urls")),
    path("api/", include("config.api_router")),
]

if not settings.DISABLE_ADMIN_PANEL:
    urlpatterns = [path(settings.ADMIN_URL, admin.site.urls)] + urlpatterns
if settings.DEBUG:
    # This allows the error pages to be debugged during development, just visit
    # these url in browser to see how these error pages look like.
    if "debug_toolbar" in settings.INSTALLED_APPS:
        import debug_toolbar  # noqa E0401

        urlpatterns = [path("__debug__/", include(debug_toolbar.urls))] + urlpatterns

        if settings.MEDIA_URL.startswith("/"):
            urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.SWAGGER_ENABLED:
    # Swagger
    from drf_yasg import openapi  # noqa E0401
    from drf_yasg.views import get_schema_view  # noqa E0401

    USE_X_FORWARDED_HOST = True
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    schema_view = get_schema_view(
        openapi.Info(
            title="Test B2B API",
            default_version="v1",
            description="Provides API documentation for the Test B2B application.",
            terms_of_service="https://www.google.com/policies/terms/",
            contact=openapi.Contact(email="contact@snippets.local"),
            license=openapi.License(name="BSD License"),
        ),
        public=True,
        permission_classes=(permissions.AllowAny,),
        generator_class=CustomSchemaGenerator,
    )

    urlpatterns += [
        re_path(
            r"^swagger(?P<format>\.json|\.yaml)$",
            schema_view.without_ui(cache_timeout=0),
            name="schema-json",
        ),
        re_path(
            r"^swagger/$",
            schema_view.with_ui("swagger", cache_timeout=0),
            name="schema-swagger-ui",
        ),
        re_path(
            r"^redoc/$",
            schema_view.with_ui("redoc", cache_timeout=0),
            name="schema-redoc",
        ),
    ]
