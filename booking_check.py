def is_valid_slot(hour: int) -> bool:
    return 8 <= hour <= 22

if __name__ == "__main__":
    print("Slot 10:00 valid:", is_valid_slot(10))
    print("Slot 25:00 valid:", is_valid_slot(25))
