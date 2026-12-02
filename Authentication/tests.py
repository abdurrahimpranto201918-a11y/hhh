from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse


class AuthenticationTests(TestCase):
    def test_valid_credentials_log_user_in(self):
        user = get_user_model().objects.create_user(
            username='shopper',
            password='strong-test-password',
        )

        response = self.client.post(
            reverse('auth'),
            {'username': user.username, 'password': 'strong-test-password'},
        )

        self.assertRedirects(response, reverse('home'))
        self.assertEqual(int(self.client.session['_auth_user_id']), user.pk)

    def test_invalid_credentials_show_error(self):
        response = self.client.post(
            reverse('auth'),
            {'username': 'unknown', 'password': 'wrong-password'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'ভুল ইউজারনেম বা পাসওয়ার্ড')
