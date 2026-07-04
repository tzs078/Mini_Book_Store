from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):

    role_choice = [
        ('Admin', 'Admin'),
        ('Seller', 'Seller'),
        ('Customer', 'Customer'),
    ]

    full_name = models.CharField(max_length=100,null=True)
    role = models.CharField(max_length=20, choices=role_choice,null=True)

    def __str__(self):
        return self.username


class Category(models.Model):
    category_name = models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.category_name


class Book(models.Model):
    seller = models.ForeignKey(CustomUser, on_delete=models.CASCADE,null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE,null=True)

    book_name = models.CharField(max_length=100,null=True)
    price = models.PositiveIntegerField(null=True)

    def __str__(self):
        return self.book_name


class Order(models.Model):

    customer = models.ForeignKey(CustomUser, on_delete=models.CASCADE,null=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE,null=True)

    quantity = models.PositiveIntegerField(null=True)
    total_price = models.PositiveIntegerField(null=True)

    def __str__(self):
        return f"{self.customer.username} - {self.book.book_name}"