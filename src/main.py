from strings_utils import print_string, analyze_case
from alt_generator import alternating_even_odd

if __name__ == "__main__":
    # Demo: print_string
    print_string("Привіт, Python!")

    # Demo: analyze_case
    samples = ["HELLO", "world", "Hello123", "прИвІт"]
    for text in samples:
        result = analyze_case(text)
        print(f"{text!r} -> {result}")

    # Demo: print uppercase letters for word 'smogtether'
    smogtether_upper = [ch.upper() for ch in "smogtether"]
    print(smogtether_upper)

    # Demo: alternating generator fow words 'Парне'/'Непарне'
    gen = alternating_even_odd()
    for _ in range(6):
        print(next(gen))

    # Demo: error calls (intentionally to show error messages)
    try:
        print_string(123)  # Помилка: print_string expected str, got int
    except TypeError as e:
        print(f"Помилка: {e}")

    try:
        analyze_case(None)  # Помилка: analyze_case expected str, got NoneType
    except TypeError as e:
        print(f"Помилка: {e}")