from utils import square,is_even,celsious_to_fahrenheit
def main():
    user_input = int(input("Enter a number: "))
    number = float(user_input)

    sq_result = square(number)
    even_result = is_even(number)
    fah_result = celsious_to_fahrenheit(number)

    print(f"The square of {number} is: {sq_result}")
    print(f"{number} is even: {even_result}")
    print(f"{number} degrees Celsius is equal to {fah_result} degrees Fahrenheit.")      
if __name__ == "__main__":
    main()
    from utils import square,is_even,celsious_to_fahrenheit, greet

    def main():
        # ... your existing code ...
        print(greet("Loice"))