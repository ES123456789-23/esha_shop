from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('best-collection/', views.best_collection, name='best_collection'),
    path('order/<int:product_id>/', views.place_order, name='place_order'),
]
