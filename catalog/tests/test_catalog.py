from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from catalog.forms import ProductForm
from catalog.models import Category, Product, Restaurant


class CatalogTests(TestCase):
    def setUp(self):
        self.restaurant = Restaurant.objects.create(
            name='Тестовый ресторан', slug='test-restaurant', cuisine='Итальянская',
            delivery_fee=Decimal('4.00'), is_active=True,
        )
        self.category = Category.objects.create(name='Пицца')
        self.product = Product.objects.create(
            restaurant=self.restaurant, category=self.category,
            name='Маргарита', description='Классическая пицца',
            price=Decimal('10.00'), is_active=True,
        )

    def test_restaurant_search_and_cuisine_filter(self):
        response = self.client.get(reverse('home'), {'q': 'Тестовый', 'cuisine': 'Итальянская'})
        self.assertContains(response, 'Тестовый ресторан')

    def test_product_search_and_category_filter(self):
        response = self.client.get(
            reverse('restaurant_detail', args=[self.restaurant.slug]),
            {'q': 'Маргарита', 'category': str(self.category.pk)},
        )
        self.assertContains(response, 'Маргарита')

    def test_product_form_rejects_non_positive_price(self):
        form = ProductForm(data={
            'restaurant': self.restaurant.pk, 'category': self.category.pk,
            'name': 'Тест', 'description': '', 'price': '0.00',
            'image_url': '', 'is_active': True,
        })
        self.assertFalse(form.is_valid())
        self.assertIn('price', form.errors)

    def test_product_form_rejects_negative_price(self):
        form = ProductForm(data={
            'restaurant': self.restaurant.pk, 'category': self.category.pk,
            'name': 'Тест', 'description': '', 'price': '-1.00',
            'image_url': '', 'is_active': True,
        })
        self.assertFalse(form.is_valid())
        self.assertIn('price', form.errors)

    def test_guest_can_browse_but_cannot_checkout(self):
        response = self.client.get(reverse('orders:checkout'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)

    def test_cart_rejects_products_from_different_restaurants(self):
        self.client.post(reverse('cart_add', args=[self.product.pk]))
        other = Restaurant.objects.create(name='Другой', slug='other', cuisine='Азиатская')
        other_product = Product.objects.create(
            restaurant=other, category=self.category, name='Роллы', price=Decimal('8.00')
        )
        response = self.client.post(reverse('cart_add', args=[other_product.pk]))
        self.assertRedirects(response, reverse('cart_detail'))
        session = self.client.session
        self.assertEqual(list(session['cart'].keys()), [str(self.product.pk)])

    def test_cart_update_cannot_insert_product_not_already_in_cart(self):
        other = Restaurant.objects.create(name='Другой ресторан', slug='other-cart', cuisine='Азиатская')
        other_product = Product.objects.create(
            restaurant=other, category=self.category, name='Роллы', price=Decimal('8.00')
        )
        response = self.client.post(reverse('cart_update', args=[other_product.pk]), {'quantity': '3'})
        self.assertRedirects(response, reverse('cart_detail'))
        self.assertEqual(self.client.session.get('cart', {}), {})

    def test_staff_can_open_admin_crud_for_restaurants(self):
        User = get_user_model()
        staff = User.objects.create_superuser(username='admin', email='admin@example.com', password='StrongPass123!')
        self.client.force_login(staff)
        response = self.client.get('/admin/catalog/restaurant/add/')
        self.assertEqual(response.status_code, 200)
        response = self.client.post('/admin/catalog/restaurant/add/', {
            'name': 'Создан через Admin', 'slug': 'created-in-admin',
            'description': 'Описание', 'cuisine': 'Европейская',
            'address': 'Центр', 'image_url': '', 'delivery_fee': '2.00',
            'is_active': 'on', '_save': 'Сохранить',
        })
        self.assertEqual(response.status_code, 302)
        created = Restaurant.objects.get(slug='created-in-admin')
        self.assertEqual(self.client.get(f'/admin/catalog/restaurant/{created.pk}/change/').status_code, 200)
