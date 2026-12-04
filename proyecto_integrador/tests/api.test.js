const request = require('supertest');
const app = require('../index');

const nuevaMascota = () => ({ nombre: 'Firulais', especie: 'Perro', raza: 'Labrador', edad: 3, dueno: 'Maria' });

describe('API Huellitas', () => {
  test('GET /mascotas debe responder 200', async () => {
    const res = await request(app).get('/mascotas');
    expect(res.statusCode).toBe(200);
  });

  test('POST /mascotas crea una mascota', async () => {
    const res = await request(app).post('/mascotas').send(nuevaMascota());
    expect(res.statusCode).toBe(201);
  });

  test('GET /mascotas/:id inexistente da 404', async () => {
    const res = await request(app).get('/mascotas/99999');
    expect(res.statusCode).toBe(404);
  });

  test('PUT /mascotas/:id actualiza', async () => {
    const creada = await request(app).post('/mascotas').send(nuevaMascota());
    const res = await request(app).put(`/mascotas/${creada.body.id}`).send({ nombre: 'Editada', especie: 'Perro', dueno: 'Maria' });
    expect(res.statusCode).toBe(200);
  });

  test('DELETE /mascotas/:id elimina', async () => {
    const creada = await request(app).post('/mascotas').send(nuevaMascota());
    const res = await request(app).delete(`/mascotas/${creada.body.id}`);
    expect(res.statusCode).toBe(200);
  });

  test('POST /mascotas sin nombre da 400', async () => {
    const res = await request(app).post('/mascotas').send({});
    expect(res.statusCode).toBe(400);
  });

  test('GET /mascotas/:id existente da 200', async () => {
    const creada = await request(app).post('/mascotas').send(nuevaMascota());
    const res = await request(app).get(`/mascotas/${creada.body.id}`);
    expect(res.statusCode).toBe(200);
  });

  test('PUT /mascotas/:id inexistente da 404', async () => {
    const res = await request(app).put('/mascotas/99999').send({ nombre: 'X', especie: 'Perro', dueno: 'Maria' });
    expect(res.statusCode).toBe(404);
  });
});