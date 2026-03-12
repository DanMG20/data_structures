from linked_list import SinglyLinkedList
class Stack():
    def __init__(self):
        self._data = SinglyLinkedList()

    def push (self,value): 
        self._data.insert_in_front_(value)