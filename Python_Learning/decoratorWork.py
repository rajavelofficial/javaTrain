def decorator(funct):
    def wrapper():
        print("Before calling the function.")
        funct()
        print("After calling the function.")
    return wrapper

@decorator
def greet():
    print("Hello, World!")
greet()