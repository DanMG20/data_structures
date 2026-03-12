from linked_list import SinglyLinkedList
class Bag: 
    def __init__(self):
         self._data = SinglyLinkedList()

    

    def insert(self, value):
        self._data.insert_in_front_(value)

    def traverse(self):
        return self._data.traverse()
    