from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('about/', views.about_view, name='about'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_cart_view, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_cart_view, name='remove_from_cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('order-success/<int:order_id>/', views.order_success_view, name='order_success'),
    path('dashboard/orders/', views.dashboard_orders_view, name='dashboard_orders'),
]
