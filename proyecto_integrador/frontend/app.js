let token = "";

async function cargarLibros() {
  const res = await fetch("/api/libros");
  const data = await res.json();
  const lista = document.getElementById("lista");
  lista.innerHTML = "";
  data.libros.forEach((libro) => {
    const li = document.createElement("li");
    li.textContent = libro.titulo + " (" + libro.anio + ")";
    lista.appendChild(li);
  });
}

async function login() {
  const res = await fetch("/api/token", {
    method: "POST",
    headers: { "Content-Type": "application/json", "Authorization": "Bearer " + token },
    body: JSON.stringify({ usuario: "ana", password: "secreta" }),
  });
  const data = await res.json();
  token = data.access_token;
}

document.getElementById("btn-cargar").addEventListener("click", cargarLibros);
cargarLibros();