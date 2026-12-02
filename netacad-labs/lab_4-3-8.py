"""NetAcad lab 4.3.8: Fuel consumption (AI-assisted solution)."""


def liters_100km_to_miles_gallon(liters):
    gallons = liters / 3.785411784
    miles = 100000 / 1609.344
    return miles / gallons


def miles_gallon_to_liters_100km(miles):
    meters = miles * 1609.344
    meters_per_liter = meters / 3.785411784
    return 100000 / meters_per_liter


if __name__ == "__main__":
    print(liters_100km_to_miles_gallon(3.9))
    print(liters_100km_to_miles_gallon(7.5))
    print(liters_100km_to_miles_gallon(10.))
    print(miles_gallon_to_liters_100km(60.3))
    print(miles_gallon_to_liters_100km(31.4))
    print(miles_gallon_to_liters_100km(23.5))
