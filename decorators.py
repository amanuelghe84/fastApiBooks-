




from typing import Callable


def greet() -> None:
    print("Hello, Manuel")

def my_decorator(func: Callable[[], None]) -> Callable[..., None]:
    def wrapper() -> None:
        print("Before the function runs")
        func()
        print("After the function runs")

    return wrapper

# func = greet

# decorated_greet = wrapper

decorated_greet = my_decorator(greet)
decorated_greet()