class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = None
        
def getMiddle(head):
    slowptr = head
    fastptr = head
    
    while fastptr and fastptr.next:
    
        # move the fast pointer by two nodes
        fastptr = fastptr.next.next

        # move the slow pointer by one node
        slowptr = slowptr.next
    
    return slowptr
    
node1 = Node(1)
node2 = Node(2)
node3 = Node(3)
node4 = Node(4)
node5 = Node(5)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5

head1 = node1
#ans = returnMiddle(head1)
#print(ans)

ans2 = getMiddle(head1)
print(ans2)
