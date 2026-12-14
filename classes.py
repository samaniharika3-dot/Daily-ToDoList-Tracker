
class TodoList:

    def __init__(self):
        self.file_name = "tasks.txt"
        self.tasks = self.load_tasks()

        # Default daily routine tasks
        default_tasks = [
            "Wake up early.",
            "Exercise regularly and maintain a balanced, nutritious diet.",
            "Set clear academic goals.",
            "Develop career-oriented skills.",
            "Stay updated with industry technologies.",
            "Build professional networks and meaningful connections.",
            "Take short breaks to refresh your mind.",
            "Spend quality time with family and friends.",
            "Enjoy a healthy dinner and relax.",
            "Review daily progress and plan tomorrow's goals."
        ]

        # Add missing default tasks
        for task_name in default_tasks:
            found = False

            for task in self.tasks:
                if task["task"] == task_name:
                    found = True

            if not found:
                self.tasks.append({
                    "task": task_name,
                    "done": False
                })

        self.save_tasks()

    # Load tasks from file
    def load_tasks(self):
        tasks = []

        file = open(self.file_name, "a+")
        file.seek(0)

        for record in file:
            record = record.strip()

            if record != "":
                status, task_name = record.split("|", 1)

                tasks.append({
                    "task": task_name,
                    "done": status == "True"
                })

        file.close()
        return tasks

    # Save tasks into file
    def save_tasks(self):
        file = open(self.file_name, "w")

        for task in self.tasks:
            file.write(str(task["done"]) + "|" + task["task"] + "\n")

        file.close()

    # Add a new task
    def add_task(self, task_name):
        self.tasks.append({
            "task": task_name,
            "done": False
        })

        self.save_tasks()

    # Edit an existing task
    def edit_task(self, index, task_name):
        self.tasks[index]["task"] = task_name
        self.save_tasks()

    # Update task status
    def update_task(self, index, status):
        self.tasks[index]["done"] = status
        self.save_tasks()

    # Delete a task
    def delete_task(self, index):
        self.tasks.pop(index)
        self.save_tasks()
