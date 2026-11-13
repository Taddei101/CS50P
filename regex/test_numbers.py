from numb3rs import validate

def test_false_ip():
    assert validate("192.168.0.299") == False

def test_true_ip():
    assert validate("192.168.0.18") == True