import sys

from model.order import OrderRepository
from view.console_view import ConsoleView
from controller.order_controller import OrderController


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdin.reconfigure(encoding="utf-8")
    repository = OrderRepository()
    view = ConsoleView()
    controller = OrderController(repository, view)
    controller.run()


if __name__ == "__main__":
    main()
