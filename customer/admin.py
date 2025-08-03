from django.contrib import admin
from .models import Customer  # ou o nome correto do seu modelo

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ["id", "first_name", "last_name", "email"]

