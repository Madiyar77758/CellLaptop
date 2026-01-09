from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("catalog:category", kwargs={"slug": self.slug})


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True)

    image = models.ImageField(upload_to="products/", blank=True, null=True)

    price = models.DecimalField(max_digits=12, decimal_places=2)
    old_price = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    in_stock = models.BooleanField(default=True)

    brand = models.CharField(max_length=120, blank=True)
    cpu = models.CharField(max_length=120, blank=True)
    ram_gb = models.PositiveIntegerField(default=8)
    storage_gb = models.PositiveIntegerField(default=512)
    gpu = models.CharField(max_length=120, blank=True)
    screen_inches = models.DecimalField(max_digits=4, decimal_places=1, default=15.6)

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("catalog:product", kwargs={"slug": self.slug})


from django.db import models

# Create your models here.
