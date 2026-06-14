import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from bmi_calculator import calculate_bmi, classify_bmi, get_health_recommendation


def test_calculate_bmi_rounds_to_two_decimals():
    assert calculate_bmi(170, 65) == 22.49


def test_classify_bmi_returns_expected_categories():
    assert classify_bmi(17.5) == "Underweight"
    assert classify_bmi(22.0) == "Normal"
    assert classify_bmi(27.0) == "Overweight"
    assert classify_bmi(32.0) == "Obese"


def test_health_recommendation_for_underweight():
    recommendation = get_health_recommendation(17.0)
    assert "protein" in recommendation.lower() or "nutrient" in recommendation.lower()
