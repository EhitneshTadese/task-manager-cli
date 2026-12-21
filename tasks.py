def count_completed(task_list):
  return sum(1 for task in task_list if task["done"])

def get_pending_tasks(task_list):
  retunr [task["title"] for task_list if not task["done"]]

  if _name_ == "_main_":
    sample_tasks = [
      {"title": "Review pull request", "done": True},
      {"title": " Update documentation", "done": False},
      {"title": "Run unit tests", " done": False}

    ]
    print("Completed:", count_completed(sample_tasks))
    print("Pending:", get_pending_tasks(sample_tasks))
    
