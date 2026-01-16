def main():
    # Demonstrate the say_hello function
    print(say_hello("world"))
    print(say_hello(""))

def say_hello(name: str) -> str:
    if name:
        return f"Hello, {name}!"
    else:
        return "Hello there!"



if __name__ == "__main__":
    main()
