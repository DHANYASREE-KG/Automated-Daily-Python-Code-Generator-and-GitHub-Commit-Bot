"""
Body Mass Index (BMI) Calculator.

Formula: BMI = weight (kg) / [height (m)]^2
"""


def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """Calculate BMI given weight in kilograms and height in meters."""
    if height_m <= 0 or weight_kg <= 0:
        raise ValueError("Height and weight must be positive numbers.")
    return weight_kg / (height_m**2)


def classify_bmi(bmi: float) -> str:
    """Classify BMI into standard WHO categories."""
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25.0:
        return "Normal weight"
    if bmi < 30.0:
        return "Overweight"
    return "Obese"


if __name__ == "__main__":
    print("=== BMI Calculator ===")
    weight = 70.0  # kg
    height = 1.75  # meters
    bmi = calculate_bmi(weight, height)
    category = classify_bmi(bmi)
    print(f"Weight: {weight} kg, Height: {height} m")
    print(f"BMI: {bmi:.2f} ({category})")
