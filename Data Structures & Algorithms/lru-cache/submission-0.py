class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.keyValueMap = {}
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        # we need a O(1) check, the only we can probably do that is with a map
        if key in self.keyValueMap:
            #update the LRU
            self.remove(self.keyValueMap[key])
            self.addToEnd(self.keyValueMap[key])
            return self.keyValueMap[key].value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.keyValueMap:
            self.keyValueMap[key].value = value
            self.remove(self.keyValueMap[key])
            self.addToEnd(self.keyValueMap[key])
        else:
            if len(self.keyValueMap) == self.capacity:
                deleteNode = self.head.next
                self.remove(deleteNode)
                del self.keyValueMap[deleteNode.value]
            newNode = Node(key, value)
            self.addToEnd(newNode)
            self.keyValueMap[key] = newNode

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def addToEnd(self, node):
        self.tail.prev.next = node
        node.prev = self.tail.prev
        self.tail.prev = node
        node.next = self.tail


class Node:

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None
