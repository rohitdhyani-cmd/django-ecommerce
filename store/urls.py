from django.urls import path
from store import views as store_view

urlpatterns = [
    path('', store_view.home, name='home'),
    path('category/<int:id>/', store_view.category_products, name='category_products'),
    path('product/<int:id>/', store_view.product_detail, name='product_detail'),
    path('about/', store_view.about, name='about'),
    path('contact/', store_view.contact, name='contact'),
    
]