import { Observable, switchMap } from 'rxjs';

/**
 * Runs only the request associated with the latest query.
 * Unsubscribing the previous inner Observable also lets HttpClient abort
 * an in-flight HTTP request when a newer query arrives.
 */
export function latestRequest<TQuery, TResult>(
  queries: Observable<TQuery>,
  request: (query: TQuery) => Observable<TResult>
): Observable<TResult> {
  return queries.pipe(switchMap(request));
}
