import re # We'll use this module for cleaning the string

def is_palindrome(text):
    """
    Checks if a string (word, phrase, or sentence) is a palindrome.
    The check is case-insensitive and ignores non-alphanumeric characters (spaces, punctuation, etc.).

    Args:
        text (str): The string to check.

    Returns:
        bool: True if the string is a palindrome, False otherwise.
    """
    if not isinstance(text, str):
        print("Error: Input must be a string.")
        return False
        
    # 1. Clean the string:
    #    a. Convert to lowercase
    clean_text = text.lower()
    #    b. Remove all non-alphanumeric characters (spaces, punctuation, symbols)
    #       re.sub(pattern, replacement, string)
    clean_text = re.sub(r'[^a-z0-9]', '', clean_text)
    
    # Check if the text became empty after cleaning (e.g., input was just "!" or " ")
    if not clean_text:
        return True # An empty string is technically a palindrome

    # 2. Palindrome Check
    # A string is a palindrome if it is equal to its reverse.
    # [::-1] is the standard Python slicing trick to reverse a string.
    return clean_text == clean_text[::-1]

# --- Example Usage ---

if __future__ == "__main__":
    
    # Test Cases
    word = "madam"
    phrase = "A man, a plan, a canal: Panama"
    non_palindrome = "hello world"
    number_palindrome = "12321"
    invalid_input = 12345

    print(f"'{word}' is a palindrome: {is_palindrome(word)}")
    print(f"'{phrase}' is a palindrome: {is_palindrome(phrase)}")
    print(f"'{non_palindrome}' is a palindrome: {is_palindrome(non_palindrome)}")
    print(f"'{number_palindrome}' is a palindrome: {is_palindrome(number_palindrome)}")
    
    print("\n--- Invalid Input Test ---")
    is_palindrome(invalid_input)
