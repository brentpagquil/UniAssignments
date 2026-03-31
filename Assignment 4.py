def palindrome(x):
    x = x.lower()
    return x == x[::-1]

while True:
    word = input("Please input a word or type 'quit' to exit: ")

    if word.lower() == "quit":
        break

    if palindrome(word):
        print("Your word is a palindrome.")
    else:
        print("Your word is not a palindrome")