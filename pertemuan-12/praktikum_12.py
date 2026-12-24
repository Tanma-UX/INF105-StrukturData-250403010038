class MinHeap:
    """Implementasi Min-Heap Kustom berbasis Array 1D (0-based index)."""
    def __init__(self):
        self._heap = []

    def __len__(self):
        return len(self._heap)

    def is_empty(self):
        return len(self._heap) == 0

    def _parent(self, i):
        return (i - 1) // 2

    def _left(self, i):
        return 2 * i + 1

    def _right(self, i):
        return 2 * i + 2

    def peek(self):
        """Mengintip elemen terkecil (Root) tanpa menghapusnya - O(1)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")
        return self._heap[0]

    def insert(self, value):
        """Menyisipkan elemen baru dan menjaga sifat Min-Heap - O(log N)."""
        self._heap.append(value)
        self._heapify_up(len(self._heap) - 1)

    def _heapify_up(self, i):
        while i > 0 and self._heap[i] < self._heap[self._parent(i)]:
            p = self._parent(i)
            self._heap[i], self._heap[p] = self._heap[p], self._heap[i]
            i = p

    def extract_min(self):
        """Menghapus dan mengembalikan elemen terkecil (Root) - O(log N)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")

        min_val = self._heap[0]
        last_val = self._heap.pop()

        if not self.is_empty():
            self._heap[0] = last_val
            self._heapify_down(0)

        return min_val

    def _heapify_down(self, i):
        n = len(self._heap)

        while True:
            smallest = i
            left = self._left(i)
            right = self._right(i)

            if left < n and self._heap[left] < self._heap[smallest]:
                smallest = left
            if right < n and self._heap[right] < self._heap[smallest]:
                smallest = right

            if smallest == i:
                break

            self._heap[i], self._heap[smallest] = self._heap[smallest], self._heap[i]
            i = smallest

# Tugas 1:
if __name__ == "__main__":
    h = MinHeap()

    for value in [40, 20, 60, 10, 50, 30]:
        h.insert(value)

    print("Isi MinHeap:", h._heap)
    print("Elemen terkecil:", h.peek())

    print("Extract pertama:", h.extract_min())
    print("Extract kedua:", h.extract_min())

    print("Isi MinHeap setelah extract:", h._heap)