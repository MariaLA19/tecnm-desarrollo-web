const express = require('express');
const app = express();
app.use(express.json());

let mascotas = [
  { id: 1, nombre: "Firulais", especie: "perro", raza: "Labrador", edad: 3, dueno: "Maria" },
  { id: 2, nombre: "Michi", especie: "gato", raza: "Siames", edad: 2, dueno: "Carlos" }
];

let duenos = [
  { id: 1, nombre: "Maria", telefono: "961-123-4567", ciudad: "Tuxtla" },
  { id: 2, nombre: "Carlos", telefono: "961-765-4321", ciudad: "Tuxtla" }
];

let citas = [
  { id: 1, mascotaId: 1, fecha: "2026-12-05", motivo: "Vacuna", estado: "pendiente" },
  { id: 2, mascotaId: 2, fecha: "2026-12-06", motivo: "Revisión", estado: "pendiente" }
];

let usuarios = [
  { id: 1, nombre: "Maria", correo: "maria@test.com", password: "1234" },
  { id: 2, nombre: "Carlos", correo: "carlos@test.com", password: "1234" }
];

let adopciones = [
  { id: 1, mascota: "Firulais", adoptante: "María" },
  { id: 2, mascota: "Michi", adoptante: "Carlos" }
];

app.get('/health', (req, res) => {
  res.json({ estado: "ok", servicio: "Veterinaria Huellitas" });
});

app.get('/mascotas', (req, res) => res.json(mascotas));

app.get('/mascotas/:id', (req, res) => {
  const m = mascotas.find(x => x.id == req.params.id);
  if (!m) return res.status(404).json({ error: "Mascota no encontrada" });
  res.json(m);
});

app.post('/mascotas', (req, res) => {
  const { nombre, especie, raza, edad, dueno } = req.body;
  if (!nombre || !especie || !dueno) {
    return res.status(400).json({ error: "Faltan nombre, especie o dueno" });
  }
  const nueva = { id: mascotas.length + 1, nombre, especie, raza, edad, dueno };
  mascotas.push(nueva);
  res.status(201).json(nueva);
});

app.put('/mascotas/:id', (req, res) => {
  const m = mascotas.find(x => x.id == req.params.id);
  if (!m) return res.status(404).json({ error: "Mascota no encontrada" });
  Object.assign(m, req.body);
  res.json(m);
});

app.delete('/mascotas/:id', (req, res) => {
  mascotas = mascotas.filter(x => x.id != req.params.id);
  res.json({ mensaje: "Mascota eliminada" });
});

app.get('/duenos', (req, res) => res.json(duenos));

app.post('/duenos', (req, res) => {
  const { nombre, telefono, correo } = req.body;
  if (!nombre || !telefono) {
    return res.status(400).json({ error: "Faltan nombre o telefono" });
  }
  const nuevo = { id: duenos.length + 1, nombre, telefono, correo };
  duenos.push(nuevo);
  res.status(201).json(nuevo);
});

app.get('/citas', (req, res) => res.json(citas));

app.post('/citas', (req, res) => {
  const { mascotaId, fecha, motivo } = req.body;
  if (!mascotaId || !fecha || !motivo) {
    return res.status(400).json({ error: "Faltan mascotaId, fecha o motivo" });
  }
  const nueva = { id: citas.length + 1, mascotaId, fecha, motivo, estado: "pendiente" };
  citas.push(nueva);
  res.status(201).json(nueva);
});

app.get('/usuarios', (req, res) => res.json(usuarios));

app.post('/usuarios', (req, res) => {
  const { nombre, correo, password } = req.body;
  if (!nombre || !correo || !password) {
    return res.status(400).json({ error: "Faltan nombre, correo o password" });
  }
  const nuevo = { id: usuarios.length + 1, nombre, correo, password };
  usuarios.push(nuevo);
  res.status(201).json(nuevo);
});

app.post('/login', (req, res) => {
  const { correo, password } = req.body;
  const u = usuarios.find(x => x.correo == correo && x.password == password);
  if (!u) return res.status(401).json({ error: "Correo o password incorrecto" });
  res.json({ mensaje: "Login correcto", usuario: u.nombre });
});

app.get('/adopciones', (req, res) => res.json(adopciones));

app.post('/adopciones', (req, res) => {
  const { mascota, adoptante } = req.body;
  if (!mascota || !adoptante) {
    return res.status(400).json({ error: "Falta mascota y adoptante" });
  }
  const nueva = { id: adopciones.length + 1, mascota, adoptante };
  adopciones.push(nueva);
  res.status(201).json(nueva);
});

if (require.main === module) {
  app.listen(3000, () => {
    console.log("Servidor Huellitas en http://localhost:3000");
  });
}

module.exports = app;