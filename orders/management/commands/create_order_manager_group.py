from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Создаёт группу менеджеров с доступом только к просмотру и обработке заказов.'

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name='Менеджеры заказов')
        permissions = Permission.objects.filter(
            content_type__app_label='orders',
            codename__in=('view_order', 'change_order', 'view_orderitem'),
        )
        if permissions.count() != 3:
            self.stderr.write(self.style.ERROR(
                'Не найдены разрешения заказов. Сначала выполните python manage.py migrate.'
            ))
            return
        group.permissions.set(permissions)
        action = 'создана' if created else 'обновлена'
        self.stdout.write(self.style.SUCCESS(
            f'Группа «{group.name}» {action}. Доступ: просмотр заказов и изменение их статуса.'
        ))
