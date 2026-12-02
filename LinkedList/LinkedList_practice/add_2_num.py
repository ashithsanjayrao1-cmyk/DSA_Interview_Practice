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


def addTwoNumbers(arr1,arr2):
    t1 = arr1
    t2 = arr2

    carry = 0 
    sum = 0

    dummy = Node(-1)

    curr = dummy

    while t1 is not None or t2 is not None or carry > 0:

        sum = carry

        if t1 is not None:
            sum += t1.data
            t1 = t1.next


        if t2 is not None:
            sum+= t2.data
            t2 = t2.next

        carry = sum//10
        new_node = Node(sum % 10)
        curr.next = new_node
        curr = curr.next
    return dummy.next

def print_linked_list(head):
    temp = head 
    while temp is not None:

        print(temp.data,end = "->")

        temp = temp.next

    print("None")



l1 = arr_to_linked_list([2, 4, 3])
l2 = arr_to_linked_list([5, 6, 7, 9])
print_linked_list(addTwoNumbers(l1, l2))