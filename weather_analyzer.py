# ============================================================
# Weather Data Analyzer
# Problem #5 - CS Elective Group Activity
# ============================================================
# Team Members:
#   - Keith Renz D. Romblon
#   - Camille Ramilo
#   - Dan Ranier
#   - John Wayne
#   - Kiero Espinosa
# ============================================================
# Description:
#   This program analyzes temperature data entered by the user.
#   It computes the average, maximum, and minimum temperatures
#   and displays a formatted statistical summary.
# ============================================================


def get_temperature_data():
    """
    Prompts the user to enter daily temperature readings one by one.
    Validates that each input is a valid number (integer or decimal).
    The user types 'done' when finished entering data.

    Returns:
        list: A list of temperature values (floats).
    """
    temperatures = []  # Initialize an empty list to store readings

    print("\nEnter daily temperature readings one at a time.")
    print("Type 'done' when you are finished.\n")

    while True:
        user_input = input(f"  Temperature #{len(temperatures) + 1}: ").strip()

        # Check if the user wants to stop entering data
        if user_input.lower() == "done":
            break

        # Validate the input — must be a valid number
        try:
            temp = float(user_input)
            temperatures.append(temp)
        except ValueError:
            # If the input is not a number, show an error and try again
            print(f"  ⚠ Invalid input '{user_input}'. Please enter a numeric value.\n")

    return temperatures


def calculate_average(temperatures):
    """
    Calculates the average of a list of temperatures.
    Uses a manual loop to demonstrate the algorithm.

    Args:
        temperatures (list): List of temperature values.

    Returns:
        float: The average temperature rounded to 2 decimal places.
    """
    # Manual calculation using a loop
    total = 0
    for temp in temperatures:
        total += temp  # Accumulate the sum

    average = total / len(temperatures)  # Divide sum by count

    # Note: Python also has a built-in way to do this:
    # average = sum(temperatures) / len(temperatures)

    return round(average, 2)


def find_max(temperatures):
    """
    Finds the maximum temperature in the list.
    Uses a manual loop to demonstrate the algorithm.

    Args:
        temperatures (list): List of temperature values.

    Returns:
        float: The maximum temperature.
    """
    # Start by assuming the first value is the maximum
    maximum = temperatures[0]

    # Compare each temperature to the current maximum
    for temp in temperatures:
        if temp > maximum:
            maximum = temp  # Update maximum if a larger value is found

    # Note: Python also has a built-in: max(temperatures)

    return maximum


def find_min(temperatures):
    """
    Finds the minimum temperature in the list.
    Uses a manual loop to demonstrate the algorithm.

    Args:
        temperatures (list): List of temperature values.

    Returns:
        float: The minimum temperature.
    """
    # Start by assuming the first value is the minimum
    minimum = temperatures[0]

    # Compare each temperature to the current minimum
    for temp in temperatures:
        if temp < minimum:
            minimum = temp  # Update minimum if a smaller value is found

    # Note: Python also has a built-in: min(temperatures)

    return minimum


def display_summary(temperatures):
    """
    Displays a formatted statistical summary of the temperature data.
    Includes: number of readings, average, maximum, and minimum.

    Args:
        temperatures (list): List of temperature values.
    """
    # Check if the list is empty — cannot compute statistics on no data
    if len(temperatures) == 0:
        print("\n⚠ No temperature data was entered. Cannot generate summary.")
        return

    # Calculate all statistics
    avg = calculate_average(temperatures)
    max_temp = find_max(temperatures)
    min_temp = find_min(temperatures)

    # Display the formatted summary
    print("\n" + "=" * 50)
    print("       📊 WEATHER DATA SUMMARY")
    print("=" * 50)
    print(f"  Total Readings   :  {len(temperatures)}")
    print(f"  Average Temp     :  {avg}°")
    print(f"  Maximum Temp     :  {max_temp}°")
    print(f"  Minimum Temp     :  {min_temp}°")
    print("=" * 50)

    # Display all entered readings for reference
    print("\n  📋 All Readings:")
    for i, temp in enumerate(temperatures, start=1):
        print(f"     Day {i}: {temp}°")
    print()


def main():
    """
    Main function that orchestrates the Weather Data Analyzer.
    Displays a welcome message, collects data, shows the summary,
    and asks if the user wants to analyze another dataset.
    """
    # Display welcome message
    print("=" * 50)
    print("    🌤️  WEATHER DATA ANALYZER  🌤️")
    print("=" * 50)
    print("  Analyze temperature data to find the")
    print("  average, maximum, and minimum values.")
    print("=" * 50)

    while True:
        # Step 1: Collect temperature data from the user
        temperatures = get_temperature_data()

        # Step 2: Display the statistical summary
        display_summary(temperatures)

        # Step 3: Ask if the user wants to analyze another dataset
        again = input("Would you like to analyze another dataset? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nThank you for using the Weather Data Analyzer! Goodbye. 👋\n")
            break
        else:
            print("\n" + "-" * 50 + "\n")


# ============================================================
# Program Entry Point
# ============================================================
if __name__ == "__main__":
    main()
