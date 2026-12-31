import test from 'node:test';
import assert from 'node:assert/strict';
import { Observable, Subject } from 'rxjs';
import { latestRequest } from '../.tmp/helpers/shared/latest-request.js';

test('unsubscribes the previous request when a newer query arrives', () => {
  const queries = new Subject();
  const subscribers = new Map();
  const results = [];

  const subscription = latestRequest(queries, (query) => new Observable((subscriber) => {
    subscribers.set(query, subscriber);
  })).subscribe((result) => results.push(result));

  queries.next('older filter');
  queries.next('newer filter');

  assert.equal(subscribers.get('older filter').closed, true);
  assert.equal(subscribers.get('newer filter').closed, false);

  subscribers.get('older filter').next('stale response');
  subscribers.get('newer filter').next('current response');

  assert.deepEqual(results, ['current response']);
  subscription.unsubscribe();
});
