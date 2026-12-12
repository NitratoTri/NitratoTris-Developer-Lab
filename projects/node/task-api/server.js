import { createServer } from 'node:http';
import { randomUUID } from 'node:crypto';

const JSON_HEADERS = { 'content-type': 'application/json; charset=utf-8' };
const MAX_BODY_BYTES = 16 * 1024;

function send(response, status, payload) {
  response.writeHead(status, JSON_HEADERS);
  response.end(JSON.stringify(payload));
}

async function readJson(request) {
  let body = '';
  for await (const chunk of request) {
    body += chunk;
    if (Buffer.byteLength(body) > MAX_BODY_BYTES) {
      const error = new Error('Request body is too large');
      error.status = 413;
      throw error;
    }
  }
  try {
    return JSON.parse(body || '{}');
  } catch {
    const error = new Error('Request body must be valid JSON');
    error.status = 400;
    throw error;
  }
}

function validateTitle(value) {
  return typeof value === 'string' && value.trim().length > 0 && value.trim().length <= 120;
}

export function createTaskServer({ tasks = new Map() } = {}) {
  return createServer(async (request, response) => {
    const url = new URL(request.url, 'http://localhost');
    const segments = url.pathname.split('/').filter(Boolean);

    if (request.method === 'GET' && url.pathname === '/health') {
      return send(response, 200, { status: 'ok' });
    }

    if (segments[0] !== 'tasks' || segments.length > 2) {
      return send(response, 404, { error: 'Route not found' });
    }

    if (request.method === 'GET' && segments.length === 1) {
      const status = url.searchParams.get('completed');
      if (status !== null && status !== 'true' && status !== 'false') {
        return send(response, 400, { error: 'completed must be true or false' });
      }
      const result = [...tasks.values()].filter(task =>
        status === null || task.completed === (status === 'true'));
      return send(response, 200, { data: result });
    }

    if (request.method === 'POST' && segments.length === 1) {
      try {
        const body = await readJson(request);
        if (!validateTitle(body.title)) {
          return send(response, 400, { error: 'title must be a non-empty string of at most 120 characters' });
        }
        const task = {
          id: randomUUID(),
          title: body.title.trim(),
          completed: false,
          createdAt: new Date().toISOString()
        };
        tasks.set(task.id, task);
        return send(response, 201, { data: task });
      } catch (error) {
        return send(response, error.status ?? 400, { error: error.message });
      }
    }

    if (segments.length === 2 && request.method === 'PATCH') {
      const task = tasks.get(segments[1]);
      if (!task) return send(response, 404, { error: 'Task not found' });
      try {
        const body = await readJson(request);
        if (typeof body.completed !== 'boolean') {
          return send(response, 400, { error: 'completed must be a boolean' });
        }
        const updated = { ...task, completed: body.completed };
        tasks.set(updated.id, updated);
        return send(response, 200, { data: updated });
      } catch (error) {
        return send(response, error.status ?? 400, { error: error.message });
      }
    }

    if (segments.length === 2 && request.method === 'DELETE') {
      if (!tasks.has(segments[1])) return send(response, 404, { error: 'Task not found' });
      tasks.delete(segments[1]);
      response.writeHead(204);
      return response.end();
    }

    return send(response, 405, { error: 'Method not allowed' });
  });
}

if (process.argv[1] && new URL(import.meta.url).pathname === process.argv[1]) {
  const port = Number(process.env.PORT ?? 3000);
  createTaskServer().listen(port, () => {
    console.log(`Task API listening on http://localhost:${port}`);
  });
}
