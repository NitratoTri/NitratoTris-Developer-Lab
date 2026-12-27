import test from 'node:test';
import assert from 'node:assert/strict';
import {
  formatDate,
  priorityLabel,
  statusLabel
} from '../.tmp/helpers/shared/ticket-format.js';
import {
  normalizeCreateTicketRequest
} from '../.tmp/helpers/shared/ticket-normalization.js';

test('maps every ticket status to a Spanish label', () => {
  assert.equal(statusLabel('OPEN'), 'Abierta');
  assert.equal(statusLabel('IN_PROGRESS'), 'En progreso');
  assert.equal(statusLabel('RESOLVED'), 'Resuelta');
});

test('maps every priority to a Spanish label', () => {
  assert.equal(priorityLabel('LOW'), 'Baja');
  assert.equal(priorityLabel('MEDIUM'), 'Media');
  assert.equal(priorityLabel('HIGH'), 'Alta');
  assert.equal(priorityLabel('URGENT'), 'Urgente');
});

test('formats a valid ISO date using the Spanish locale', () => {
  const formatted = formatDate('2026-11-28T08:00:00Z');
  assert.match(formatted, /2026/);
  assert.doesNotMatch(formatted, /Invalid Date/);
});

test('returns a fallback for an invalid date', () => {
  assert.equal(formatDate('not-a-date'), 'Fecha no disponible');
});

test('trims surrounding whitespace from ticket fields without changing priority', () => {
  assert.deepEqual(
    normalizeCreateTicketRequest({
      title: '  No puedo iniciar sesión  ',
      description: '  El formulario devuelve un error.  ',
      requesterEmail: '  Pablo@example.com  ',
      priority: 'HIGH'
    }),
    {
      title: 'No puedo iniciar sesión',
      description: 'El formulario devuelve un error.',
      requesterEmail: 'Pablo@example.com',
      priority: 'HIGH'
    }
  );
});

test('preserves internal whitespace when normalizing a ticket', () => {
  assert.equal(
    normalizeCreateTicketRequest({
      title: 'Error   al guardar',
      description: 'Primera línea\n  segunda línea',
      requesterEmail: 'pablo@example.com',
      priority: 'LOW'
    }).description,
    'Primera línea\n  segunda línea'
  );
});

test('normalization does not mutate the original ticket request', () => {
  const request = {
    title: '  Login issue  ',
    description: '  Cannot access the account.  ',
    requesterEmail: '  user@example.com  ',
    priority: 'MEDIUM'
  };
  const original = structuredClone(request);

  normalizeCreateTicketRequest(request);

  assert.deepEqual(request, original);
});

test('normalization is idempotent and turns whitespace-only fields into empty strings', () => {
  const request = {
    title: '   ',
    description: '\\t\\n',
    requesterEmail: ' user@example.com ',
    priority: 'URGENT'
  };

  const once = normalizeCreateTicketRequest(request);
  const twice = normalizeCreateTicketRequest(once);

  assert.deepEqual(once, {
    title: '',
    description: '',
    requesterEmail: 'user@example.com',
    priority: 'URGENT'
  });
  assert.deepEqual(twice, once);
});

