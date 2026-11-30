from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Product
from .services import DuplicateOrderError, OrderService, OutOfStockError

User = get_user_model()


class OrderServiceTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="buyer", password="password123")
        self.product = Product.objects.create(name="Keyboard", stock=5, price=100.00)

    def test_create_order_reduces_stock(self):
        order = OrderService.create_order(
            user=self.user, product_id=self.product.id, quantity=3, idempotency_key="k1"
        )
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 2)
        self.assertEqual(order.total_amount, 300.00)

    def test_duplicate_idempotency_key_raises_error(self):
        OrderService.create_order(
            user=self.user, product_id=self.product.id, quantity=3, idempotency_key="k1"
        )
        with self.assertRaises(DuplicateOrderError):
            OrderService.create_order(
                user=self.user, product_id=self.product.id, quantity=3, idempotency_key="k1"
            )

    def test_out_of_stock_keeps_stock_unchanged(self):
        with self.assertRaises(OutOfStockError):
            OrderService.create_order(
                user=self.user, product_id=self.product.id, quantity=10, idempotency_key="k2"
            )
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 5)