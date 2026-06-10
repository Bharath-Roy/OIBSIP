import string


def test_evaluate_strength(load_module):
    password_generator = load_module(
        "password_generator",
        "Bharath_Task2_Random_Password_Generator/password_generator.py",
    )

    assert password_generator.evaluate_strength("abc")[0] == "Weak"
    assert password_generator.evaluate_strength("abcABC123456")[0] == "Medium"
    assert password_generator.evaluate_strength("abcABC123456!")[0] == "Strong"


def test_build_password_length_and_required_characters(load_module):
    password_generator = load_module(
        "password_generator",
        "Bharath_Task2_Random_Password_Generator/password_generator.py",
    )

    password = password_generator.build_password(
        12,
        [string.ascii_lowercase, string.ascii_uppercase, string.digits],
    )

    assert len(password) == 12
    assert any(char.islower() for char in password)
    assert any(char.isupper() for char in password)
    assert any(char.isdigit() for char in password)
