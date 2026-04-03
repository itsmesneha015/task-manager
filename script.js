let tasks = JSON.parse(localStorage.getItem("tasks")) || [];

function addTask() {
    let text = document.getElementById("taskInput").value;
    let date = document.getElementById("dueDate").value;

    if (text === "") return alert("Enter task!");

    tasks.push({ text, done: false, date });

    document.getElementById("taskInput").value = "";
    document.getElementById("dueDate").value = "";

    alert("Task added!");
    saveTasks();
}

function displayTasks() {
    let list = document.getElementById("taskList");
    list.innerHTML = "";

    tasks.forEach((task, i) => {
        let li = document.createElement("li");

        li.innerHTML = `
            <span onclick="toggleTask(${i})" class="${task.done ? 'completed' : ''}">
                ${task.text}<br>
                <small>${task.date || ""}</small>
            </span>

            <div>
                <button onclick="editTask(${i})">✏️</button>
                <button onclick="deleteTask(${i})">❌</button>
            </div>
        `;

        list.appendChild(li);
    });
}

function toggleTask(i) {
    tasks[i].done = !tasks[i].done;
    saveTasks();
}

function deleteTask(i) {
    tasks.splice(i, 1);
    saveTasks();
}

function editTask(i) {
    let newText = prompt("Edit task:", tasks[i].text);
    if (newText) tasks[i].text = newText;
    saveTasks();
}

function saveTasks() {
    localStorage.setItem("tasks", JSON.stringify(tasks));
    displayTasks();
    updateProgress();
}

function updateProgress() {
    let total = tasks.length;
    let done = tasks.filter(t => t.done).length;
    let percent = total ? (done / total) * 100 : 0;

    let bar = document.getElementById("progressBar");
    bar.style.width = percent + "%";
    bar.innerText = Math.round(percent) + "%";
}

function toggleDarkMode() {
    document.body.classList.toggle("dark");
}

displayTasks();
updateProgress();