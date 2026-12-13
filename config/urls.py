from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from catalog import views

urlpatterns = [path('admin/',
    admin.site.urls),
    path('',
        views.home,
        name='home'),
    path('restaurant/<slug:slug>/',
        views.restaurant_detail,
        name='restaurant_detail'),
    path('product/<int:pk>/',
        views.product_detail,
        name='product_detail'),
    path('cart/',
        views.cart_detail,
        name='cart_detail'),
    path('cart/add/<int:pk>/',
        views.cart_add,
        name='cart_add'),
    path('cart/remove/<int:pk>/',
        views.cart_remove,
        name='cart_remove'),
    path('cart/update/<int:pk>/',
        views.cart_update,
        name='cart_update'),
    path('accounts/',
        include('accounts.urls')),
    path('orders/',
        include('orders.urls'))]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
