// ===============================
// Dashboard JS – COMPLETO (FINAL)
// ===============================

// ---------- CSRF ----------
function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== "") {
    const cookies = document.cookie.split(";");
    for (let cookie of cookies) {
      cookie = cookie.trim();
      if (cookie.startsWith(name + "=")) {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
}

// ---------- Elements ----------
const container = document.getElementById("importsContainer");
const startBtn = document.getElementById("startImportBtn");

const tbody = document.getElementById("dataTable");
const prevBtn = document.getElementById("prevPage");
const nextBtn = document.getElementById("nextPage");
const pageInfo = document.getElementById("pageInfo");

// Metrics
const metricImports = document.getElementById("metric-imports");
const metricRows = document.getElementById("metric-rows");
const metricDone = document.getElementById("metric-done");
const metricRunning = document.getElementById("metric-running");

// Insight
const generateInsightBtn = document.getElementById("generateInsightBtn");
const insightContainer = document.getElementById("insightContainer");

// Charts
let educationChart;
let ageBucketChart;

// Pagination
let currentPage = 1;

// Polling control
let statusInterval = null;

// ===============================
// STATUS (Redis)
// ===============================
async function fetchImportsStatus() {
  try {
    const res = await fetch("/imports/status/");
    const data = await res.json();

    container.innerHTML = "";

    let done = 0;
    let running = 0;

    data.forEach(item => {
      if (item.status === "done") done++;
      if (item.status === "running") running++;
      container.innerHTML += renderCard(item);
    });

    metricImports.textContent = data.length;
    metricDone.textContent = done;
    metricRunning.textContent = running;

    return running > 0;
  } catch (e) {
    console.error("Erro ao buscar status:", e);
    return false;
  }
}

function startStatusPolling() {
  if (statusInterval) return;

  statusInterval = setInterval(async () => {
    const hasRunning = await fetchImportsStatus();
    if (!hasRunning) stopStatusPolling();
  }, 1000);
}

function stopStatusPolling() {
  if (statusInterval) {
    clearInterval(statusInterval);
    statusInterval = null;
  }
}

// ===============================
// CARD RENDER
// ===============================
function renderCard(item) {
  const isDone = item.status === "done";
  const isFailed = item.status === "failed";
  const isRunning = item.status === "running";

  const color = isDone
    ? "bg-green-500"
    : isFailed
    ? "bg-red-500"
    : "bg-indigo-500";

  let footerText = "";

  if (isRunning) {
    footerText = `${item.processed.toLocaleString()} registros processados`;
  } else if (isDone) {
    footerText = `Concluído — ${item.processed.toLocaleString()} registros`;
  } else if (isFailed) {
    footerText = `Erro após ${item.processed.toLocaleString()} registros`;
  }

  return `
    <div class="bg-slate-700 rounded-lg p-4">
      <div class="flex justify-between items-center mb-2">
        <span class="text-xs text-slate-300">${item.id}</span>
        <span class="text-xs px-2 py-1 rounded bg-slate-600">
          ${item.status}
        </span>
      </div>

      <div class="w-full bg-slate-600 rounded-full h-3 overflow-hidden">
        <div class="${color} h-3 transition-all" style="width:100%"></div>
      </div>

      <div class="text-right text-xs text-slate-400 mt-1">
        ${footerText}
      </div>
    </div>
  `;
}

// ===============================
// TABLE + PAGINATION
// ===============================
async function fetchTable(page = 1) {
  try {
    const res = await fetch(`/api/list/?page=${page}`);
    const data = await res.json();

    currentPage = data.page;
    renderTable(data.results);
    updatePagination(data);

    metricRows.textContent = data.total;
  } catch (e) {
    console.error("Erro ao buscar tabela:", e);
  }
}

function renderTable(rows) {
  tbody.innerHTML = "";

  rows.forEach(row => {
    tbody.innerHTML += `
      <tr class="border-b border-slate-700">
        <td class="py-2">${row.age ?? "-"}</td>
        <td>${row.job ?? "-"}</td>
        <td>${row.education ?? "-"}</td>
        <td class="text-center">
          <span class="px-2 py-1 rounded text-xs ${
            row.y ? "bg-green-600" : "bg-red-600"
          }">
            ${row.y ? "Sim" : "Não"}
          </span>
        </td>
      </tr>
    `;
  });
}

function updatePagination(meta) {
  prevBtn.disabled = !meta.has_previous;
  nextBtn.disabled = !meta.has_next;
  pageInfo.textContent = `Página ${meta.page} de ${meta.pages}`;
}

prevBtn.onclick = () => {
  if (currentPage > 1) fetchTable(currentPage - 1);
};

nextBtn.onclick = () => {
  fetchTable(currentPage + 1);
};

// ===============================
// CHARTS
// ===============================
async function fetchEducationChart() {
  const res = await fetch("/api/education_stats/");
  const data = await res.json();
  renderEducationChart(
    data.map(d => d.education),
    data.map(d => d.total)
  );
}

function renderEducationChart(labels, values) {
  const ctx = document.getElementById("educationChart").getContext("2d");
  if (educationChart) educationChart.destroy();

  educationChart = new Chart(ctx, {
    type: "bar",
    data: { labels, datasets: [{ data: values, backgroundColor: "#6366f1" }] },
    options: { plugins: { legend: { display: false } } }
  });
}

async function fetchAgeBucketChart() {
  const res = await fetch("/api/age_buckets/");
  const data = await res.json();
  renderAgeBucketChart(
    data.map(d => d.age_range),
    data.map(d => d.conversion)
  );
}

function renderAgeBucketChart(labels, values) {
  const ctx = document.getElementById("ageBucketChart").getContext("2d");
  if (ageBucketChart) ageBucketChart.destroy();

  ageBucketChart = new Chart(ctx, {
    type: "bar",
    data: { labels, datasets: [{ data: values, backgroundColor: "#38bdf8" }] },
    options: { plugins: { legend: { display: false } } }
  });
}

// ===============================
// LOAD LATEST INSIGHT (DB)
// ===============================
async function loadLatestInsight() {
  try {
    const res = await fetch("/llm/latest_insight/");
    const data = await res.json();

    if (!data.has_insight) {
      insightContainer.innerHTML = `
        <p class="italic text-slate-400">
          Nenhum insight gerado ainda.
        </p>
      `;
      return;
    }

    insightContainer.innerHTML = `
      <div class="space-y-3">
        <p class="font-semibold text-indigo-400">${data.title}</p>
        <div class="whitespace-pre-wrap">${data.content}</div>
        <p class="text-xs text-slate-400">
          🤖 ${data.model_name}
          ${data.tokens_used ? `• ${data.tokens_used} tokens` : ""}
          • ${data.created_at}
        </p>
      </div>
    `;
  } catch (e) {
    insightContainer.innerHTML = `
      <p class="text-red-400">
        Erro ao carregar insight salvo.
      </p>
    `;
  }
}

// ===============================
// AI INSIGHT – SWEETALERT (CONFIRMAÇÃO)
// ===============================
generateInsightBtn.addEventListener("click", async () => {

  const confirm = await Swal.fire({
    title: "Gerar insight inteligente?",
    text: "A IA irá analisar os dados atuais e gerar um insight executivo.",
    icon: "question",
    showCancelButton: true,
    confirmButtonText: "Sim, gerar insight",
    cancelButtonText: "Cancelar",
    confirmButtonColor: "#6366f1",
  });

  if (!confirm.isConfirmed) return;

  Swal.fire({
    title: "Gerando insight...",
    text: "Analisando os dados com inteligência artificial.",
    allowOutsideClick: false,
    didOpen: () => Swal.showLoading(),
  });

  try {
    const res = await fetch("/llm/generate_insight/", {
      method: "POST",
      headers: { "X-CSRFToken": getCookie("csrftoken") },
      credentials: "same-origin",
    });

    const data = await res.json();

    if (!res.ok) {
      throw new Error(data.error || "Erro ao gerar insight.");
    }

    Swal.close();

    insightContainer.innerHTML = `
      <div class="space-y-3">
        <p class="font-semibold text-indigo-400">${data.title}</p>
        <div class="whitespace-pre-wrap">${data.content}</div>
        <p class="text-xs text-slate-400">
          🤖 ${data.model_name}
          ${data.tokens_used ? `• ${data.tokens_used} tokens` : ""}
        </p>
      </div>
    `;

    Swal.fire({
      icon: "success",
      title: "Insight gerado!",
      timer: 1800,
      showConfirmButton: false,
    });

  } catch (err) {
    Swal.fire({
      icon: "error",
      title: "Erro ao gerar insight",
      text: err.message || "Falha inesperada.",
    });
  }
});

// ===============================
// ACTION – IMPORT
// ===============================
startBtn.addEventListener("click", async () => {
  const result = await Swal.fire({
    title: "Iniciar importação?",
    text: "Os dados serão processados em background.",
    icon: "question",
    showCancelButton: true,
    confirmButtonText: "Sim, importar",
    cancelButtonText: "Cancelar",
    confirmButtonColor: "#6366f1",
  });

  if (!result.isConfirmed) return;

  startBtn.disabled = true;
  startBtn.innerHTML = "Importando...";

  try {
    const res = await fetch("/imports/start/", {
      method: "POST",
      headers: { "X-CSRFToken": getCookie("csrftoken") },
      credentials: "same-origin",
    });

    if (!res.ok) throw new Error();

    await fetchImportsStatus();
    startStatusPolling();

    Swal.fire({
      title: "Importação iniciada!",
      icon: "success",
      timer: 2000,
      showConfirmButton: false,
    });
  } catch (err) {
    Swal.fire({
      title: "Erro",
      text: "Não foi possível iniciar a importação:" + err,
      icon: "error",
    });
  } finally {
    startBtn.innerHTML = "Nova Importação";
    startBtn.disabled = false;
  }
});

// ===============================
// INIT
// ===============================
(async () => {
  const hasRunning = await fetchImportsStatus();
  if (hasRunning) startStatusPolling();
})();

fetchTable();
fetchEducationChart();
fetchAgeBucketChart();
loadLatestInsight();
