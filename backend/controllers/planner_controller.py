def handle(action, data, planner):
    if action == "generate":
        planner.generate()
    elif action == "task_done":
        planner.complete_task(data.get("id"))
    elif action == "topic_toggle":
        planner.toggle_topic(data.get("id"), data.get("done"))
    return {"ok": True}
