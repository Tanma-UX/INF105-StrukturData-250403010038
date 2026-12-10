class BSTNode:
    """Representasi satu simpul pada Binary Search Tree di memori Heap."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) Kustom dari Nol."""
    def __init__(self):
        self.root = None

    def insert(self, key):
        """Antarmuka publik untuk menyisipkan kunci baru ke BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node
    
    def search(self, key):
        """Mencari apakah kunci ada di dalam BST. Mengembalikan True/False."""
        return self._search_recursive(self.root, key)
    
    def _search_recursive(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)
        
    def inorder_traversal(self):
        """Mengembalikan daftar kunci terurut ascending (L-N-R)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

if __name__ == "__main__":
    bst = BinarySearchTree()

    for value in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(value)

    print("Inorder:", bst.inorder_traversal())

    print("Cari 40:", bst.search(40))
    print("Cari 99:", bst.search(99))