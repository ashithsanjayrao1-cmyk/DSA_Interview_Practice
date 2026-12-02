class Node:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


def arr_to_linked_list(arr):
    if not arr:
        return None
    n = len(arr)

    head = Node(arr[0])
    mover = head

    for i in range(1, n):
        temp = Node(arr[i], None)
        mover.next = temp
        mover = temp

    return head


def nthNode(head, n):
    if head is None:  # Optional guard for empty list
        return None

    fast = head

    for i in range(n):

        fast = fast.next

    if fast is None:
        return head.next

    slow = head

    while fast.next is not None:

        slow = slow.next

        fast = fast.next

    slow.next = slow.next.next

    return head


def print_linked_list(head):
    temp = head
    while temp is not None:
        print(temp.data, end="-> ")
        temp = temp.next

    print("None")


l1 = arr_to_linked_list([1, 2, 3, 4, 5])
print_linked_list(nthNode(l1, 2))  # Output: 1-> 2-> 3-> 5-> None

l2 = arr_to_linked_list([1, 2, 3, 4, 5])
print_linked_list(nthNode(l2, 5))  # Output: 2-> 3-> 4-> 5-> None