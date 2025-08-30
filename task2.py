from collections import deque

def is_palindrome(s):
    '''Перевірити, чи є рядок паліндромом'''
    s = ''.join(filter(str.isalpha, s)).lower()  # Залишити тільки букви, привести до нижнього регістру
    dq = deque(s)
    
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True

test_string = input("Enter a string to check if it's a palindrome: ")
if is_palindrome(test_string):
    print(f'"{test_string}" is a palindrome.')
else:
    print(f'"{test_string}" is not a palindrome.')
