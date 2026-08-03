const taskInput = document.getElementById("taskInput");
const taskList = document.getElementById("taskList");

// تحميل المهام عند فتح الصفحة
window.onload = loadTasks;

// جلب المهام من Flask
async function loadTasks() {
    const response = await fetch("/tasks");
    const tasks = await response.json();

    taskList.innerHTML = "";

    tasks.forEach(task => {

        const li = document.createElement("li");

        li.innerHTML = `
            <span style="cursor:pointer; ${task.done ? 'text-decoration:line-through;color:gray;' : ''}">
                ${task.title}
            </span>

            <div>
                <button onclick="toggleTask(${task.id})">
                    ${task.done ? "↩" : "✔"}
                </button>

                <button onclick="deleteTask(${task.id})">
                    🗑
                </button>
            </div>
        `;

        taskList.appendChild(li);
    });
}

// إضافة مهمة
async function addTask() {

    const title = taskInput.value.trim();

    if (title === "") return;

    await fetch("/add", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            title: title
        })
    });

    taskInput.value = "";

    loadTasks();
}

// إنهاء المهمة
async function toggleTask(id) {

    await fetch(`/toggle/${id}`, {
        method: "POST"
    });

    loadTasks();
}

// حذف المهمة
async function deleteTask(id) {

    await fetch(`/delete/${id}`, {
        method: "DELETE"
    });

    loadTasks();
}