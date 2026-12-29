
# ============================================================
# COMPLETE DATA STRUCTURES IMPLEMENTATION IN PYTHON
# ============================================================


# 1. ARRAY
class Array:
    def __init__(self):
        self.data = []

    def insert(self, value):
        self.data.append(value)

    def delete(self, value):
        self.data.remove(value)

    def search(self, value):
        return value in self.data

    def display(self):
        print(self.data)


# 2. LINKED LIST
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# 3. STACK (LIFO)
class Stack:
    def __init__(self):
        self.data = []

    def push(self, value):
        self.data.append(value)

    def pop(self):
        return self.data.pop()

    def peek(self):
        return self.data[-1]

    def display(self):
        print(self.data)


# 4. QUEUE (FIFO)
from collections import deque


class Queue:
    def __init__(self):
        self.data = deque()

    def enqueue(self, value):
        self.data.append(value)

    def dequeue(self):
        return self.data.popleft()

    def display(self):
        print(list(self.data))


# 5. DEQUE
class DoubleEndedQueue:
    def __init__(self):
        self.data = deque()

    def insert_front(self, value):
        self.data.appendleft(value)

    def insert_rear(self, value):
        self.data.append(value)

    def delete_front(self):
        return self.data.popleft()

    def delete_rear(self):
        return self.data.pop()

    def display(self):
        print(self.data)


# 6. HASH MAP (DICTIONARY)
class HashMap:
    def __init__(self):
        self.data = {}

    def insert(self, key, value):
        self.data[key] = value

    def search(self, key):
        return self.data.get(key)

    def delete(self, key):
        del self.data[key]

    def display(self):
        print(self.data)


# 7. HASH SET
class HashSet:
    def __init__(self):
        self.data = set()

    def insert(self, value):
        self.data.add(value)

    def delete(self, value):
        self.data.discard(value)

    def search(self, value):
        return value in self.data

    def display(self):
        print(self.data)


# 8. TREE
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []

    def add_child(self, child):
        self.children.append(child)


# 9. BINARY TREE
class BinaryNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# 10. BINARY SEARCH TREE (BST)
class BST:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def insert(self, value):
        if value < self.data:
            if self.left is None:
                self.left = BST(value)
            else:
                self.left.insert(value)

        elif value > self.data:
            if self.right is None:
                self.right = BST(value)
            else:
                self.right.insert(value)

    def search(self, value):
        if self.data == value:
            return True

        if value < self.data:
            return self.left.search(value) if self.left else False

        return self.right.search(value) if self.right else False

    def inorder(self):
        if self.left:
            self.left.inorder()

        print(self.data, end=" ")

        if self.right:
            self.right.inorder()


# 11. HEAP (MIN HEAP)
import heapq


class MinHeap:
    def __init__(self):
        self.data = []

    def insert(self, value):
        heapq.heappush(self.data, value)

    def remove_min(self):
        return heapq.heappop(self.data)

    def peek(self):
        return self.data[0]

    def display(self):
        print(self.data)


# 12. TRIE
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]

        current.is_end = True

    def search(self, word):
        current = self.root

        for char in word:
            if char not in current.children:
                return False

            current = current.children[char]

        return current.is_end


# 13. GRAPH
class Graph:
    def __init__(self):
        self.data = {}

    def add_vertex(self, vertex):
        if vertex not in self.data:
            self.data[vertex] = []

    def add_edge(self, vertex1, vertex2):
        self.add_vertex(vertex1)
        self.add_vertex(vertex2)

        self.data[vertex1].append(vertex2)
        self.data[vertex2].append(vertex1)

    def display(self):
        print(self.data)

    def dfs(self, start):
        visited = set()

        def traverse(node):
            if node in visited:
                return

            visited.add(node)
            print(node, end=" ")

            for neighbor in self.data[node]:
                traverse(neighbor)

        traverse(start)


# 14. PRIORITY QUEUE
class PriorityQueue:
    def __init__(self):
        self.data = []

    def insert(self, priority, value):
        heapq.heappush(self.data, (priority, value))

    def remove(self):
        return heapq.heappop(self.data)

    def display(self):
        print(self.data)


# 15. DISJOINT SET (UNION-FIND)
class DisjointSet:
    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return

        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y

        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x

        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

    def connected(self, x, y):
        return self.find(x) == self.find(y)


# 16. SEGMENT TREE
class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)

        if self.n > 0:
            self.build(arr, 0, 0, self.n - 1)

    def build(self, arr, node, start, end):
        if start == end:
            self.tree[node] = arr[start]
            return

        mid = (start + end) // 2

        self.build(arr, 2 * node + 1, start, mid)
        self.build(arr, 2 * node + 2, mid + 1, end)

        self.tree[node] = (
            self.tree[2 * node + 1] +
            self.tree[2 * node + 2]
        )

    def query(self, left, right, node=0, start=0, end=None):
        if self.n == 0:
            return 0

        if end is None:
            end = self.n - 1

        if right < start or left > end:
            return 0

        if left <= start and end <= right:
            return self.tree[node]

        mid = (start + end) // 2

        return (
            self.query(left, right, 2 * node + 1, start, mid) +
            self.query(left, right, 2 * node + 2, mid + 1, end)
        )


# 17. FENWICK TREE (BINARY INDEXED TREE)
class FenwickTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (self.n + 1)

        for i, value in enumerate(arr):
            self.update(i, value)

    def update(self, index, value):
        index += 1

        while index <= self.n:
            self.tree[index] += value
            index += index & -index

    def prefix_sum(self, index):
        index += 1
        result = 0

        while index > 0:
            result += self.tree[index]
            index -= index & -index

        return result

    def range_sum(self, left, right):
        return (
            self.prefix_sum(right) -
            self.prefix_sum(left - 1)
        )


# ============================================================
# TESTING ALL DATA STRUCTURES
# ============================================================

if __name__ == "__main__":

    print("\n1. ARRAY")
    arr = Array()
    arr.insert(10)
    arr.insert(20)
    arr.display()

    print("\n2. LINKED LIST")
    ll = LinkedList()
    ll.insert(10)
    ll.insert(20)
    ll.display()

    print("\n3. STACK")
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.display()

    print("\n4. QUEUE")
    queue = Queue()
    queue.enqueue(10)
    queue.enqueue(20)
    queue.display()

    print("\n5. DEQUE")
    dq = DoubleEndedQueue()
    dq.insert_front(10)
    dq.insert_rear(20)
    dq.display()

    print("\n6. HASH MAP")
    hm = HashMap()
    hm.insert("name", "Rohit")
    hm.display()

    print("\n7. HASH SET")
    hs = HashSet()
    hs.insert(10)
    hs.insert(20)
    hs.display()

    print("\n8. TREE")
    root = TreeNode("A")
    root.add_child(TreeNode("B"))
    root.add_child(TreeNode("C"))
    print([child.data for child in root.children])

    print("\n9. BINARY TREE")
    bt = BinaryNode(10)
    bt.left = BinaryNode(20)
    bt.right = BinaryNode(30)
    print(bt.data, bt.left.data, bt.right.data)

    print("\n10. BST")
    bst = BST(50)
    bst.insert(30)
    bst.insert(70)
    bst.inorder()
    print()

    print("\n11. MIN HEAP")
    heap = MinHeap()
    heap.insert(30)
    heap.insert(10)
    heap.insert(20)
    heap.display()

    print("\n12. TRIE")
    trie = Trie()
    trie.insert("python")
    print(trie.search("python"))

    print("\n13. GRAPH")
    graph = Graph()
    graph.add_edge("A", "B")
    graph.add_edge("A", "C")
    graph.display()
    graph.dfs("A")
    print()

    print("\n14. PRIORITY QUEUE")
    pq = PriorityQueue()
    pq.insert(1, "High")
    pq.insert(3, "Low")
    pq.insert(2, "Medium")
    pq.display()

    print("\n15. DISJOINT SET")
    ds = DisjointSet(5)
    ds.union(0, 1)
    ds.union(1, 2)
    print(ds.connected(0, 2))

    print("\n16. SEGMENT TREE")
    st = SegmentTree([1, 2, 3, 4, 5])
    print("Range sum:", st.query(1, 3))

    print("\n17. FENWICK TREE")
    ft = FenwickTree([1, 2, 3, 4, 5])
    print("Range sum:", ft.range_sum(1, 3))

    print("\nALL 17 DATA STRUCTURES TESTED!")
