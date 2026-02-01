def is_palindrome_slicing(text: str) -> bool:
    """
    Determines if a given text is a palindrome using Python's slice syntax.
    
    This function performs the following steps:
    1. Validates that the input is a string.
    2. Filters out any non-alphanumeric characters (punctuation, spaces).
    3. Converts the filtered result to lowercase for case-insensitive comparison.
    4. Compares the cleaned string with its reverse.
    
    Args:
        text (str): The input string to check.
        
    Returns:
        bool: True if the input is a palindrome, False otherwise.
    """
    # Input validation: Ensure the input is actually a string
    if not isinstance(text, str):
        print(f"Error: Invalid input type {type(text)}. Expected string.")
        return False

    # Pre-check: empty strings are technically palindromes
    if len(text) == 0:
        return True

    # Cleaning process:
    # Iterate through every character in the input string
    # Keep it only if it is a letter or a number
    cleaned = []
    for char in text:
        if char.isalnum():
            cleaned.append(char.lower())
            
    # Join the list of characters back into a single string
    cleaned_str = "".join(cleaned)
    
    # Create the reverse of the string using slice notation [start:stop:step]
    reversed_str = cleaned_str[::-1]
    
    # Final Comparison
    result = (cleaned_str == reversed_str)
    
    # Optional debug print (commented out for production use)
    # print(f"Original: {text} -> Cleaned: {cleaned_str}")
    
    return result

if __name__ == "__main__":
    sample = "Racecar"
    print(f"Is '{sample}' a palindrome? {is_palindrome_slicing(sample)}")
