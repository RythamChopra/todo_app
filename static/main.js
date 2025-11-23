async function loadTasks() {
    const res = await fetch("/api/tasks");
    const tasks = await res.json();

    const list = document.getElementById("taskList");
    list.innerHTML = "";

    tasks.forEach(t => {
        const li = document.createElement("li");
        li.innerHTML = `
            <strong>${t.title}</strong> (status: ${t.status || "pending"})
            <button type="button" data-id="${t.id}" class="delete-btn">Delete</button>
        `;
        list.appendChild(li);
    });

    // attach delete handlers
    document.querySelectorAll(".delete-btn").forEach(btn => {
        btn.addEventListener("click", async (e) => {
            const id = e.target.getAttribute("data-id");
            await deleteTask(id);
        });
    });
}

async function deleteTask(id) {
    await fetch(`/api/tasks/${id}`, { method: "DELETE" });
    await loadTasks();
}

function setupForm() {
    const form = document.getElementById("taskForm");
    if (!form) return;

    form.addEventListener("submit", async (e) => {
        e.preventDefault();

        const title = document.getElementById("title").value;
        const description = document.getElementById("description").value;
        const due_date = document.getElementById("due_date").value;

        await fetch("/api/tasks", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                title,
                description,
                due_date,
                status: "pending"
            })
        });

        form.reset();
        await loadTasks();
    });
}

window.addEventListener("DOMContentLoaded", () => {
    setupForm();
    loadTasks();
});
