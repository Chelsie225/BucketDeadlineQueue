import heapq
from datetime import datetime, date, time

#Task class implementation
class Task:
    def __init__(self, task_id, due_date, due_time, importance):
        self.task_id = task_id
        self.due_date = due_date
        self.due_time = due_time
        self.importance = importance
        self.completed = False
    
    def deadline(self):
        return datetime.combine(self.due_date, self.due_time)

    def is_late(self):
        return (not self.completed) and datetime.now() > self.deadline()

    def __lt__(self, other):
        return self.deadline() < other.deadline()

#Bucket class
class BucketDeadlineQueue:
    def __init__(self):
        self.buckets = {
            "urgent": [],
            "normal": [],
            "optional": []
        }
    #push a task to the heap
    def add_task(self, task):
        heapq.heappush(self.buckets[task.importance], task)
    #delete a task from the heap
    def delete_task(self, task_id):
        for level in self.buckets:
            self.buckets[level] = [
                task for task in self.buckets[level]
                if task.task_id != task_id
            ]
            heapq.heapify(self.buckets[level])
    #Mark the assignments complete 
    def mark_completed(self, task_id):
        for bucket in self.buckets.values():
            for task in bucket:
                if task.task_id == task_id:
                    task.completed = True
                    return True
        return False
    #Show all urgent tasks
    def get_all_urgent_tasks(self):
        urgent = self.buckets["urgent"]
        late = [t for t in urgent if t.is_late()]
        on_time = [t for t in urgent if not t.is_late()]
        return late + on_time
    #peek function
    def peek_next_task(self):
        for level in ["urgent", "normal", "optional"]:
            if self.buckets[level]:
                return self.buckets[level][0]
        return None
    #show contents of bucket
    def display_bucket(self, level):
        if not self.buckets[level]:
            print("No tasks in this bucket.")
            return
        for task in sorted(self.buckets[level]):
            status = "LATE 🔴" if task.is_late() else "ON TIME"
            completed = "✔" if task.completed else "❌"
            print(f"ID:{task.task_id} | {status} | Completed:{completed} | Due:{task.deadline()}")


#main

def main():
    bdq = BucketDeadlineQueue()
    task_counter = 1
    #Display menu
    while True:
        print("\n--- Bucket Deadline Queue ---")
        print("1. Add Task")
        print("2. Delete Task")
        print("3. Mark Task as Completed")
        print("4. View All Urgent Tasks")
        print("5. Peek Next Task")
        print("6. View Bucket")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("\nAdd Task")
            due_date_input = input("Due date (YYYY-MM-DD): ")
            due_time_input = input("Due time (HH:MM): ")
            importance = input("Importance (urgent/normal/optional): ").lower()

            try:
                due_date = date.fromisoformat(due_date_input)
                h, m = map(int, due_time_input.split(":"))
                due_time = time(h, m)

                task = Task(task_counter, due_date, due_time, importance)
                bdq.add_task(task)
                print(f"Task added with ID {task_counter}")
                task_counter += 1
            except:
                print("Invalid input.")

        elif choice == "2":
            task_id = int(input("Enter task ID to delete: "))
            bdq.delete_task(task_id)
            print("Task deleted.")

        elif choice == "3":
            task_id = int(input("Enter task ID to mark completed: "))
            if bdq.mark_completed(task_id):
                print("Task marked as completed.")
            else:
                print("Task not found.")

        elif choice == "4":
            print("\nUrgent Tasks:")
            tasks = bdq.get_all_urgent_tasks()
            if not tasks:
                print("No urgent tasks.")
            for task in tasks:
                status = "LATE 🔴" if task.is_late() else "ON TIME"
                print(f"ID:{task.task_id} | {status} | Due:{task.deadline()}")

        elif choice == "5":
            task = bdq.peek_next_task()
            if task:
                print(f"Next Task → ID:{task.task_id} | Due:{task.deadline()} | {task.importance}")
            else:
                print("No tasks available.")

        elif choice == "6":
            level = input("Which bucket? (urgent/normal/optional): ").lower()
            bdq.display_bucket(level)

        elif choice == "7":
            print("Exiting program.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
