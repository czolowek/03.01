from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('basket/', views.my_basket),
    path('add/<int:product_id>/', views.add_to_basket),
    path('basket-plus/<int:product_id>/', views.basket_plus),
    path('basket-minus/<int:product_id>/', views.basket_minus),
]
