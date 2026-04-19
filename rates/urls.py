from django.urls import path
from .views import ConvertView, LatestRatesView, RateHistoryView, RefreshRatesView

urlpatterns = [
    path('api/rates/latest/', LatestRatesView.as_view()),
    path('api/rates/history/', RateHistoryView.as_view()),
    path('api/rates/convert/', ConvertView.as_view()),
    path('api/rates/refresh/', RefreshRatesView.as_view()),
]