"""Unit Price Calculator."""
import argparse

def calculate(price, quantity):
    return round(float(price) / float(quantity), 2)

def main():
    parser = argparse.ArgumentParser(description="Unit Price Calculator")
    parser.add_argument("price")
    parser.add_argument("quantity")
    values = vars(parser.parse_args())
    print(calculate(**values))

if __name__ == "__main__":
    main()
