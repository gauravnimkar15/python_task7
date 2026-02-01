import sys

# Increase recursion limit just in case, though not needed for short strings
sys.setrecursionlimit(2000)

def is_palindrome_recursive(text: str) -> bool:
    """
    A recursive implementation to check if a string is a palindrome.
    
    This function breaks the problem down:
    - Base case: If string length is 0 or 1, it's a palindrome.
    - Recursive step: Check if outer chars match, then recurse on the inner substring.
    
    Args:
        text (str): Input string.
        
    Returns:
        bool: Boolean result.
    """
    # Helper cleaning function to keep the logic separated
    def clean_string(s):
        return ''.join(c.lower() for c in s if c.isalnum())

    # The actual recursive logic function
    def _recursive_check(s, depth):
        # Base Case 1: Empty or single character
        if len(s) < 2:
            return True
            
        # Check first and last characters
        first_char = s[0]
        last_char = s[-1]
        
        if first_char != last_char:
            # If they don't match, fail immediately
            return False
            
        # Recursive Step: Call function again with the middle substring
        # s[1:-1] slices off the first and last characters
        return _recursive_check(s[1:-1], depth + 1)

    # Main execution flow
    if not isinstance(text, str):
        return False
        
    cleaned_input = clean_string(text)
    
    # Start the recursion with depth 0
    result = _recursive_check(cleaned_input, 0)
    
    return result

if __name__ == "__main__":
    sample = "Radar"
    print(f"Is '{sample}' a palindrome? {is_palindrome_recursive(sample)}")
