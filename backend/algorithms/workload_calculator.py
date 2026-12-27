def remaining_work(topics, tasks):
    completed = {}
    for task in tasks:
        if task["done"]:
            completed[task["topic_id"]] = completed.get(task["topic_id"], 0) + task["minutes"]
    return {t["id"]: 0 if t["done"] else max(0, t["minutes"] - completed.get(t["id"], 0)) for t in topics}
