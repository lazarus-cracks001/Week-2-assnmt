# 1. Accept user input to create a list of integers and compute the sum
nums = input("Enter integers separated by spaces: ").split()
int_list = [int(n) for n in nums]
print("Sum:", sum(int_list))

# 2. Tuple of favorite books and print each on a separate line
books = ("1984", "To Kill a Mockingbird", "The Hobbit", "Pride and Prejudice", "The Great Gatsby")
for book in books:
    print(book)

# 3. Dictionary to store person info from user input
person = {}
person['name'] = input("Enter your name: ")
person['age'] = input("Enter your age: ")
person['favorite_color'] = input("Enter your favorite color: ")
print(person)

# 4. Accept user input to create two sets and find common elements
set1 = set(map(int, input("Enter integers for set 1 (space separated): ").split()))
set2 = set(map(int, input("Enter integers for set 2 (space separated): ").split()))
common = set1 & set2
print("Common elements:", common)

# 5. List comprehension for words with odd number of characters
words = ["apple", "banana", "pear", "kiwi", "grape", "plum"]
odd_length_words = [word for word in words if len(word) % 2 == 1]
print("Words with odd number of characters:", odd_length_words)