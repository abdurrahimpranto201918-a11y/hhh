from django.test import TestCase
from django.urls import reverse

from .models import Category, Product


class ProductPageTests(TestCase):
    def test_product_list_renders_products(self):
        category = Category.objects.create(name='গ্যাজেট')
        Product.objects.create(
            category=category,
            name='হেডফোন',
            price='1250.00',
        )

        response = self.client.get(reverse('product'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'হেডফোন')
        self.assertContains(response, '৳1250.00')

    def test_product_list_shows_empty_state(self):
        response = self.client.get(reverse('product'))

        self.assertContains(response, 'কোনো পণ্য পাওয়া যায়নি।')
