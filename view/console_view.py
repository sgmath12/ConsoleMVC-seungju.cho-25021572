class ConsoleView:
    """사용자 입출력만 담당하는 View 계층. 데이터 가공 로직을 갖지 않는다."""

    def show_menu(self):
        print("\n===== Console MVC POC =====")
        print("[1] 주문 등록")
        print("[2] 주문 목록 조회")
        print("[3] 주문 삭제")
        print("[0] 종료")

    def prompt(self, message):
        return input(f"{message} > ").strip()

    def show_orders(self, orders):
        if not orders:
            print("등록된 주문이 없습니다.")
            return
        print(f"{'ID':<4}{'시료명':<15}{'고객명':<15}{'수량':<6}{'상태':<10}")
        for o in orders:
            print(f"{o.order_id:<4}{o.sample_name:<15}{o.customer:<15}{o.quantity:<6}{o.status:<10}")

    def show_message(self, message):
        print(message)
