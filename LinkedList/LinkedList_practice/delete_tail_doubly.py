class Node:
    def __init__(self,data,next_node = None,prev_node = None):

        self.data = data
        self.next = next_node
        self.prev = prev_node
def arr_to_doubly(arr):

    if not arr:
        return None
    n = len(arr)
    head = Node(arr[0])
    back = head

    for i in range(1,n):
        temp = Node(arr[i],None,back)
        back.next = temp 

        back = temp

    return head

def deleteTail(head):
    temp = head

    while head is None or head.next is None:
        return None
    

    while temp.next is not None:
        temp = temp.next

    new_tail = temp.prev
    new_tail.next = None

    temp = temp.next

    return head

