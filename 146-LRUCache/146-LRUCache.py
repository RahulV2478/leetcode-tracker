# Last updated: 12/20/2026, 11:53:10 AM
1class Node:
2    def __init__(self, val = None, next = None, prev = None, key = None):
3        self.val = val
4        self.next = next
5        self.prev = prev
6        self.key = key
7class LRUCache:
8
9    # get should go to the map and return the node
10    # put should go to the map and change the value of the node
11    # if capacity is exceeded then evict tail node in linked list place nodes at head upon addition or updates
12    def __init__(self, capacity: int):
13        self.key_to_node = {}
14        self.head = Node()
15        self.tail = Node()
16        self.head.next = self.tail
17        self.tail.prev = self.head
18        self.capacity = capacity
19    def get(self, key: int) -> int:
20        if key in self.key_to_node:
21            node = self.key_to_node[key]
22            self.remove_from_list(node)
23            self.append_to_beginning(node)
24            return node.val
25        else:
26            return -1 
27
28    def put(self, key: int, value: int) -> None:
29        if key in self.key_to_node:
30            node = self.key_to_node[key]
31            node.val = value
32            self.remove_from_list(node)
33            self.append_to_beginning(node)
34            
35        else:
36            node = Node()
37            node.val = value
38            node.key = key
39            self.append_to_beginning(node)
40            self.key_to_node[key] = node
41            self.capacity -= 1
42            if self.capacity < 0:
43                self.key_to_node.pop(self.tail.prev.key)
44                self.remove_from_list(self.tail.prev)
45                self.capacity += 1
46
47
48    def remove_from_list(self, node):
49        node.prev.next = node.next
50        node.next.prev = node.prev
51
52
53
54    def append_to_beginning(self, node):
55        curr_next = self.head.next
56        curr_next.prev = node
57        self.head.next = node
58        node.prev = self.head
59        node.next = curr_next
60    
61
62# Your LRUCache object will be instantiated and called as such:
63# obj = LRUCache(capacity)
64# param_1 = obj.get(key)
65# obj.put(key,value)