from django.contrib import admin
from .models import Product, Blog, ContactMessage

admin.site.register(Product)
admin.site.register(Blog)
admin.site.register(ContactMessage)