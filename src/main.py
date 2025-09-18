from strings_utils import print_string, analyze_case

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