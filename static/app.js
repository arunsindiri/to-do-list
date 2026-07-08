const form = document.getElementById("todo-form");
const input = document.getElementById("todo-input");
const list = document.getElementById("todo-list");

async function loadTodos() {
  const response = await fetch("/api/todos");
  const todos = await response.json();
  renderTodos(todos);
}

function renderTodos(todos) {
  if (!todos.length) {
    list.innerHTML = '<li class="empty">No tasks yet. Add one above.</li>';
    return;
  }

  list.innerHTML = todos
    .map(
      (todo) => `
        <li class="todo-item">
          <label>
            <input type="checkbox" data-id="${todo.id}" ${todo.completed ? "checked" : ""} />
            <span class="${todo.completed ? "completed" : ""}">${escapeHtml(todo.title)}</span>
          </label>
          <button class="delete-btn" data-id="${todo.id}">Delete</button>
        </li>
      `
    )
    .join("");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const title = input.value.trim();

  if (!title) return;

  await fetch("/api/todos", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title }),
  });

  input.value = "";
  await loadTodos();
});

list.addEventListener("change", async (event) => {
  if (event.target.matches('input[type="checkbox"]')) {
    const id = event.target.dataset.id;
    await fetch(`/api/todos/${id}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ completed: event.target.checked }),
    });
    await loadTodos();
  }
});

list.addEventListener("click", async (event) => {
  if (event.target.matches(".delete-btn")) {
    const id = event.target.dataset.id;
    await fetch(`/api/todos/${id}`, { method: "DELETE" });
    await loadTodos();
  }
});

function escapeHtml(text) {
  return text
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

loadTodos();
