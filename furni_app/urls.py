from django.urls import path
from . import views

app_name = "furni_app"   # 👈 quan trọng

urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("shop/", views.ShopListView.as_view(), name="shop"),
    path('shop/create/', views.ShopCreateView.as_view(), name='shop_create'),
    path('shop/<int:pk>/update/', views.ShopUpdateView.as_view(), name='shop_update'),
    path('shop/<int:pk>/', views.ShopDetailView.as_view(), name='shop_detail'),
    path('shop/<int:pk>/delete/', views.ShopDeleteView.as_view(), name='shop_delete'),

    path("about/", views.AboutListView.as_view(), name="about"),
    path("about/<int:pk>/", views.AboutDetailView.as_view(), name="about_detail"),

    path("service/", views.ServiceView.as_view(), name="service"),

    path("blog/", views.BlogListView.as_view(), name="blog"),
    path("blog/<int:pk>/", views.BlogDetailView.as_view(), name="blog_detail"),

    path("contact/", views.ContactView.as_view(), name="contact"),

    path("cart/", views.CartView.as_view(), name="cart"),
    path('cart/delete/<int:pk>/', views.CartItemDeleteView.as_view(), name='cart_delete'),

    path("checkout/", views.CheckoutView.as_view(), name="checkout"),
    path("thankyou/", views.ThankYouView.as_view(), name="thankyou"),
]
