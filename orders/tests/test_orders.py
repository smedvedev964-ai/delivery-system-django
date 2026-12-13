from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from catalog.models import Category, Product, Restaurant
from orders.models import Order, OrderItem


class OrderFlowTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username='buyer', password='StrongPass123!')
        self.other_user = User.objects.create_user(username='other', password='StrongPass123!')
        self.restaurant = Restaurant.objects.create(
            name='Ресторан', slug='restaurant', cuisine='Европейская',
            delivery_fee=Decimal('150.00'),
        )
        self.category = Category.objects.create(name='Основное')
        self.product = Product.objects.create(
            restaurant=self.restaurant, category=self.category,
            name='Паста', price=Decimal('1200.00'),
        )
        self.client.force_login(self.user)
        session = self.client.session
        session['cart'] = {str(self.product.pk): 2}
        session.save()

    def test_checkout_creates_order_items_and_clears_cart(self):
        response = self.client.post(reverse('orders:checkout'), {
            'delivery_address': 'Брянск, улица Ленина, дом 10',
            'comment': 'Позвонить при доставке',
        })
        order = Order.objects.get(customer=self.user)
        item = OrderItem.objects.get(order=order)
        self.assertRedirects(response, reverse('orders:success', args=[order.pk]))
        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.price, Decimal('1200.00'))
        self.assertEqual(order.subtotal, Decimal('2400.00'))
        self.assertEqual(order.delivery_fee, Decimal('150.00'))
        self.assertEqual(order.total, Decimal('2550.00'))
        self.assertEqual(self.client.session['cart'], {})

    def test_order_history_only_shows_current_users_orders(self):
        own = Order.objects.create(
            customer=self.user, delivery_address='Мой адрес', subtotal=10,
            delivery_fee=0, total=10,
        )
        Order.objects.create(
            customer=self.other_user, delivery_address='Чужой адрес', subtotal=20,
            delivery_fee=0, total=20,
        )
        response = self.client.get(reverse('orders:mine'))
        self.assertContains(response, f'ЗАКАЗ №{own.pk}')
        self.assertNotContains(response, 'Чужой адрес')

    def test_checkout_rejects_short_address(self):
        response = self.client.post(reverse('orders:checkout'), {
            'delivery_address': 'Дом', 'comment': '',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Order.objects.filter(customer=self.user).exists())

    def test_order_admin_keeps_order_totals_read_only(self):
        from django.contrib import admin
        from orders.admin import OrderAdmin
        model_admin = OrderAdmin(Order, admin.site)
        self.assertIn('total', model_admin.readonly_fields)
        self.assertIn('subtotal', model_admin.readonly_fields)
        self.assertIn('delivery_fee', model_admin.readonly_fields)

    def test_user_cannot_open_another_users_success_page(self):
        чужой = Order.objects.create(
            customer=self.other_user, delivery_address='Чужой адрес',
            subtotal=1, delivery_fee=0, total=1,
        )
        response = self.client.get(reverse('orders:success', args=[чужой.pk]))
        self.assertEqual(response.status_code, 404)


class OrderManagerPermissionTests(TestCase):
    def test_order_manager_group_has_only_order_permissions(self):
        from django.contrib.auth.models import Group
        from django.core.management import call_command

        call_command('create_order_manager_group')
        group = Group.objects.get(name='Менеджеры заказов')
        codenames = set(group.permissions.values_list('codename', flat=True))
        self.assertEqual(codenames, {'view_order', 'change_order', 'view_orderitem'})

    def test_manager_can_open_orders_but_not_catalog_admin(self):
        from django.contrib.auth.models import Group
        from django.core.management import call_command

        call_command('create_order_manager_group')
        group = Group.objects.get(name='Менеджеры заказов')
        manager = get_user_model().objects.create_user(
            username='manager', password='StrongPass123!', is_staff=True
        )
        manager.groups.add(group)
        self.client.force_login(manager)

        orders_response = self.client.get('/admin/orders/order/')
        catalog_response = self.client.get('/admin/catalog/restaurant/')
        self.assertEqual(orders_response.status_code, 200)
        self.assertEqual(catalog_response.status_code, 403)
