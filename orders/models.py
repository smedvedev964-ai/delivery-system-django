from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models

from catalog.models import Product


class Order(models.Model):
    class Status(models.TextChoices):
        NEW = ('new', 'Новый')
        ACCEPTED = ('accepted', 'Принят')
        DELIVERED = ('delivered', 'Доставлен')
        CANCELLED = ('cancelled', 'Отменён')

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
        related_name='orders', verbose_name='Клиент'
    )
    # ManyToMany реализована через OrderItem: у каждой позиции есть количество и цена.
    products = models.ManyToManyField(
        Product, through='OrderItem', related_name='orders', verbose_name='Блюда'
    )
    delivery_address = models.CharField('Адрес доставки', max_length=250)
    comment = models.TextField('Комментарий', blank=True)
    subtotal = models.DecimalField('Стоимость блюд', max_digits=10, decimal_places=2,
                                   validators=[MinValueValidator(Decimal('0.00'))])
    delivery_fee = models.DecimalField('Стоимость доставки', max_digits=8, decimal_places=2,
                                       default=Decimal('0.00'),
                                       validators=[MinValueValidator(Decimal('0.00'))])
    total = models.DecimalField('Итого', max_digits=10, decimal_places=2,
                                validators=[MinValueValidator(Decimal('0.00'))])
    status = models.CharField('Статус', max_length=20, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField('Создан', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

    def __str__(self):
        return f'Заказ №{self.pk}'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='Заказ')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='order_items', verbose_name='Блюдо')
    quantity = models.PositiveIntegerField('Количество', validators=[MinValueValidator(1)])
    price = models.DecimalField('Цена на момент заказа', max_digits=8, decimal_places=2,
                                validators=[MinValueValidator(Decimal('0.00'))])

    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказа'
        constraints = [models.UniqueConstraint(fields=['order', 'product'], name='unique_product_per_order')]

    @property
    def line_total(self):
        return self.price * self.quantity

    def __str__(self):
        return f'{self.product} × {self.quantity}'
