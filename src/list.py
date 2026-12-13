from operator import eq


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next_node = next_node

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def _walk_to_end(self):
        current = self.head
        while True:
            if current.next_node is None:
                break
            elif current.next_node is not None:
                current = current.next_node
        return current

    """
    Prepend's new node to the list. 
    """
    def prepend(self, value):
        if self.head is None:
            self.head = Node(value)
            self.tail = self.head
            self.size += 1
        else:
            temp = Node(value)
            temp.next_node = self.head
            self.head = temp
            self.size += 1

    """
    Append's new node to the list. 
    """
    def append(self, value):
        if self.head is None:
            self.prepend(value)
        else:
            current = self._walk_to_end()
            current.next_node = Node(value)
            self.tail = current
            self.size += 1

    def insert(self, value):
        if self.head is None:
            self.prepend(value)
            return
        else:
            self.tail.next_node = Node(value)
            self.tail = self.tail.next_node
            self.size += 1
            return

    def delete(self, value):
        before = None
        temp = self.head
        while True:
            if value == temp.value:
                break
            elif temp.next_node is not None:
                before = temp
                temp = temp.next_node
            if temp.next_node is None:
                break
        if temp is not None:
            before.next_node = temp.next_node
            # temp = None - Not required as temp is a local scope
            # variable and will be collected as soon as function finishes
            self.size -= 1

    def search(self, value):
        temp = self.head
        while True:
            if value == temp.value:
                return temp
            elif temp.next_node is not None:
                temp = temp.next_node
            if temp.next_node is None:
                break


    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next_node

list_obj = LinkedList()
list_obj.append("apple")
list_obj.append("banana")
list_obj.append("orange")
list_obj.append("mango")
list_obj.prepend("pineapple")

list_obj.display()
# list_obj.delete("orange")
print("+++++++++++++++++++++++++++++++++++++++++")
list_obj.display()
print("++++++++++++++++++++++++++++++++++++++++++")
item_to_search = "Kana"
item = list_obj.search(item_to_search)
if item is not None:
    print(item.value)
else:
    print(item_to_search + " is not found")

