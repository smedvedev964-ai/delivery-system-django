from django.conf import settings
from django.db import migrations, models
import django.core.validators

import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('catalog',
            '0001_initial')]
    operations = [migrations.CreateModel(name='Order',
        fields=[('id',
            models.BigAutoField(auto_created=True,
                primary_key=True,
                serialize=False,
                verbose_name='ID')),
            ('delivery_address',
                models.CharField(max_length=250,
                    verbose_name='Адрес доставки')),
            ('comment',
                models.TextField(blank=True,
                    verbose_name='Комментарий')),
            ('total',
                models.DecimalField(decimal_places=2,
                    max_digits=10,
                    validators=[django.core.validators.MinValueValidator(0)],
                    verbose_name='Итого')),
            ('status',
                models.CharField(choices=[('new',
                    'Новый'),
                    ('accepted',
                        'Принят'),
                    ('delivered',
                        'Доставлен')],
                    default='new',
                    max_length=20,
                    verbose_name='Статус')),
            ('created_at',
                models.DateTimeField(auto_now_add=True,
                    verbose_name='Создан')),
            ('customer',
                models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                    related_name='orders',
                    to=settings.AUTH_USER_MODEL,
                    verbose_name='Клиент')),
            ('products',
                models.ManyToManyField(related_name='orders',
                    to='catalog.product',
                    verbose_name='Блюда'))],
        options={'ordering': ['-created_at'],
            'verbose_name': 'Заказ',
            'verbose_name_plural': 'Заказы'})]
