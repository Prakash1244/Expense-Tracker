// Change this one value if your FastAPI server uses a different address or port.
const API_BASE_URL = "http://127.0.0.1:8000";

const expenseForm = document.getElementById("expenseForm");
const tableBody = document.getElementById("expenseTableBody");
const notice = document.getElementById("notice");
const updateDialog = document.getElementById("updateDialog");
const updateForm = document.getElementById("updateForm");

let expenses = [];
let selectedExpenseId = null;

function showNotice(message, type = "success") {
  notice.textContent = message;
  notice.className = `notice ${type}`;
  notice.hidden = false;
}

function hideNotice() {
  notice.hidden = true;
}

function formatCurrency(value) {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 2
  }).format(Number(value) || 0);
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, character => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[character]);
}

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {})
    }
  });

  const responseText = await response.text();
  let data = null;
  if (responseText) {
    try {
      data = JSON.parse(responseText);
    } catch {
      data = { detail: responseText };
    }
  }

  if (!response.ok) {
    const message = data?.detail || data?.message || `Request failed (${response.status})`;
    throw new Error(typeof message === "string" ? message : JSON.stringify(message));
  }
  return data;
}

async function loadExpenses() {
  tableBody.innerHTML = '<tr><td class="empty-state" colspan="5">Loading expenses…</td></tr>';
  try {
    const data = await request("/expenses/");
    // The backend returns a list, or a message object when there are no records.
    expenses = Array.isArray(data) ? data : [];
    renderExpenses();
    updateDashboard();
  } catch (error) {
    tableBody.innerHTML = '<tr><td class="empty-state" colspan="5">Could not load expenses. Check that the API is running.</td></tr>';
    showNotice(error.message, "error");
  }
}

function renderExpenses() {
  document.getElementById("tableCount").textContent = `${expenses.length} record${expenses.length === 1 ? "" : "s"}`;

  if (expenses.length === 0) {
    tableBody.innerHTML = '<tr><td class="empty-state" colspan="5">No expenses yet. Add your first expense above.</td></tr>';
    return;
  }

  tableBody.innerHTML = expenses.map(expense => `
    <tr>
      <td><strong>${escapeHtml(expense.name)}</strong></td>
      <td>${escapeHtml(expense.expense_date)}</td>
      <td><span class="category-pill">${escapeHtml(expense.category)}</span></td>
      <td class="numeric">${formatCurrency(expense.amount)}</td>
      <td>
        <div class="action-group">
          <button class="action-button" type="button" data-action="update" data-id="${escapeHtml(expense.id)}">Edit</button>
          <button class="action-button delete" type="button" data-action="delete" data-id="${escapeHtml(expense.id)}">Delete</button>
        </div>
      </td>
    </tr>
  `).join("");
}

function updateDashboard() {
  const total = expenses.reduce((sum, expense) => sum + (Number(expense.amount) || 0), 0);
  const highest = expenses.reduce((best, expense) => {
    return !best || Number(expense.amount) > Number(best.amount) ? expense : best;
  }, null);

  document.getElementById("totalAmount").textContent = formatCurrency(total);
  document.getElementById("expenseCount").textContent = String(expenses.length);
  document.getElementById("highestAmount").textContent = highest ? formatCurrency(highest.amount) : formatCurrency(0);
  document.getElementById("highestName").textContent = highest ? highest.name : "No expenses yet";
}

expenseForm.addEventListener("submit", async event => {
  event.preventDefault();
  hideNotice();

  const dateValue = document.getElementById("expenseDate").value;
  const [year, month, day] = dateValue.split("-");
  const payload = {
    name: document.getElementById("name").value.trim(),
    expense_date: `${month}/${day}/${year}`,
    amount: Number(document.getElementById("amount").value),
    category: document.getElementById("category").value.trim()
  };

  try {
    await request("/expenses/", {
      method: "POST",
      body: JSON.stringify(payload)
    });
    expenseForm.reset();
    showNotice("Expense added successfully.");
    await loadExpenses();
  } catch (error) {
    showNotice(error.message, "error");
  }
});

tableBody.addEventListener("click", async event => {
  const button = event.target.closest("button[data-action]");
  if (!button) return;

  const expenseId = button.dataset.id;
  const expense = expenses.find(item => item.id === expenseId);
  if (!expense) return;

  if (button.dataset.action === "update") {
    selectedExpenseId = expenseId;
    document.getElementById("updateExpenseName").textContent = expense.name;
    document.getElementById("updatedAmount").value = expense.amount;
    updateDialog.showModal();
    return;
  }

  if (button.dataset.action === "delete") {
    const confirmed = window.confirm(`Delete the expense "${expense.name}"?`);
    if (!confirmed) return;

    try {
      await request(`/expense/${encodeURIComponent(expenseId)}/`, { method: "DELETE" });
      showNotice("Expense deleted successfully.");
      await loadExpenses();
    } catch (error) {
      showNotice(error.message, "error");
    }
  }
});

updateForm.addEventListener("submit", async event => {
  event.preventDefault();
  if (!selectedExpenseId) return;

  const amount = Number(document.getElementById("updatedAmount").value);
  try {
    await request(`/expense/${encodeURIComponent(selectedExpenseId)}/`, {
      method: "PUT",
      body: JSON.stringify({ amount })
    });
    updateDialog.close();
    showNotice("Expense amount updated successfully.");
    selectedExpenseId = null;
    await loadExpenses();
  } catch (error) {
    showNotice(error.message, "error");
  }
});

document.getElementById("cancelUpdate").addEventListener("click", () => {
  updateDialog.close();
  selectedExpenseId = null;
});

document.getElementById("refreshButton").addEventListener("click", loadExpenses);

loadExpenses();
