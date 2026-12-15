package dev.nitratotri.ratelimiter;

import java.time.Clock;
import java.time.Duration;
import java.util.Objects;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ConcurrentMap;

/**
 * Limits each client key to a fixed number of acquisitions per time window.
 *
 * <p>Windows are aligned to the epoch (rather than starting on the first
 * request). Calls for the same key are serialized; different keys can proceed
 * independently.</p>
 */
public final class FixedWindowRateLimiter {
    private final int limit;
    private final long windowMillis;
    private final Clock clock;
    private final ConcurrentMap<String, Window> windows = new ConcurrentHashMap<>();

    public FixedWindowRateLimiter(int limit, Duration window) {
        this(limit, window, Clock.systemUTC());
    }

    // Package-private clock injection keeps time-dependent tests deterministic.
    FixedWindowRateLimiter(int limit, Duration window, Clock clock) {
        if (limit <= 0) {
            throw new IllegalArgumentException("limit must be greater than zero");
        }
        Objects.requireNonNull(window, "window must not be null");
        if (window.isZero() || window.isNegative() || window.toMillis() == 0) {
            throw new IllegalArgumentException("window must be at least one millisecond");
        }
        this.limit = limit;
        this.windowMillis = window.toMillis();
        this.clock = Objects.requireNonNull(clock, "clock must not be null");
    }

    /**
     * Attempts to consume one request allowance for the supplied client key.
     *
     * @return true when the request is allowed; false when the limit is reached
     */
    public boolean tryAcquire(String key) {
        if (key == null || key.isBlank()) {
            throw new IllegalArgumentException("key must not be blank");
        }

        long windowId = Math.floorDiv(clock.millis(), windowMillis);
        Window window = windows.computeIfAbsent(key, ignored -> new Window());
        synchronized (window) {
            if (window.windowId != windowId) {
                window.windowId = windowId;
                window.requestCount = 0;
            }
            if (window.requestCount >= limit) {
                return false;
            }
            window.requestCount++;
            return true;
        }
    }

    private static final class Window {
        private long windowId = Long.MIN_VALUE;
        private int requestCount;
    }
}
