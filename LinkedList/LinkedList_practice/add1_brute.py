class Node:
    def __init__(self,data,next_node = None):

        self.data = data
        self.next = next_node

def arr_to_linked_list(arr):
    n = len(arr)

    if not arr:
        return None
    head = Node(arr[0])
    mover = head

    for i in range(1,n):
        temp = Node(arr[i])
        mover.next = temp
        mover = temp

    return head

def reverse(head):

    if head is None or head.next is None:
        return head


    newHead = reverse(head.next)
    front = head.next
    front.next = head
    head.next = None
    return newHead


def add1(head):

    head = reverse(head)

    temp = head

    carry = 1

    while temp is not None:
        temp.data = temp.data+carry

        if temp.data < 10:
            carry = 0
            break

        else:
            temp.data = 0
            carry = 1

        temp = temp.next

    if carry == 1:
        newNode = Node(1)

        head = reverse(head)

        newNode.next = head
        return newNode

    head = reverse(head)
    return head

def print_linked_list(head):
    temp = head

    while temp is not None:

        print(temp.data,end="-> ")

        temp = temp.next                    

    print("None")




l1 = arr_to_linked_list([9,9])
l2 = arr_to_linked_list([5, 6, 4])
print_linked_list(add1(l1))  # Output: 7 -> 0 -> 8

# # Edge case: 99 + 1 = 100 (unequal lengths + final carry)
# l3 = arr_to_linked_list([9, 9])
# l4 = arr_to_linked_list([1])
# print_linked_list(add_2_numbers(l3, l4))


