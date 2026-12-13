from decimal import Decimal

from django.db import models
from django.core.validators import MinValueValidator


class Restaurant(models.Model):
    name = models.CharField('Название',max_length=140,unique=True)
    slug = models.SlugField('Адрес страницы',unique=True)
    description = models.TextField('Описание',blank=True)
    cuisine = models.CharField('Кухня',max_length=80)
    address = models.CharField('Адрес',max_length=200,blank=True)
    image_url = models.URLField('Фото',blank=True)
    delivery_fee = models.DecimalField('Стоимость доставки',
        max_digits=7,
        decimal_places=2,
        default=Decimal('150.00'),
        validators=[MinValueValidator(0)])
    is_active = models.BooleanField('Работает',default=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Ресторан'
        verbose_name_plural = 'Рестораны'

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField('Название',max_length=100,unique=True)
    description = models.CharField('Описание',max_length=250,blank=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name

class Product(models.Model):
    restaurant = models.ForeignKey(Restaurant,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name='Ресторан')
    category = models.ForeignKey(Category,
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name='Категория')
    name = models.CharField('Название блюда',max_length=150)
    description = models.TextField('Описание',blank=True)
    price = models.DecimalField('Цена',
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))])
    image_url = models.URLField('Фото блюда',blank=True)
    is_active = models.BooleanField('Доступно',default=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Блюдо'
        verbose_name_plural = 'Блюда'

    def __str__(self):
        return self.name
