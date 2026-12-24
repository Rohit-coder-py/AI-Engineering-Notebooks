# DSA Basics

**1. What is time complexity?**
"It describes how the running time grows as the input grows. For example, O(1) is constant, O(log n) is typical of binary search, O(n) is one pass, O(n log n) is efficient sorting and O(n^2) is often two nested loops."

**2. Array vs linked list?**
"An array gives direct access by index, but inserting in the middle means shifting items. A linked list makes insertion easy if you already have the position, but you have to walk through it to find an item."

**3. Stack vs queue? (new)**
"A stack is last in, first out, like a pile of plates. A queue is first in, first out, like a line of people."

**4. How does a hash map work? (new)**
"It uses a hash of the key to decide where to store the value, so lookup is O(1) on average."

**5. Explain binary search. (new)**
"On sorted data, I check the middle item and drop half each time, so it takes O(log n)."

**6. How do you approach a coding question? (new)**
"First I confirm the input, output and edge cases. Then I explain a simple solution, improve it, write the code and test it with an example."

## Practice and say your approach aloud
- **Reverse a string:** "In Python I can slice it, or use two pointers if asked to do it manually."
- **Palindrome:** "I compare characters from both ends."
- **Two-sum:** "For each number, I check a hashmap for the value needed to reach the target."
- **Reverse a linked list:** "I keep previous, current and next, and flip the links one by one."
- **Find duplicates:** "I use a set to remember what I've seen."
- **Valid parentheses:** "I push opening brackets on a stack and match each closing bracket."
