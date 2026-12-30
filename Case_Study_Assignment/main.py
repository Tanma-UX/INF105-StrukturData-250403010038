from task_priority_queue import TaskPriorityQueue


def format_patient(patient):
    if patient is None:
        return "Tidak ada pasien."
    priority, arrival, name = patient
    return f"Level {priority} | Kedatangan ke-{arrival} | {name}"


def main():
    queue = TaskPriorityQueue()

    patients = [
        (3, "Andi - Demam Tinggi"),
        (5, "Budi - Flu Ringan"),
        (1, "Citra - Serangan Jantung"),
        (2, "Deni - Patah Tulang"),
        (4, "Eka - Luka Ringan"),
        (1, "Fajar - Sesak Napas Berat"),
    ]

    print("=== SIMULASI ANTREAN TRIAGE IGD ===")
    print("\nMemasukkan pasien:")
    for priority, name in patients:
        queue.insert(priority, name)
        print(f"Masuk: Level {priority} - {name}")

    print("\n=== ARRAY MIN-HEAP AWAL ===")
    queue.display()

    print("\n=== PEEK NEXT PATIENT (O(1)) ===")
    print(format_patient(queue.peek_next_patient()))

    print("\n=== DUA PASIEN YANG DILAYANI ===")
    for number in range(1, 3):
        patient = queue.extract_min()
        print(f"{number}. {format_patient(patient)}")

    print("\n=== SISA ANTREAN ===")
    queue.display()


if __name__ == "__main__":
    main()
