# ldst_toolkit.py
# Data Structures (ETCCDS202) - Unit 2 Assignment
# Name: Neha
# Roll No: 2501730466

# ==============================================================================
# Helper Node Classes
# ==============================================================================

class Node:
    """A Node for a Singly Linked List."""
    def __init__(self, data):
        self.data = data
        self.next = None

class DNode:
    """A Node for a Doubly Linked List."""
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

# ==============================================================================
# Task 1: Dynamic Array Simulation
# ==============================================================================

class DynamicArray:
    """A simplified Dynamic Array that doubles its capacity when full."""
    
    def __init__(self, capacity=2):
        self._size = 0
        self._capacity = capacity
        self._data = [None] * self._capacity

    def __len__(self):
        """Return the number of elements stored in the array."""
        return self._size

    def __str__(self):
        """Return a string representation of the array."""
        return f"[{', '.join(str(self._data[i]) for i in range(self._size))}]"

    def _resize(self, new_capacity):
        """Internal method to resize the array's storage."""
        print(f"--- Resizing from {self._capacity} to {new_capacity} ---")
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity

    def append(self, item):
        """Appends an item to the end of the array."""
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        
        self._data[self._size] = item
        self._size += 1

    def pop(self):
        """Removes and returns the last item from the array."""
        if self._size == 0:
            raise IndexError("pop from empty array")
        
        item = self._data[self._size - 1]
        self._data[self._size - 1] = None  # Assist garbage collection
        self._size -= 1
        return item

# ==============================================================================
# Task 2: Linked List Operations
# ==============================================================================

class SinglyLinkedList:
    """Implementation of a Singly Linked List."""
    def __init__(self):
        self.head = None
        self.tail = None # Tail pointer for O(1) enqueue

    def traverse(self):
        """Prints all elements in the list."""
        if not self.head:
            print("Empty List")
            return
        current = self.head
        nodes = []
        while current:
            nodes.append(str(current.data))
            current = current.next
        print(" -> ".join(nodes) + " -> None")

    def insert_at_beginning(self, data):
        """Inserts a new node at the beginning of the list."""
        new_node = Node(data)
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
    
    def insert_at_end(self, data):
        """Inserts a new node at the end of the list (O(1) with tail pointer)."""
        new_node = Node(data)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def delete_by_value(self, value):
        """Deletes the first occurrence of a node with the given value."""
        if not self.head:
            print("List is empty, cannot delete.")
            return

        if self.head.data == value:
            if self.head == self.tail:
                self.head = self.tail = None
            else:
                self.head = self.head.next
            return

        prev = self.head
        current = self.head.next
        while current and current.data != value:
            prev = current
            current = current.next
        
        if current:
            prev.next = current.next
            if not current.next: # If the tail was deleted
                self.tail = prev
        else:
            print(f"Value {value} not found in the list.")

class DoublyLinkedList:
    """Implementation of a Doubly Linked List."""
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __str__(self):
        if not self.head:
            return "Empty List"
        current = self.head
        nodes = []
        while current:
            nodes.append(str(current.data))
            current = current.next
        return " <-> ".join(nodes)

    def insert_after_node(self, target_data, data):
        """Inserts a new node after the first node containing target_data."""
        current = self.head
        while current and current.data != target_data:
            current = current.next
        
        if not current:
            print(f"Target node with data {target_data} not found.")
            return
        
        new_node = DNode(data)
        new_node.next = current.next
        new_node.prev = current
        
        if current.next:
            current.next.prev = new_node
        else: # Inserting after the tail
            self.tail = new_node
            
        current.next = new_node
        self.size += 1

    def delete_at_position(self, pos):
        """Deletes the node at a given position (0-based index)."""
        if pos < 0 or pos >= self.size:
            print(f"Invalid position {pos}. Size is {self.size}.")
            return

        if pos == 0: # Deleting head
            if self.size == 1:
                self.head = self.tail = None
            else:
                self.head = self.head.next
                self.head.prev = None
        elif pos == self.size - 1: # Deleting tail
            self.tail = self.tail.prev
            self.tail.next = None
        else: # Deleting a middle node
            current = self.head
            for _ in range(pos):
                current = current.next
            current.prev.next = current.next
            current.next.prev = current.prev
        
        self.size -= 1

    def append(self, data):
        """Helper method to add elements for testing."""
        new_node = DNode(data)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
        self.size += 1

# ==============================================================================
# Task 3: Stack & Queue From Scratch (Using SinglyLinkedList)
# ==============================================================================

class Stack:
    """LIFO Stack implementation using a SinglyLinkedList."""
    def __init__(self):
        self._sll = SinglyLinkedList()

    def is_empty(self):
        return self._sll.head is None

    def push(self, data):
        """Adds an element to the top of the stack (O(1))."""
        self._sll.insert_at_beginning(data)

    def pop(self):
        """Removes and returns the element from the top of the stack (O(1))."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        data = self._sll.head.data
        self._sll.head = self._sll.head.next
        if self._sll.head is None:
            self._sll.tail = None
        return data

    def peek(self):
        """Returns the element at the top of the stack without removing it (O(1))."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._sll.head.data

class Queue:
    """FIFO Queue implementation using a SinglyLinkedList."""
    def __init__(self):
        self._sll = SinglyLinkedList()

    def is_empty(self):
        return self._sll.head is None

    def enqueue(self, data):
        """Adds an element to the back of the queue (O(1))."""
        self._sll.insert_at_end(data)

    def dequeue(self):
        """Removes and returns the element from the front of the queue (O(1))."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        data = self._sll.head.data
        self._sll.head = self._sll.head.next
        if self._sll.head is None:
            self._sll.tail = None
        return data

    def front(self):
        """Returns the element at the front of the queue without removing it (O(1))."""
        if self.is_empty():
            raise IndexError("front from empty queue")
        return self._sll.head.data

# ==============================================================================
# Task 4: Application – Balanced Parentheses Checker
# ==============================================================================

def is_balanced(expr):
    """Checks if an expression has balanced parentheses using a Stack."""
    stack = Stack()
    opening_brackets = "({["
    closing_brackets = ")}]"
    bracket_map = {')': '(', '}': '{', ']': '['}

    for char in expr:
        if char in opening_brackets:
            stack.push(char)
        elif char in closing_brackets:
            if stack.is_empty() or bracket_map[char] != stack.pop():
                return False
    
    return stack.is_empty()

# ==============================================================================
# Main Runner to execute all test cases
# ==============================================================================

if __name__ == "__main__":
    
    print("=====================================================")
    print("Task 1: Dynamic Array Simulation Test Cases")
    print("=====================================================")
    
    da = DynamicArray(capacity=4)
    print(f"Initial Array: {da}, Size: {len(da)}, Capacity: {da._capacity}")
    
    print("\nAppending 12 items...")
    for i in range(1, 13):
        da.append(i)
        print(f"Appended {i}: Array: {da}, Size: {len(da)}, Capacity: {da._capacity}")
    
    print("\nPopping 3 items...")
    for _ in range(3):
        val = da.pop()
        print(f"Popped {val}: Array: {da}, Size: {len(da)}, Capacity: {da._capacity}")
        
    print("\n\n=====================================================")
    print("Task 2: Linked List Operations Test Cases")
    print("=====================================================")
    
    # (A) Singly Linked List
    print("\n--- (A) Singly Linked List ---")
    sll = SinglyLinkedList()
    print("Initial list:")
    sll.traverse()

    print("\nInserting 3 at beginning:")
    sll.insert_at_beginning(10); sll.insert_at_beginning(20); sll.insert_at_beginning(30)
    sll.traverse()

    print("\nInserting 3 at end:")
    sll.insert_at_end(40); sll.insert_at_end(50); sll.insert_at_end(60)
    sll.traverse()

    print("\nDeleting by value (20):"); sll.delete_by_value(20); sll.traverse()
    print("\nDeleting head (30):"); sll.delete_by_value(30); sll.traverse()
    print("\nDeleting tail (60):"); sll.delete_by_value(60); sll.traverse()
    print("\nDeleting non-existent value (99):"); sll.delete_by_value(99); sll.traverse()

    # (B) Doubly Linked List
    print("\n--- (B) Doubly Linked List ---")
    dll = DoublyLinkedList(); dll.append(10); dll.append(20); dll.append(30); dll.append(40)
    print(f"Initial list: {dll}")

    print("\nInserting 25 after 20:"); dll.insert_after_node(20, 25); print(f"List: {dll}")
    print("\nDeleting at position 1 (0-based):"); dll.delete_at_position(1); print(f"List: {dll}")
    print("\nDeleting at last position (3):"); dll.delete_at_position(3); print(f"List: {dll}")
    print(f"Head: {dll.head.data}, Tail: {dll.tail.data}")

    print("\n\n=====================================================")
    print("Task 3: Stack & Queue Test Cases")
    print("=====================================================")
    
    print("\n--- (A) Stack ---")
    s = Stack(); s.push(1); s.push(2); s.push(3); print("Pushed 1, 2, 3")
    print(f"Peek: {s.peek()}"); print(f"Popped: {s.pop()}"); print(f"Popped: {s.pop()}")
    print(f"Peek after pops: {s.peek()}"); s.push(4); print("Pushed 4"); print(f"Final Peek: {s.peek()}")

    print("\n--- (B) Queue ---")
    q = Queue(); q.enqueue(10); q.enqueue(20); q.enqueue(30); print("Enqueued 10, 20, 30")
    print(f"Front: {q.front()}"); print(f"Dequeued: {q.dequeue()}"); print(f"Dequeued: {q.dequeue()}")
    print(f"Front after dequeues: {q.front()}"); q.enqueue(40); print("Enqueued 40"); print(f"Final Front: {q.front()}")

    print("\n\n=====================================================")
    print("Task 4: Balanced Parentheses Checker Test Cases")
    print("=====================================================")
    
    test_cases = ["([])", "([)]", "(((", "", "{[()]}", "())"]
    for case in test_cases:
        result = is_balanced(case)
        print(f'Expression: "{case}" -> Balanced: {result}')