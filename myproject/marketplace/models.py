from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('electronics', 'Электроника'),
        ('clothes', 'Одежда'),
        ('books', 'Книги'),
        ('other', 'Другое'),
    ]

    name = models.CharField('Название товара', max_length=200)
    category = models.CharField('Категория', max_length=20, choices=CATEGORY_CHOICES)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return self.name
