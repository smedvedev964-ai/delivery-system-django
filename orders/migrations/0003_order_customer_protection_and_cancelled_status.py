from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('orders', '0002_order_items_and_totals'),
    ]

    operations = [
        migrations.AlterField(
            model_name='order',
            name='customer',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                related_name='orders', to=settings.AUTH_USER_MODEL, verbose_name='Клиент'
            ),
        ),
        migrations.AlterField(
            model_name='order',
            name='status',
            field=models.CharField(
                choices=[('new', 'Новый'), ('accepted', 'Принят'),
                         ('delivered', 'Доставлен'), ('cancelled', 'Отменён')],
                default='new', max_length=20, verbose_name='Статус'
            ),
        ),
    ]
