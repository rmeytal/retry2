from typing import Callable
import random
import functools

def retry(max: int):
    def decorator(f: Callable) -> Callable:
        @functools.wraps(f)
        def wrapper(*args, **kwargs):
            for x in range(max):
                ret = f(*args, **kwargs)
                if ret is not None:
                    return ret
            return None
        return wrapper
    return decorator

@retry(5)
def return_three():
    i = random.randint(1, 10)
    print("i", i)
    if i == 3:
        return i
    return None

if __name__ == "__main__":
    return_three()