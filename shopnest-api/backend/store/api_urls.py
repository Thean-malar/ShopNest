from django.urls import path
from . import api_views as v

urlpatterns = [
    # Auth
    path('auth/register/', v.RegisterView.as_view(), name='api_register'),
    path('auth/login/',    v.LoginView.as_view(),    name='api_login'),
    path('auth/logout/',   v.LogoutView.as_view(),   name='api_logout'),
    path('auth/me/',       v.MeView.as_view(),       name='api_me'),

    # Catalog
    path('categories/',              v.CategoryListView.as_view(),  name='api_categories'),
    path('products/',                v.ProductListView.as_view(),   name='api_products'),
    path('products/<slug:slug>/',    v.ProductDetailView.as_view(), name='api_product_detail'),

    # Cart
    path('cart/',                       v.CartView.as_view(),       name='api_cart'),
    path('cart/add/<int:product_id>/',  v.CartAddView.as_view(),    name='api_cart_add'),
    path('cart/update/<int:item_id>/',  v.CartUpdateView.as_view(), name='api_cart_update'),

    # Orders
    path('checkout/',               v.CheckoutView.as_view(),   name='api_checkout'),
    path('orders/',                 v.OrderListView.as_view(),  name='api_orders'),
    path('orders/<int:order_id>/',  v.OrderDetailView.as_view(), name='api_order_detail'),
]
