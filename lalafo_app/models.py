from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)
    category_image = models.ImageField()

    def __str__(self):
        return self.category_name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    product_image = models.ImageField()
    price = models.PositiveIntegerField()
    description = models.TextField()
    owner = models.CharField(max_length=32)
    phone_number = PhoneNumberField(region='KG', default='+996')

    def __str__(self):
        return f'{self.category}:{self.product_name}'
