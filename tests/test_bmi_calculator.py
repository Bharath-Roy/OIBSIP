import pytest


def test_calculate_bmi_value(load_module):
    bmi = load_module("bmi_calculator", "Bharath_Task1_BMI_Calculator/bmi_calculator.py")

    assert round(bmi.calculate_bmi_value(70, 175), 2) == 22.86


def test_classify_bmi(load_module):
    bmi = load_module("bmi_calculator", "Bharath_Task1_BMI_Calculator/bmi_calculator.py")

    assert bmi.classify_bmi(17)[0] == "Underweight"
    assert bmi.classify_bmi(22)[0] == "Normal weight"
    assert bmi.classify_bmi(27)[0] == "Overweight"
    assert bmi.classify_bmi(31)[0] == "Obese"


def test_calculate_bmi_rejects_invalid_values(load_module):
    bmi = load_module("bmi_calculator", "Bharath_Task1_BMI_Calculator/bmi_calculator.py")

    with pytest.raises(ValueError):
        bmi.calculate_bmi_value(0, 175)
