from dataclasses import dataclass


@dataclass
class Order:
    order_id: int
    sample_name: str
    customer: str
    quantity: int
    status: str = "RESERVED"


class OrderRepository:
    """주문 데이터를 메모리에 보관하는 Model 계층."""

    def __init__(self):
        self._orders = []
        self._next_id = 1

    def add(self, sample_name, customer, quantity):
        order = Order(self._next_id, sample_name, customer, quantity)
        self._orders.append(order)
        self._next_id += 1
        return order

    def all(self):
        return list(self._orders)

    def find(self, order_id):
        return next((o for o in self._orders if o.order_id == order_id), None)

    def delete(self, order_id):
        order = self.find(order_id)
        if order:
            self._orders.remove(order)
        return order
