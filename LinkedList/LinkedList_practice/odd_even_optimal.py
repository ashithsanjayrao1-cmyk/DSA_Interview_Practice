class Node:
    def __init__(self,data,next_node = None):

        self.data = data
        self.next = next_node

def arr_to_linked_list(arr):
    if not arr:
        return None
    n = len(arr)

    head = Node(arr[0])
    mover = head

    for i in range(1,n):

        temp = Node(arr[i],None)
        mover.next = temp 
        mover = temp

    return head


def oddEven(head):
    if head is None or head.next is None:
        return head

    odd = head
    even = head.next
    even_head = head.next


    while even is not None and even.next is not None:
        odd.next = odd.next.next

        even.next = even.next.next

        odd = odd.next
        even = even.next

    odd.next = even_head
    return head

    
    
def print_linked_list(head):
    temp = head
    while temp is not None:
        print(temp.data, end="-> ")
        temp = temp.next

    print("None")


l1 = arr_to_linked_list([1, 2, 3, 4, 5])
print_linked_list(oddEven(l1))  # Output: 1-> 3-> 5-> 2-> 4-> None

l2 = arr_to_linked_list([1, 2, 3, 4])
print_linked_list(oddEven(l2))  # Output: 1-> 3-> 2-> 4-> None




