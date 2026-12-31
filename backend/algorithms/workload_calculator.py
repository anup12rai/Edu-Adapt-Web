
def remaining_work(topics, tasks):
    completed = {}

    for task in tasks:
        if task["done"]:
            topic_id = task["topic_id"]

            completed[topic_id] = (
                completed.get(topic_id, 0)
                + task["minutes"]
            )

    return {
        topic["id"]: (
            0 if topic["done"]
            else max(
                0,
                topic["minutes"] - completed.get(topic["id"], 0)
            )
        )
        for topic in topics
    }
