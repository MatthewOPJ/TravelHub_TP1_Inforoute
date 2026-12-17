"""
URL configuration for travelhub project.
"""
from django.contrib import admin
from django.urls import include, path
from django.views.decorators.csrf import csrf_exempt
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from accounts.graphql_views import JWTGraphQLView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("trips.urls")),
    path("api/auth/", include("accounts.urls")),
    path("api/integrations/", include("integrations.urls")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("graphql/", csrf_exempt(JWTGraphQLView.as_view(graphiql=True))),
]
