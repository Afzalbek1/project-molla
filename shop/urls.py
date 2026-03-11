from django.urls import path
from .views import home, blog, contact, blog_detail, product_detail
from .views import register
from .views import shop

urlpatterns = [
    path('', home, name='home'),
    path('blog/', blog, name='blog'),
    path('blog/<int:id>/', blog_detail, name='blog_detail'),
    path('contact/', contact, name='contact'),
    path('product/<int:id>/', product_detail, name='product_detail'),
    path('register/', register, name='register'),
    path('shop/', shop, name='shop'),
]