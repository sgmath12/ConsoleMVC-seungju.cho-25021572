class OrderController:
    """Model과 View를 연결하고 사용자 입력에 따른 흐름을 제어하는 Controller 계층."""

    def __init__(self, repository, view):
        self.repository = repository
        self.view = view

    def run(self):
        actions = {
            "1": self.create_order,
            "2": self.list_orders,
            "3": self.delete_order,
        }
        while True:
            self.view.show_menu()
            choice = self.view.prompt("선택")
            if choice == "0":
                self.view.show_message("종료합니다.")
                break
            action = actions.get(choice)
            if action is None:
                self.view.show_message("잘못된 선택입니다.")
                continue
            action()

    def create_order(self):
        sample_name = self.view.prompt("시료명")
        customer = self.view.prompt("고객명")
        quantity = self._prompt_int("수량")
        if quantity is None:
            return
        order = self.repository.add(sample_name, customer, quantity)
        self.view.show_message(f"주문 등록 완료 (ID: {order.order_id})")

    def list_orders(self):
        self.view.show_orders(self.repository.all())

    def delete_order(self):
        order_id = self._prompt_int("삭제할 주문 ID")
        if order_id is None:
            return
        order = self.repository.delete(order_id)
        if order:
            self.view.show_message(f"주문 {order_id} 삭제 완료")
        else:
            self.view.show_message("해당 ID의 주문이 없습니다.")

    def _prompt_int(self, label):
        value = self.view.prompt(label)
        if not value.isdigit():
            self.view.show_message("숫자를 입력해주세요.")
            return None
        return int(value)
