document.addEventListener("DOMContentLoaded", () => {
  const listEl = document.getElementById("tasksList");
  const form = document.getElementById("taskForm");
  const input = document.getElementById("taskInput");
  const toast = document.getElementById("toast");

  async function fetchTasks() {
    const res = await fetch("/api/tasks");
    const data = await res.json();
    renderTasks(data.tasks || []);
  }

  function renderTasks(tasks) {
    listEl.innerHTML = "";
    if (!tasks.length) {
      listEl.innerHTML = '<div class="empty">✨ No futuristic tasks yet. Add one! 🚀</div>';
      return;
    }
    tasks.forEach(task => {
      const li = document.createElement("li");
      li.className = "task-item";

      const title = document.createElement("span");
      title.className = "task-title";
      if (task.done) title.classList.add("done");
      title.textContent = task.title;

      const toggleBtn = document.createElement("button");
      toggleBtn.className = "btn toggle";
      toggleBtn.textContent = task.done ? "Undo" : "Done";
      toggleBtn.onclick = async () => {
        await fetch(`/api/tasks/${task.id}/toggle`, { method: "POST" });
        showToast(task.done ? "Task marked as undone ❌" : "Task completed ✅");
        fetchTasks();
      };

      const delBtn = document.createElement("button");
      delBtn.className = "btn delete";
      delBtn.textContent = "Delete";
      delBtn.onclick = async () => {
        await fetch(`/api/tasks/${task.id}`, { method: "DELETE" });
        showToast("Task deleted 🗑️");
        fetchTasks();
      };

      li.appendChild(title);
      li.appendChild(toggleBtn);
      li.appendChild(delBtn);
      listEl.appendChild(li);
    });
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const title = input.value.trim();
    if (!title) return;
    await fetch("/api/tasks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title })
    });
    input.value = "";
    showToast("New task added 🚀");
    fetchTasks();
  });

  function showToast(message) {
    toast.textContent = message;
    toast.classList.add("show");
    setTimeout(() => { toast.classList.remove("show"); }, 2500);
  }

  fetchTasks();
});








