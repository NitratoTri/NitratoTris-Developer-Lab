# Fixed Window Rate Limiter

A small, dependency-light Java library that limits how many operations a client can perform during an epoch-aligned time window.

## Requirements

- Java 21
- Maven 3.9+

## Run the tests

From this directory:

```bash
mvn test
```

## Usage

```java
import dev.nitratotri.ratelimiter.FixedWindowRateLimiter;
import java.time.Duration;

var limiter = new FixedWindowRateLimiter(5, Duration.ofMinutes(1));

if (limiter.tryAcquire("user-42")) {
    // Process the request.
} else {
    // Reject it, for example with HTTP 429 Too Many Requests.
}
```

Each key has an independent allowance. The example allows up to five successful acquisitions per one-minute window.

## Design

- **Fixed window:** time is divided into windows aligned to the Unix epoch. The allowance resets at the next boundary.
- **Concurrency:** a concurrent map stores per-key state and synchronizes updates to each individual key. Requests for separate keys do not share a lock.
- **Testable time:** the package-private constructor accepts a `Clock`, allowing deterministic boundary tests without sleeping.
- **No external runtime dependencies:** the implementation uses only the Java standard library.

## Complexity

For an existing key, acquisition is O(1) average time for the map lookup plus a short synchronized update. Memory is O(k), where k is the number of distinct keys seen. This first version intentionally does not evict inactive keys; a long-running service should add bounded storage or periodic expiry.

## Limitations

A fixed-window algorithm can allow a burst around a boundary (for example, requests immediately before and after the reset). It is process-local and does not coordinate limits across multiple application instances. For distributed deployments, use a shared store and an atomic operation (for example, a Redis Lua script), and consider a sliding-window or token-bucket algorithm.

This is a focused learning project, not a production-ready security boundary. A caller-controlled key must not be trusted as an authenticated identity.

## AI assistance

This contribution was prepared with AI assistance. Review the code, run the tests, and make changes you understand before presenting it as your own work.
