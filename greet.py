def greet(name):
    print("Hello", name, "Good morning")
name=input("Enter your name")
greet(name)
def absolute_value(num) :
    if num >= 0:
        return num
    else:
        return -num
print("Absolute Value of 34 :", absolute_value(33))
print("Absolute Value of -67:", absolute_value(-67))
def isPalindrome(string) :
    left_pos = 0
    right_pos = len(string) -1
    while right_pos >= left_pos:
        if not string[left_pos] == string[right_pos]:
            return False
        left_pos += 1
        right_pos -=1
    return True
print("Is this a Palindrome?")
print(isPalindrome("malayalam"))


