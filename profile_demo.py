from src.calculator import calculate_average, power


def main():
    average = calculate_average(range(1, 100001))
    result = power(2, 20)
    print(f"average={average}")
    print(f"power={result}")


if __name__ == "__main__":
    main()
