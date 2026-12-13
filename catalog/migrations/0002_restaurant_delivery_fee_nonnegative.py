from django.db import migrations, models
import django.core.validators


class Migration(migrations.Migration):
    dependencies = [('catalog', '0001_initial')]

    operations = [
        migrations.AlterField(
            model_name='restaurant',
            name='delivery_fee',
            field=models.DecimalField(
                decimal_places=2,
                default=3,
                max_digits=7,
                validators=[django.core.validators.MinValueValidator(0)],
                verbose_name='Стоимость доставки',
            ),
        ),
    ]
