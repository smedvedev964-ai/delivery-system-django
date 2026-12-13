from decimal import Decimal
from django.db import migrations, models
import django.core.validators
import django.db.models.deletion


def copy_existing_order_products(apps, schema_editor):
    Order = apps.get_model('orders', 'Order')
    OrderItem = apps.get_model('orders', 'OrderItem')
    for order in Order.objects.all().iterator():
        products = list(order.products.all())
        for product in products:
            OrderItem.objects.get_or_create(
                order_id=order.pk,
                product_id=product.pk,
                defaults={'quantity': 1, 'price': product.price},
            )
        order.subtotal = order.total
        order.delivery_fee = Decimal('0.00')
        order.save(update_fields=['subtotal', 'delivery_fee'])


class Migration(migrations.Migration):
    dependencies = [
        ('catalog', '0002_restaurant_delivery_fee_nonnegative'),
        ('orders', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='order', name='subtotal',
            field=models.DecimalField(default=Decimal('0.00'), max_digits=10, decimal_places=2,
                                     validators=[django.core.validators.MinValueValidator(Decimal('0.00'))],
                                     verbose_name='Стоимость блюд'),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='order', name='delivery_fee',
            field=models.DecimalField(default=Decimal('0.00'), max_digits=8, decimal_places=2,
                                     validators=[django.core.validators.MinValueValidator(Decimal('0.00'))],
                                     verbose_name='Стоимость доставки'),
        ),
        migrations.CreateModel(
            name='OrderItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('quantity', models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)], verbose_name='Количество')),
                ('price', models.DecimalField(max_digits=8, decimal_places=2,
                    validators=[django.core.validators.MinValueValidator(Decimal('0.00'))], verbose_name='Цена на момент заказа')),
                ('order', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='orders.order', verbose_name='Заказ')),
                ('product', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='order_items', to='catalog.product', verbose_name='Блюдо')),
            ],
            options={'verbose_name': 'Позиция заказа', 'verbose_name_plural': 'Позиции заказа'},
        ),
        migrations.RunPython(copy_existing_order_products, migrations.RunPython.noop),
        migrations.RemoveField(model_name='order', name='products'),
        migrations.AddField(
            model_name='order', name='products',
            field=models.ManyToManyField(related_name='orders', through='orders.OrderItem', to='catalog.product', verbose_name='Блюда'),
        ),
        migrations.AddConstraint(
            model_name='orderitem',
            constraint=models.UniqueConstraint(fields=('order', 'product'), name='unique_product_per_order'),
        ),
    ]
