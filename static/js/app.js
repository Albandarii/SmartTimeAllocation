// This file handles very simple front-end actions for now.

const taskForm = document.getElementById("taskForm");
const voiceBtn = document.getElementById("voiceBtn");
const voiceNote = document.getElementById("voiceNote");

// This checks if speech API exists in the browser.
const speechApiSupported = "webkitSpeechRecognition" in window || "SpeechRecognition" in window;

if (!speechApiSupported) {
  voiceNote.textContent = "Speech input is not supported in this browser, please type.";
}

// This is a simple placeholder click action for voice button.
voiceBtn.addEventListener("click", () => {
  if (!speechApiSupported) {
    alert("Speech is not available in this browser.");
    return;
  }
  alert("Voice placeholder: speech to text will be added later.");
});

// This sends a basic task payload to placeholder Flask API.
taskForm.addEventListener("submit", async (event) => {
  event.preventDefault();

  const taskData = {
    title: document.getElementById("taskTitle").value,
    category: document.getElementById("taskCategory").value,
    priority: document.getElementById("taskPriority").value,
    duration: document.getElementById("taskDuration").value,
    dueDate: document.getElementById("taskDueDate").value,
  };

  try {
    const apiResponse = await fetch("/api/addTask", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(taskData),
    });

    const responseJson = await apiResponse.json();
    alert(responseJson.message || "Task saved.");
    taskForm.reset();
  } catch (errorData) {
    alert("Could not save task right now.");
  }
});
