# This is the main Flask file for our student project.
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# This list starts empty because DB integration is not done yet.
taskStore = []
nextTaskId = 1


def findTaskIndex(taskId):
    # This helper finds a task index by id from in-memory list.
    for taskIndex, taskItem in enumerate(taskStore):
        if taskItem.get("id") == taskId:
            return taskIndex
    return -1


def buildAnalyticsData():
    # This helper builds very basic placeholder analytics response.
    totalTasks = len(taskStore)
    totalEstimatedHours = 0
    categoryHours = {
        "Work": 0,
        "Leisure": 0,
        "Personal Development": 0,
    }

    for taskItem in taskStore:
        durationValue = taskItem.get("durationHours", 0)
        totalEstimatedHours += durationValue
        categoryName = taskItem.get("category", "")
        if categoryName in categoryHours:
            categoryHours[categoryName] += durationValue

    return {
        "totalTasks": totalTasks,
        "completedTasks": 0,
        "totalEstimatedHours": totalEstimatedHours,
        "plannedVsCompletedPercent": 0,
        "categoryHours": categoryHours,
    }


@app.get("/")
def homePage():
    # This route loads the main page UI.
    return render_template("index.html")


@app.get("/get_tasks")
@app.get("/api/getTasks")
def getTasksApi():
    # This route returns tasks from temporary in-memory list.
    # TODO: Later fetch from PostgreSQL.
    return jsonify({"message": "Tasks fetched (placeholder)", "tasks": taskStore})


@app.post("/add_task")
@app.post("/api/addTask")
def addTaskApi():
    # This route creates a task in temporary in-memory list.
    # TODO: Later validate and insert in PostgreSQL.
    global nextTaskId

    requestData = request.get_json(silent=True) or {}
    createdTask = {
        "id": nextTaskId,
        "title": requestData.get("title", ""),
        "category": requestData.get("category", ""),
        "priority": requestData.get("priority", ""),
        "duration": requestData.get("duration", ""),
        "durationHours": requestData.get("durationHours", 0),
        "dueDate": requestData.get("dueDate", ""),
        "status": requestData.get("status", "planned"),
    }

    taskStore.append(createdTask)
    nextTaskId += 1

    return jsonify({"message": "Task created (placeholder)", "task": createdTask}), 201


@app.get("/suggest_tasks")
@app.get("/api/suggestTasks")
def suggestTasksApi():
    # This route returns placeholder suggestion data.
    # TODO: Later generate smart suggestions from real schedule rules.
    suggestionData = {
        "suggestions": [],
        "ruleUsed": "placeholderRule",
    }
    return jsonify({"message": "Suggestions fetched (placeholder)", "data": suggestionData})


@app.put("/update_task/<int:taskId>")
@app.put("/api/updateTask/<int:taskId>")
def updateTaskApi(taskId):
    # This route updates one task in temporary in-memory list.
    # TODO: Later update task in PostgreSQL.
    updateData = request.get_json(silent=True) or {}
    taskIndex = findTaskIndex(taskId)

    if taskIndex == -1:
        return jsonify({"message": "Task not found"}), 404

    taskStore[taskIndex]["title"] = updateData.get("title", taskStore[taskIndex]["title"])
    taskStore[taskIndex]["category"] = updateData.get("category", taskStore[taskIndex]["category"])
    taskStore[taskIndex]["priority"] = updateData.get("priority", taskStore[taskIndex]["priority"])
    taskStore[taskIndex]["duration"] = updateData.get("duration", taskStore[taskIndex]["duration"])
    taskStore[taskIndex]["durationHours"] = updateData.get(
        "durationHours",
        taskStore[taskIndex]["durationHours"],
    )
    taskStore[taskIndex]["dueDate"] = updateData.get("dueDate", taskStore[taskIndex]["dueDate"])
    taskStore[taskIndex]["status"] = updateData.get("status", taskStore[taskIndex]["status"])

    return jsonify({"message": "Task updated (placeholder)", "task": taskStore[taskIndex]})


@app.delete("/delete_task/<int:taskId>")
@app.delete("/api/deleteTask/<int:taskId>")
def deleteTaskApi(taskId):
    # This route deletes one task from temporary in-memory list.
    # TODO: Later delete task from PostgreSQL.
    taskIndex = findTaskIndex(taskId)

    if taskIndex == -1:
        return jsonify({"message": "Task not found"}), 404

    deletedTask = taskStore.pop(taskIndex)
    return jsonify({"message": "Task deleted (placeholder)", "task": deletedTask})


@app.get("/analytics")
@app.get("/api/analytics")
def analyticsApi():
    # This route returns basic placeholder analytics.
    # TODO: Later calculate analytics using database records.
    analyticsData = buildAnalyticsData()
    return jsonify({"message": "Analytics fetched (placeholder)", "data": analyticsData})


if __name__ == "__main__":

    app.run(debug=True)
