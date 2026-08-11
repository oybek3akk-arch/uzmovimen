from django.test import SimpleTestCase
from django.urls import reverse


class RegisterPageTests(SimpleTestCase):
    def test_register_page_is_available(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
