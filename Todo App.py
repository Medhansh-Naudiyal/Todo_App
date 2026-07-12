from plyer import notification
from apscheduler.schedulers.background import BackgroundScheduler
import time

print('''Welcome to the Todo App!
Create a task
Delete a task
View all tasks
Exit''')

tasks = []

while True:
    choice = input("Enter your choice: ")

    if choice.lower() == "create a task":
        task = input("Enter the task: ")
        tasks.append(task)
        notification_choice = input("Do you want to set a notification for this task? (yes/no): ")
        if notification_choice.lower() == "yes":
            date = input("Enter the date and time for the notification (YYYY-MM-DD HH:MM:SS) 24 hour Clock : ")
            scheduler = BackgroundScheduler()

        scheduler.add_job(
            lambda: notification.notify(
                title="Task Reminder",
                message=(task),
                timeout=6
            ),
            trigger='date',
            run_date=(date)
        )

        scheduler.start()
        print("Notification scheduled")
        
    elif choice.lower() == "delete a task":
        task = input("Which task do you want to Delete:  ")
        tasks.remove(task)
        print("Task removed Successfully")

    elif choice.lower() == "view all tasks":
        print(tasks)

    else:
        print("Invalid Choice")