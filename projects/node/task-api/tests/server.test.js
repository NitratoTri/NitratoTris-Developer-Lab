import test, { after, before } from 'node:test';
import assert from 'node:assert/strict';
import { createTaskServer } from '../server.js';

let server;
let baseUrl;

before(async () => {
  server = createTaskServer();
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  baseUrl = `http://127.0.0.1:${server.address().port}`;
});

after(async () => new Promise((resolve, reject) =>
  server.close(error => error ? reject(error) : resolve())));

async function json(path, options) {
  const response = await fetch(`${baseUrl}${path}`, options);
  return { response, body: response.status === 204 ? null : await response.json() };
}

test('health endpoint reports readiness', async () => {
  const { response, body } = await json('/health');
  assert.equal(response.status, 200);
  assert.deepEqual(body, { status: 'ok' });
});

test('creates, filters, completes and deletes a task', async () => {
  const created = await json('/tasks', {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ title: '  Study HTTP  ' })
  });
  assert.equal(created.response.status, 201);
  assert.equal(created.body.data.title, 'Study HTTP');
  assert.equal(created.body.data.completed, false);
  const id = created.body.data.id;

  assert.equal((await json('/tasks?completed=false')).body.data.length, 1);
  const updated = await json(`/tasks/${id}`, {
    method: 'PATCH',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ completed: true })
  });
  assert.equal(updated.body.data.completed, true);
  assert.equal((await json('/tasks?completed=false')).body.data.length, 0);

  const deleted = await json(`/tasks/${id}`, { method: 'DELETE' });
  assert.equal(deleted.response.status, 204);
  const missing = await json(`/tasks/${id}`, {
    method: 'PATCH',
    headers: { 'content-type': 'application/json' },
    body: '{"completed":false}'
  });
  assert.equal(missing.response.status, 404);
});

test('rejects invalid titles and malformed JSON', async () => {
  const invalid = await json('/tasks', {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: '{"title":"   "}'
  });
  assert.equal(invalid.response.status, 400);
  const malformed = await json('/tasks', {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: '{'
  });
  assert.equal(malformed.response.status, 400);
});

test('rejects invalid filters, missing tasks and unknown routes', async () => {
  assert.equal((await json('/tasks?completed=yes')).response.status, 400);
  assert.equal((await json('/tasks/missing', { method: 'DELETE' })).response.status, 404);
  assert.equal((await json('/unknown')).response.status, 404);
});
