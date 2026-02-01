def is_palindrome_iterative(text: str) -> bool:
    """
    Checks for palindrome property using an iterative 2-pointer approach.
    This method is memory efficient as it doesn't create a full copy of the string.
    
    Args:
        text (str): The string to analyze.
        
    Returns:
        bool: True if palindrome, False otherwise.
    """
    # 1. Handle edge cases for empty or non-string inputs
    if not isinstance(text, str):
        raise ValueError("Input must be a string")
        
    if len(text) <= 1:
        # A sinlge character or empty string is always a palindrome
        return True

    # 2. Clean the input first
    # We construct a clean version to safely use indices on valid chars only
    clean_text = ''.join(ch.lower() for ch in text if ch.isalnum())
    
    # 3. Initialize pointers
    left_index = 0
    right_index = len(clean_text) - 1
    
    # 4. Iterate until the pointers meet in the middle
    while left_index < right_index:
        left_char = clean_text[left_index]
        right_char = clean_text[right_index]
        
        # Debugging output to show comparison steps
        # print(f"Comparing index {left_index} ('{left_char}') with {right_index} ('{right_char}')")
        
        if left_char != right_char:
            # Mismatch found, immediately return False
            return False
            
        # Move pointers towards the center
        left_index += 1
        right_index -= 1
        
    # 5. If loop completes without returning False, it is a palindrome
    return True

if __name__ == "__main__":
    sample = "Madam, I'm Adam"
    print(f"Is '{sample}' a palindrome? {is_palindrome_iterative(sample)}")
