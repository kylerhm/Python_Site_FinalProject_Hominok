from django.contrib import admin
from .models import Category, Ad


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "price", "location", "is_approved", "is_active", "created_at")
    list_filter = ("is_approved", "is_active", "category", "created_at")
    search_fields = ("title", "description", "location")
    readonly_fields = ("created_at", "updated_at")
    date_hierarchy = "created_at"
