class Node: 
    def __init__(self,data,next_node = None):
        self._data = data
        self._next = next_node
        self._prev = None 

    def data(self):
        return self._data 
    
    def next(self): 
        return self._data
    
    def has_next(self):
        return self._next is not None
    
    def append(self, next_node): 
        self._next = next_node

    def prev(self): 
        return self._prev
    def has_prev(self):
        return self._prev is not None 
    
    def prepend(self, prev_node):
        self._prev = prev_node
        if prev_node is not None:
            prev_node._next = self 

    
class SinglyLinkedList: 
    def __init__(self):
        self._head = None 

    def insert_in_front_(self,data):
        old_head = self._head
        self._head = Node(data, old_head) ## Toma solamente O(1) 

    def _search(self,target):
        current = self._head
        while current is not None:
            if current.data() == target:
                return current
            current = current.next()
            return None 
        
class DoubleLinkedList:
    def __init__(self):
        self._head = None 
        self._tail = None

    def insert_in_front(self,data):
        if self._head is None: 
            self._tail = self._head =Node(data)
        else: 
            old_head = self._head
            self._head =Node(data)
            self._head.append (old_head)

    def insert_in_front(self,data):
        if self._tail is None: 
            self._tail = self._head =Node(data)
        else: 
            old_tail = self._tail
            self._tail =Node(data)
            self._tail.prepend(old_tail)