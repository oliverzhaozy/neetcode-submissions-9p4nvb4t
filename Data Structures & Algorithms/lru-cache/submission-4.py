class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val 
        self.next = self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # key = key, val = pointer to the corresponding node
        self.lru = Node(0, 0) # head of linked list 
        self.tail = self.lru
        self.curLen = 0
    
    def remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next = nxt
        if nxt:
            nxt.prev = prev
        else:
            self.tail = prev
        node.prev = node.next = None

    def insert(self, node):
        node.prev = self.tail
        self.tail.next = node
        self.tail = node

    def get(self, key: int) -> int:
        if key in self.cache: # return value from node if it exists 
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key not in self.cache: # add key-value pair to cache
            new_node = Node(key, value)
            self.insert(new_node)
            self.cache[key] = new_node
            self.curLen += 1

            if self.curLen > self.capacity: # check whether capacity is exceeded 
                # remove LRU and key-value pair in cache
                node_to_del = self.lru.next
                self.remove(node_to_del)
                del self.cache[node_to_del.key]
                self.curLen -= 1

        else: # update value of key and update used and key-value pair in cache
            node_to_update = self.cache[key]
            node_to_update.val = value
            self.remove(node_to_update)
            self.insert(node_to_update)
