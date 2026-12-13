from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AccountTests(TestCase):
    def test_registration_creates_user_and_logs_them_in(self):
        response = self.client.post(reverse('accounts:register'), {
            'username': 'newuser', 'email': 'new@example.com',
            'password1': 'ComplexPass123!', 'password2': 'ComplexPass123!',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(get_user_model().objects.filter(username='newuser').exists())
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_duplicate_email_is_rejected(self):
        get_user_model().objects.create_user(
            username='existing', email='same@example.com', password='ComplexPass123!'
        )
        response = self.client.post(reverse('accounts:register'), {
            'username': 'another', 'email': 'SAME@example.com',
            'password1': 'ComplexPass123!', 'password2': 'ComplexPass123!',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(get_user_model().objects.filter(username='another').exists())
