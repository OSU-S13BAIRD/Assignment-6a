# Author: Sam Baird
# GitHub username: OSU-S13BAIRD
# Date: 11/05/2025
# Class: INTRO TO COMPUTER SCIENCE II (CS_162_400_F2025)
# Description: Contains a recursive function is_decreasing that checks if a list
#              of numbers is strictly decreasing (each element less than the preceding one).

def is_decreasing(numbers):
    """
    Recursively checks if a list of numbers is strictly decreasing.
    
    Args:
        numbers: A list of numbers with at least two elements
        
    Returns:
        True if elements are strictly decreasing, False otherwise
    """
    # Base case: if we've checked all consecutive pairs, the list is decreasing
    if len(numbers) == 2:
        return numbers[0] > numbers[1]
    
    # Recursive case: check if first element is greater than second,
    # and the rest of the list is also decreasing
    if numbers[0] > numbers[1]:
        return is_decreasing(numbers[1:])
    else:
        return False
