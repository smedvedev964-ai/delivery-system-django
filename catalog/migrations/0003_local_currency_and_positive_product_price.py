from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('catalog', '0002_restaurant_delivery_fee_nonnegative')]

    operations = [
        migrations.AlterField(
            model_name='restaurant',
            name='delivery_fee',
            field=models.DecimalField(
                decimal_places=2, default=Decimal('150.00'), max_digits=7,
                validators=[MinValueValidator(0)], verbose_name='Стоимость доставки'
            ),
        ),
        migrations.AlterField(
            model_name='product',
            name='price',
            field=models.DecimalField(
                decimal_places=2, max_digits=8,
                validators=[MinValueValidator(Decimal('0.01'))],
                verbose_name='Цена'
            ),
        ),
    ]
