"""Module to calculate cooking times for Guido's Gorgeous Lasagna."""

# 1. CONSTANTS (Defined at the top)
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME_PER_LAYER = 2


# 2. FUNCTIONS (The reusable computational tools)
def remaining_bake_time(elapsed_bake_time):
    """Calculate the remaining bake time in minutes."""
    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers):
    """Calculate the total preparation time based on layer count."""
    return number_of_layers * PREPARATION_TIME_PER_LAYER


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the total elapsed cooking time (prep + bake).
    
    Parameters:
        number_of_layers (int): The number of layers added to the lasagna.
        elapsed_bake_time (int): Minutes the lasagna has been in the oven.
    
    Returns:
        int: Total elapsed minutes spent cooking.
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time


# 3. EXECUTION BLOCK (Interacting with the user)
if __name__ == "__main__":
    print(f"Expected Bake Time: {EXPECTED_BAKE_TIME} minutes")
    
    # Gather inputs cleanly
    try:
        user_layers = int(input("Enter the number of layers: "))
        user_elapsed = int(input("Enter the elapsed bake time (minutes): "))
        
        # Display computed results using f-strings for clean output formatting
        print(f"\n--- Lasagna Status ---")
        print(f"Remaining bake time: {remaining_bake_time(user_elapsed)} minutes")
        print(f"Preparation time: {preparation_time_in_minutes(user_layers)} minutes")
        print(f"Total time elapsed: {elapsed_time_in_minutes(user_layers, user_elapsed)} minutes")
        
    except ValueError:
        print("Please enter valid integers for cooking metrics.")
        