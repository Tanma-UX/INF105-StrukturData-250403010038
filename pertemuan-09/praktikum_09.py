from custom_queue import LinkedQueue


class TreeNode:
    """Representasi simpul tunggal pada Binary Tree."""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    """Implementasi Binary Tree Kustom dari Nol."""
    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    # --- LENGKAPI 3 METODE ANALISIS PROPERTI DI BAWAH INI ---
    def get_height(self, node):
        """
        Menghitung tinggi pohon berdasarkan jumlah edge (garis) terpanjang.
        Catatan: Pohon kosong memiliki tinggi -1; pohon hanya root memiliki
tinggi 0.
        """
        if node is None:
            return -1
        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)
        return 1 + max(left_height, right_height)
    
    def count_nodes(self, node):
        """Menghitung jumlah total simpul (node) dalam pohon."""
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)
    
    def count_leaves(self, node):
        """Menghitung jumlah simpul daun (leaf node tanpa anak)."""
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaves(node.left) + self.count_leaves(node.right)

    def preorder_traversal(self, node, result=None):
        """Penelusuran NLR (Node -> Left -> Right)."""
        if result is None:
            result = []
        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)
        return result

    def inorder_traversal(self, node, result=None):
        """Penelusuran LNR (Left -> Node -> Right)."""
        if result is None:
            result = []
        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)
        return result

    def postorder_traversal(self, node, result=None):
        """Penelusuran LRN (Left -> Right -> Node)."""
        if result is None:
            result = []
        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)
        return result
   
def calculate_total_size(node):
    """Menghitung total ukuran (KB) dengan Post-Order Traversal."""
    if node is None:
        return 0
    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)
    own_size = node.data[1]
    return left_size + right_size + own_size

# Jawaban Hasil 1
if __name__ == "__main__":
    tree = BinaryTree("A")
    tree.root.left = TreeNode("B")
    tree.root.right = TreeNode("C")
    tree.root.left.left = TreeNode("D")
    tree.root.left.right = TreeNode("E")
    tree.root.right.right = TreeNode("F")

    print("Tinggi pohon     :", tree.get_height(tree.root))
    print("Jumlah simpul    :", tree.count_nodes(tree.root))
    print("Jumlah simpul daun:", tree.count_leaves(tree.root))


#jawaban 2
    print("\nPre-Order  :", tree.preorder_traversal(tree.root))
    print("In-Order   :", tree.inorder_traversal(tree.root))
    print("Post-Order :", tree.postorder_traversal(tree.root))

    fs = BinaryTree(("Root", 0))
    fs.root.left = TreeNode(("Dokumen", 0))
    fs.root.right = TreeNode(("Media", 0))
    fs.root.left.left = TreeNode(("Skripsi.pdf", 2400))
    fs.root.left.right = TreeNode(("Laporan.docx", 600))
    fs.root.right.left = TreeNode(("Video_Demo.mp4", 15000))

    print("\nTotal ukuran Root:", calculate_total_size(fs.root), "KB")
