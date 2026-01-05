from django.urls import path
from .views import FruitPredictionView

urlpatterns = [
    path('predict/', FruitPredictionView.as_view(), name='fruit-predict'),
]
