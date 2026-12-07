from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator

from catalog.models import Product

class Order(models.Model):

    class Status(models.TextChoices):
        NEW = ('new','Новый')
        ACCEPTED = ('accepted','Принят')
        DELIVERED = ('delivered','Доставлен')
    customer = models.ForeignKey(settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='orders',
        verbose_name='Клиент')
    products = models.ManyToManyField(Product,
        related_name='orders',
        verbose_name='Блюда')
    delivery_address = models.CharField('Адрес доставки',max_length=250)
    comment = models.TextField('Комментарий',blank=True)
    total = models.DecimalField('Итого',
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)])
    status = models.CharField('Статус',
        max_length=20,
        choices=Status.choices,
        default=Status.NEW)
    created_at = models.DateTimeField('Создан',auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

    def __str__(self):
        return f'Заказ №{self.pk}'
