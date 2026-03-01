const apiUrl = "http://127.0.0.1:8000/tasks";
const taskList = document.getElementById("taskList");
const taskInput = document.getElementById("taskInput");
const addBtn = document.getElementById("addBtn");

// Görevleri çek
async function fetchTasks() {
    const res = await fetch(apiUrl);
    const tasks = await res.json();
    taskList.innerHTML = "";
    tasks.forEach(task => {
        const li = document.createElement("li");
        li.className = "list-group-item";
        li.textContent = task.title;

        const delBtn = document.createElement("button");
        delBtn.className = "btn btn-danger btn-sm";
        delBtn.textContent = "Sil";
        delBtn.onclick = () => deleteTask(task.id);

        li.appendChild(delBtn);
        taskList.appendChild(li);
    });
}

// Yeni görev ekle
async function addTask() {
    const title = taskInput.value;
    if (!title) return;
    const res = await fetch(apiUrl, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({id: Date.now(), title, completed: false})
    });
    taskInput.value = "";
    fetchTasks();
}

// Görev sil
async function deleteTask(id) {
    await fetch(`${apiUrl}/${id}`, { method: "DELETE" });
    fetchTasks();
}

addBtn.addEventListener("click", addTask);

// Sayfa yüklendiğinde görevleri getir
fetchTasks();