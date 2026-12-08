import sys
import time


def timed_output(function):
    def wrapper(*args, **kwargs):
        original_write = sys.stdout.write

        def write_with_timestamp(string_text):
            if string_text == '\n':
                return original_write(string_text)
            timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
            return original_write(f'[{timestamp}]: {string_text}')

        sys.stdout.write = write_with_timestamp
        try:
            return function(*args, **kwargs)
        finally:
            sys.stdout.write = original_write

    return wrapper


@timed_output
def print_greeting(name):
    print(f'Hello, {name}!')


def redirect_output(filepath):
    def decorator(function):
        def wrapper(*args, **kwargs):
            original_stdout = sys.stdout
            with open(filepath, 'w') as file:
                sys.stdout = file
                try:
                    return function(*args, **kwargs)
                finally:
                    sys.stdout = original_stdout

        return wrapper
    return decorator


@redirect_output('./function_output.txt')
def calculate():
    for power in range(1, 5):
        for num in range(1, 20):
            print(num ** power, end=' ')
        print()


if __name__ == '__main__':
    # Task 1
    original_write = sys.stdout.write

    def my_write(string_text):
        if string_text == '\n':
            return original_write(string_text)
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        return original_write(f'[{timestamp}]: {string_text}')

    sys.stdout.write = my_write
    try:
        print('1, 2, 3')
    finally:
        sys.stdout.write = original_write

    # Task 2
    print_greeting('Nikita')

    # Task 3
    calculate()
    with open('./function_output.txt', 'r') as file:
        print(file.read(), end='')
