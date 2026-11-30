from django.db import IntegrityError, transaction
from .models import Order, Product


class OutOfStockError(Exception):
    pass


class DuplicateOrderError(Exception):
    pass


class OrderService:
    @staticmethod
    def create_order(*, user, product_id: int, quantity: int, idempotency_key: str) -> Order:
        try:
            with transaction.atomic():
                if Order.objects.filter(idempotency_key=idempotency_key).exists():
                    raise DuplicateOrderError("This order has already been submitted.")

                product = Product.objects.select_for_update().get(id=product_id)

                if product.stock < quantity:
                    raise OutOfStockError("Not enough stock available.")

                product.stock -= quantity
                product.save(update_fields=["stock"])

                order = Order.objects.create(
                    user=user,
                    product=product,
                    quantity=quantity,
                    total_amount=product.price * quantity,
                    idempotency_key=idempotency_key,
                )

                transaction.on_commit(lambda: print(f"📧 Email queued for Order #{order.id}"))

                return order

        except IntegrityError:
            raise DuplicateOrderError("This order has already been submitted.")