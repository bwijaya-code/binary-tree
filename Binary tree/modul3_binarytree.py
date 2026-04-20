import time
import matplotlib.pyplot as plt
import networkx as nx
import random 
import bisect

class binaryTreeNode:
    def __init__(self, value):
        self.__value= value
        self.__left= None
        self.__right= None
    
    def get_value(self):
        return self.__value
    def set_data(self, value):
        self.__value= value
    def get_left(self):
        return self.__left
    def set_left(self, node):
        self.__left= node
    def get_right(self):
        return self.__right
    def set_right(self, node):
        self.__right= node

class binaryTree:
    def __init__(self):
        self.root= None
#INSERT FOR ROOT
    def insert(self, value):
        if self.root is None:
            self.root=binaryTreeNode(value)
        else:
            self.insertrekrusif(self.root, value)
#INSERT FOR CHILD
    def insertrekrusif(self, node, value):
        if value> node.get_value():
            if node.get_right() is None:
                node.set_right(binaryTreeNode(value))
            else:
                self.insertrekrusif(node.get_right(), value)
        else:
            if node.get_left() is None:
                node.set_left(binaryTreeNode(value))
            else:
                self.insertrekrusif(node.get_left(), value)
    
#CODE FOR TRAVERSAL 
    def preordertraversal(self, node):
        if node is None:
            return
        print(node.get_value(), end=", ")
        self.preordertraversal(node.get_left())
        self.preordertraversal(node.get_right())
    def inordertraversal(self, node):
        if node is None:
            return
        self.inordertraversal(node.get_left())
        print(node.get_value(),end=", ")
        self.inordertraversal(node.get_right())
    def postordertraversal(self, node):
        if node is None:
            return
        self.postordertraversal(node.get_left())
        self.postordertraversal(node.get_right())
        print(node.get_value(),end=", ")
    
    def __str__(self):
        print("Preorder Traversal:")
        self.preordertraversal(self.root)
        print("\nInorder Traversal:")
        self.inordertraversal(self.root)
        print("\nPostorder Traversal:")
        self.postordertraversal(self.root)
        print()
        return ""

#CODE FOR SEARCH
    def search(self, key):
        return self.searchrekrusif(self.root, key)is not None
    def searchrekrusif(self,node,key):
        if node is None or node.get_value()==key:
            return node
        if key< node.get_value():
            return self.searchrekrusif(node.get_left(), key)
        return self.searchrekrusif(node.get_right(), key)
    def searchlooping(self,  key):
        current=self.root
        while current is not None:
            if current.get_value()==key:
                return True
            elif key<current.get_value():
                current=current.get_left()
            else:
                current=current.get_right()
        return False
    
    def update(self, old, new):
        if self.search(old):
            self.delete(old)
            self.insert(new)
            return True
        return False

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None

        if key < node.get_value():
            node.set_left(self._delete(node.get_left(), key))
        elif key > node.get_value():
            node.set_right(self._delete(node.get_right(), key))
        else:
            # case 1: no child
            if node.get_left() is None:
                return node.get_right()
            elif node.get_right() is None:
                return node.get_left()

            # case 2: 2 children
            successor = self._min_value(node.get_right())
            node.set_data(successor.get_value())
            node.set_right(self._delete(node.get_right(), successor.get_value()))

        return node

    def _min_value(self, node):
        current = node
        while current.get_left() is not None:
            current = current.get_left()
        return current
    #CODE FOR DISPLAY
    def display(self):
        G = nx.DiGraph()

        def add_edges(node):
            if node is None:
                return
            
            if node.get_left():
                G.add_edge(node.get_value(), node.get_left().get_value())
                add_edges(node.get_left())
            
            if node.get_right():
                G.add_edge(node.get_value(), node.get_right().get_value())
                add_edges(node.get_right())

        add_edges(self.root)

        if self.root is None:
            return

        pos = self._hierarchy_pos(G, self.root.get_value())

        nx.draw(G, pos, with_labels=True)
        plt.show()

    def _hierarchy_pos(self, G, root, width=1., vert_gap=0.2, vert_loc=0, xcenter=0.5):
        pos = {}

        def _pos(node, x, y, dx):
            pos[node] = (x, y)
            children = list(G.successors(node))
            if len(children) != 0:
                dx = dx / len(children)
                nextx = x - dx * (len(children)-1) / 2
                for child in children:
                    _pos(child, nextx, y - vert_gap, dx)
                    nextx += dx

        _pos(root, xcenter, vert_loc, width)
        return pos

class arrayadt:
    def __init__(self):
        self.data = []

    # CREATE
    def insert(self, x):
        self.data.append(x)

    # RETRIEVE
    def search(self, x):
        return x in self.data

    # UPDATE
    def update(self, old, new):
        for i in range(len(self.data)):
            if self.data[i] == old:
                self.data[i] = new
                return True
        return False

    # DELETE
    def delete(self, x):
        if x in self.data:
            self.data.remove(x)
            return True
        return False
    
class sortedlist:

    def __init__(self):
        self.data = []

    # CREATE 
    def insert(self, x):
        bisect.insort(self.data, x)

    # RETRIEVE 
    def search(self, x):
        i = bisect.bisect_left(self.data, x)
        return i < len(self.data) and self.data[i] == x

    # UPDATE 
    def update(self, old, new):
        if self.delete(old):
            self.insert(new)
            return True
        return False

    # DELETE
    def delete(self, x):
        i = bisect.bisect_left(self.data, x)
        if i < len(self.data) and self.data[i] == x:
            self.data.pop(i)
            return True
        return False


#DATA RANDOM
data = random.sample(range(1,10001),10000)
t= binaryTree()
arr = arrayadt()
sarr = sortedlist()
key = random.choice(data)
for val in data:
    t.insert(val)
    arr.insert(val)
    sarr.insert(val)

start= time.time()
hasil1=t.search(data[-1])
end=time.time()
print(f"BST: {hasil1}, waktu: {end-start}" )

start= time.time()
hasil1=arr.search(data[-1])
end=time.time()
print(f"array: {hasil1}, waktu: {end-start}" )

start= time.time()
hasil1=sarr.search(data[-1])
end=time.time()
print(f"sortedlist: {hasil1}, waktu: {end-start}" )
# for i in range(10):
#     t.insert(i)

#CODE UNTUK KOMPARASI WAKTU
# key= data[-1]
# start= time.time()
# hasil1=t.search(5)
# end=time.time()
# print(f"rekrusif: {hasil1}, waktu: {end-start}" )

# start= time.time()
# hasil2=t.search(5)
# end=time.time()
# print(f"iterasi: {hasil2}, waktu: {end-start}" )

# t.preordertraversal(t.root)
# t.inordertraversal(t.root)
# t.postordertraversal(t.root)
# t.display()
# print(t)