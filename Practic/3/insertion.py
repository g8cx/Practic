class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_first(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

    def add_last(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def remove_first(self):
        if self.head is None:
            raise ValueError('Cannot remove first')

        removed_value = self.head.val

        if self.head == self.tail:
            self.head = self.tail = None
        else:
            next = self.head.next
            self.head.next = None
            self.head = next

        return removed_value

    def reverse(self):
        if self.head is None:
            raise ValueError('Cannot reverse first')
        prev = None
        curr = self.head

        while curr:
            next_node = curr.next
            curr.next = prev

            prev = curr
            curr = next_node

        self.tail = self.head
        self.head = prev

ll = LinkedList()
ll.add_first(13)
ll.add_last(212)
ll.add_last(333)

ll.reverse()



print("")

