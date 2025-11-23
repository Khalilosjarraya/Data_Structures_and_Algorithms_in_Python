'''
    This is an explaining code for simple linked list.
    Linked list is constructed from multiple elements called Nodes.
    Each Node has its' own data and a pointer which points to another Node.
    We can make diffrent actions to Linked List such as:
    add_at_beginning(data): add a new Node with argument data to be the first element of the Linked list.
    add_at_end(data): add a new Node with argument data to be the last element of the Linked list.
    search(data): search in Linked List if it contains a Node with specific data.
'''
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    def insert_at_beginning(self,new_data):
        new_node = Node(new_data)
        if self.head:
            new_node.next = self.head
            self.head = new_node
        else:
            self.tail = new_node
            self.head = new_node
    def insert_at_end(self, new_data):
        new_node =Node(new_data)
        if self.head:
            self.tail.next = new_node
            self.tail = new_node
        else:
            self.head = new_node
            self.tail = new_node
    def search(self, new_data):
        current_node = self.head
        while current_node:
            if current_node.data == new_data:
                return True
            else:
                current_node = current_node.next
        return False
    def display(self):
        if self.head :
            current_node = self.head
            while current_node:
                print(current_node.data)
                current_node = current_node.next
        else:
            print("The Linked list is empty")
#Node1 = Node("set up table")
#Node2 = Node("prpeare breakfast")
#Node3= Node("Eating")

linked = LinkedList()
linked.display()
linked.insert_at_end("set up table")
linked.insert_at_beginning("prpeare breakfast")
linked.insert_at_end("pprpeare breakfastay")

print("display all the data of each Node in the linked list")
linked.display()
print("does prepare breakfast exists?")
print(linked.search("prpeare breakfast"))
