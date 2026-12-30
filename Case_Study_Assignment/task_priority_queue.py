class TaskPriorityQueue:
    """Min-Heap antrean triage dengan tie-breaker urutan kedatangan."""

    def __init__(self):
        self.heap = []
        self.arrival_counter = 0

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.heap[index][:2] < self.heap[parent][:2]:
                self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
                index = parent
            else:
                break

    def insert(self, priority, name):
        self.arrival_counter += 1
        patient = (priority, self.arrival_counter, name)
        self.heap.append(patient)
        self._sift_up(len(self.heap) - 1)

    def _sift_down(self, index):
        size = len(self.heap)
        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size and self.heap[left][:2] < self.heap[smallest][:2]:
                smallest = left
            if right < size and self.heap[right][:2] < self.heap[smallest][:2]:
                smallest = right

            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            index = smallest

    def extract_min(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()

        minimum = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return minimum

    def peek_next_patient(self):
        """Mengembalikan pasien prioritas tertinggi tanpa menghapusnya: O(1)."""
        return self.heap[0] if self.heap else None

    def display(self):
        if not self.heap:
            print("Antrean kosong.")
            return
        for priority, arrival, name in self.heap:
            print(f"Level {priority} | Kedatangan ke-{arrival} | {name}")
