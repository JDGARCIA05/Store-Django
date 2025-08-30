from django.test import TestCase
from django.urls import reverse
from .models import Product

class ProductCRUDTests(TestCase):
	def setUp(self):
		self.product = Product.objects.create(
			name="Test Product",
			description="Test Description",
			price=10.00,
			stock=5
		)

	def test_list_view(self):
		response = self.client.get(reverse("lista_productos"))
		self.assertEqual(response.status_code, 200)
		self.assertContains(response, self.product.name)

	def test_detail_view(self):
		response = self.client.get(reverse("detalle_producto", args=[self.product.id]))
		self.assertEqual(response.status_code, 200)
		self.assertContains(response, self.product.name)

	def test_create_view(self):
		response = self.client.post(reverse("crear_producto"), {
			"name": "Nuevo Producto",
			"description": "Nueva descripción",
			"price": 20.00,
			"stock": 10
		})
		self.assertEqual(response.status_code, 302)  # Redirige tras crear
		self.assertTrue(Product.objects.filter(name="Nuevo Producto").exists())

	def test_update_view(self):
		response = self.client.post(reverse("actualizar_producto", args=[self.product.id]), {
			"name": "Producto Actualizado",
			"description": self.product.description,
			"price": self.product.price,
			"stock": self.product.stock
		})
		self.assertEqual(response.status_code, 302)
		self.product.refresh_from_db()
		self.assertEqual(self.product.name, "Producto Actualizado")

	def test_delete_view(self):
		response = self.client.post(reverse("eliminar_producto", args=[self.product.id]))
		self.assertEqual(response.status_code, 302)
		self.assertFalse(Product.objects.filter(id=self.product.id).exists())
from django.test import TestCase

# Create your tests here.
