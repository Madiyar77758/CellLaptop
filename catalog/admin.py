from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    list_display = ("name", "slug")
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_display = ("title", "category", "price", "in_stock", "created_at")
    list_filter = ("category", "in_stock", "brand")
    search_fields = ("title", "brand", "cpu", "gpu")


from django.contrib import admin

# Register your models here.
