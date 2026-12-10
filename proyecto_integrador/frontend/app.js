let token = sessionStorage.getItem("token") || "";
let tableroSeleccionado = null;

const $ = (id) => document.getElementById(id);
const msg = (t) => { $("mensaje").textContent = t; };

function mostrarError(res, data) {
  if (res.status === 401) { msg("401 - Sesión expirada o sin token. Vuelve a iniciar sesión."); token=""; sessionStorage.removeItem("token"); $("sec-app").style.display="none"; $("sec-login").style.display="block"; return true; }
  if (res.status === 403) { msg("403 - No tienes permiso para hacer eso (recurso de otro usuario o no eres admin)."); return true; }
  if (res.status === 422) { msg("422 - Datos inválidos. Revisa que el nombre/título no esté vacío."); return true; }
  if (!res.ok) { msg("Error " + res.status + ": " + (data.detail || JSON.stringify(data))); return true; }
  return false;
}

async function api(path, options={}) {
  const res = await fetch(path, {
    ...options,
    headers: { "Content-Type": "application/json", "Authorization": token ? "Bearer " + token : "", ...(options.headers||{}) }
  });
  const data = res.status === 204 ? null : await res.json().catch(()=>({}));
  return { res, data };
}

async function login() {
  const usuario = $("usuario").value.trim();
  const password = $("password").value.trim();
  if (!usuario || !password) { msg("422 - Escribe usuario y contraseña."); return; }
  const { res, data } = await api("/api/token", { method: "POST", body: JSON.stringify({ usuario, password }) });
  if (mostrarError(res, data)) return;
  token = data.access_token;
  sessionStorage.setItem("token", token);
  $("quien").textContent = usuario;
  $("sec-login").style.display = "none";
  $("sec-app").style.display = "block";
  msg("Login correcto ✅");
  cargarTableros();
}

async function cargarTableros() {
  const { res, data } = await api("/api/tableros");
  if (mostrarError(res, data)) return;
  const ul = $("lista-tableros"); ul.innerHTML = "";
  data.forEach(t => {
    const li = document.createElement("li");
    li.textContent = t.nombre + " - " + (t.descripcion || "");
    const btn = document.createElement("button");
    btn.textContent = "Ver tareas";
    btn.onclick = () => { tableroSeleccionado = t.id; $("tab-seleccionado").textContent = "Tablero: " + t.nombre + " (ID " + t.id + ")"; cargarTareas(); };
    li.appendChild(btn);
    ul.appendChild(li);
  });
  if (!data.length) ul.innerHTML = "<li>Sin tableros aún. Crea uno arriba.</li>";
}

async function crearTablero() {
  const nombre = $("tab-nombre").value.trim();
  const descripcion = $("tab-desc").value.trim();
  const { res, data } = await api("/api/tableros", { method: "POST", body: JSON.stringify({ nombre, descripcion }) });
  if (mostrarError(res, data)) return;
  msg("Tablero creado ✅");
  $("tab-nombre").value=""; $("tab-desc").value="";
  cargarTableros();
}

async function cargarTareas() {
  if (!tableroSeleccionado) return;
  const { res, data } = await api("/api/tableros/" + tableroSeleccionado + "/tareas");
  if (mostrarError(res, data)) return;
  const ul = $("lista-tareas"); ul.innerHTML = "";
  data.forEach(tarea => {
    const li = document.createElement("li");
    li.textContent = tarea.titulo + " [" + (tarea.estado || "pendiente") + "]";
    const btn = document.createElement("button");
    btn.textContent = "Eliminar";
    btn.className = "danger";
    btn.onclick = async () => {
      if (!confirm("¿Eliminar esta tarea?")) return;
      const r = await api("/api/tableros/" + tableroSeleccionado + "/tareas/" + tarea.id, { method: "DELETE" });
      if (r.res.status === 204) { msg("Tarea eliminada ✅"); cargarTareas(); return; }
      mostrarError(r.res, r.data);
    };
    li.appendChild(btn);
    ul.appendChild(li);
  });
  if (!data.length) ul.innerHTML = "<li>Sin tareas aún.</li>";
}

async function crearTarea() {
  if (!tableroSeleccionado) { msg("Primero selecciona un tablero con 'Ver tareas'."); return; }
  const titulo = $("tarea-titulo").value.trim();
  const { res, data } = await api("/api/tableros/" + tableroSeleccionado + "/tareas", { method: "POST", body: JSON.stringify({ titulo }) });
  if (mostrarError(res, data)) return;
  msg("Tarea creada ✅");
  $("tarea-titulo").value="";
  cargarTareas();
}

$("btn-login").addEventListener("click", login);
$("btn-logout").addEventListener("click", () => { token=""; sessionStorage.removeItem("token"); $("sec-app").style.display="none"; $("sec-login").style.display="block"; msg("Sesión cerrada."); });
$("btn-crear-tablero").addEventListener("click", crearTablero);
$("btn-crear-tarea").addEventListener("click", crearTarea);

if (token) { $("sec-login").style.display="none"; $("sec-app").style.display="block"; cargarTableros(); }