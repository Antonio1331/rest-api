from django.urls import path
from .views import ManufacturerAPIView, CarAPIView

urlpatterns = [
    path('manufacturers/', ManufacturerAPIView.as_view(), name='manufacturer-list'),
    path('manufacturers/<int:pk>/', ManufacturerAPIView.as_view(), name='manufacturer-detail'),
    path('cars/', CarAPIView.as_view(), name='car-list'),
    path('cars/<int:pk>/', CarAPIView.as_view(), name='car-detail'),
]
