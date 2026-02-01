def is_palindrome_reversed(text: str) -> bool:
    """
    Checks if a string is a palindrome using the built-in 'reversed()' function.
    
    The reversed() function returns an iterator that accesses the given sequence
    in the reverse order. We verify equality by comparing the cleaning list
    against the reversed iterator (casted to a list).
    
    Args:
        text (str): The string to check.
        
    Returns:
        True if the string reads the same forwards and backwards.
    """
    # Step 1: Validate input
    if text is None:
        return False
        
    # Step 2: Convert to a standardized list of characters
    # We use a list straight away because reversed() works well with sequences
    # and we need to compare two lists at the end.
    cleaned_chars_list = []
    
    for char in text:
        # Check if alphanumeric
        if char.isalnum():
            # Standardize case
            cleaned_chars_list.append(char.lower())
            
    # Step 3: Create the reversed version
    # reversed() returns an iterator, so check its type if you want to verify
    # print(f"Type of reversed obj: {type(reversed(cleaned_chars_list))}")
    reversed_iterator = reversed(cleaned_chars_list)
    
    # Convert iterator to list for direct comparison (==)
    reversed_chars_list = list(reversed_iterator)
    
    # Step 4: Compare the original list with the reversed list
    if cleaned_chars_list == reversed_chars_list:
        return True
    else:
        return False

if __name__ == "__main__":
    sample = "Step on no pets"
    print(f"Is '{sample}' a palindrome? {is_palindrome_reversed(sample)}")
