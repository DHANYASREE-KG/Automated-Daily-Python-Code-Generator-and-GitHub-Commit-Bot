"""
Temperature Unit Converter.

Converts temperatures between Celsius, Fahrenheit, and Kelvin scales.
"""


def celsius_to_fahrenheit(c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (f - 32) * 5 / 9


def celsius_to_kelvin(c: float) -> float:
    """Convert Celsius to Kelvin."""
    return c + 273.15


def kelvin_to_celsius(k: float) -> float:
    """Convert Kelvin to Celsius."""
    if k < 0:
        raise ValueError("Absolute zero is 0 Kelvin; temperature cannot be negative.")
    return k - 273.15


if __name__ == "__main__":
    print("=== Temperature Converter ===")
    c = 25.0
    f = celsius_to_fahrenheit(c)
    k = celsius_to_kelvin(c)
    print(f"{c}°C = {f:.2f}°F = {k:.2f}K")
    print(f"Freezing Point: 32°F -> {fahrenheit_to_celsius(32):.1f}°C")
