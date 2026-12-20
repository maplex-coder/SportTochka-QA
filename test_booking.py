from booking_check import is_valid_slot

def test_valid_hours():
    assert is_valid_slot(8) is True
    assert is_valid_slot(22) is True

def test_invalid_hours():
    assert is_valid_slot(25) is False
    assert is_valid_slot(-1) is False
