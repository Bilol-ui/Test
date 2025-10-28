
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularSwaggerView
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    path('admin/', admin.site.urls),
path('api/', include('apps.urls')),
    path('api/login/', obtain_auth_token, name='api_token_auth'),
path('api/v1/', include('apps.urls')),
]
