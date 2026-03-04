from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # core pages
    path('', include('wasteapp.urls')),
    path('accounts/', include('users.urls', namespace='users')),
    path('waste/', include('waste_detection.urls', namespace='waste_detection')),

    # future API paths
    path('api/', include('rest_framework.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
