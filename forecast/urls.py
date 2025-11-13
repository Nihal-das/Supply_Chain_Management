from django.urls import path
from . import views

urlpatterns = [
    # Home page
    path('', views.index, name='forecast_index'),

    # JSON prediction endpoint
    path('predict/json/', views.predict_orders, name='predict_orders'),

    # CSV upload prediction endpoint
    path('predict/csv/', views.predict_csv, name='predict_csv'),
]
