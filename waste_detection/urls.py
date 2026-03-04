from django.urls import path
from .views import UploadView, ResultView

app_name = 'waste_detection'

urlpatterns = [
    path('upload/', UploadView.as_view(), name='upload'),
    path('result/<int:pk>/', ResultView.as_view(), name='result'),
]
