def check_specific_sentence():
    sent1 = 'A man, a plan, a canal: Panama'
    
    # Cleaning the sentence: remove non-alphanumeric characters and convert to lowercase
    cleaned_sent = ''.join(char.lower() for char in sent1 if char.isalnum())
    
    # Check if palindrome
    is_palindrome = cleaned_sent == cleaned_sent[::-1]
    
    print(f"Original Sentence: '{sent1}'")
    print(f"Cleaned Sentence:  '{cleaned_sent}'")
    print(f"Is Palindrome:     {is_palindrome}")

if __name__ == "__main__":
    check_specific_sentence()
