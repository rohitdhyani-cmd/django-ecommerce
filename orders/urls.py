from django.urls import path
from . import views

app_name='orders'
urlpatterns = [
    path("buy_now/<int:product_id>/", views.buy_now, name="buy_now"),
    path("my_orders/", views.my_orders, name="my_orders"),
]