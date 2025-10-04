from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']
        db_table = 'shop_category'
        managed = False

    def __str__(self):
        return self.name


class Product(models.Model):
    MATERIAL_CHOICES = [
        ('Silver', 'Silver'),
        ('Gold', 'Gold'),
        ('Rose Gold', 'Rose Gold'),
        ('Platinum', 'Platinum'),
        ('Diamond', 'Diamond'),
    ]

    STYLE_CHOICES = [
        ('Classic', 'Classic'),
        ('Modern', 'Modern'),
        ('Daily Wear', 'Daily Wear'),
        ('Wedding', 'Wedding'),
        ('Engagement', 'Engagement'),
    ]

    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    material = models.CharField(max_length=50, choices=MATERIAL_CHOICES, default='Silver')
    style = models.CharField(max_length=50, choices=STYLE_CHOICES, default='Classic')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    stock = models.PositiveIntegerField(default=0)
    review_count = models.PositiveIntegerField(default=0)
    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    weight = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    dimensions = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'shop_product'
        managed = False

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/')
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    class Meta:
        ordering = ['-is_primary', 'created_at']
        db_table = 'shop_productimage'
        managed = False

    def __str__(self):
        return f"{self.product.name} - Image {self.id}"


