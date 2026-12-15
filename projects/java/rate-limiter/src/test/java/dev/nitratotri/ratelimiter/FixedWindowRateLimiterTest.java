package dev.nitratotri.ratelimiter;

import static org.junit.jupiter.api.Assertions.*;

import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.time.ZoneId;
import java.time.ZoneOffset;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.atomic.AtomicInteger;
import org.junit.jupiter.api.Test;

class FixedWindowRateLimiterTest {
    @Test
    void allowsRequestsUpToTheLimitAndRejectsTheNextOne() {
        var limiter = new FixedWindowRateLimiter(2, Duration.ofSeconds(1),
                Clock.fixed(Instant.ofEpochMilli(1_000), ZoneOffset.UTC));

        assertTrue(limiter.tryAcquire("client-a"));
        assertTrue(limiter.tryAcquire("client-a"));
        assertFalse(limiter.tryAcquire("client-a"));
    }

    @Test
    void isolatesDifferentClientKeys() {
        var limiter = new FixedWindowRateLimiter(1, Duration.ofSeconds(1),
                Clock.fixed(Instant.ofEpochMilli(1_000), ZoneOffset.UTC));

        assertTrue(limiter.tryAcquire("client-a"));
        assertTrue(limiter.tryAcquire("client-b"));
        assertFalse(limiter.tryAcquire("client-a"));
    }

    @Test
    void resetsAllowanceAtTheNextEpochAlignedWindow() {
        var clock = new MutableClock(Instant.ofEpochMilli(1_000));
        var limiter = new FixedWindowRateLimiter(1, Duration.ofSeconds(1), clock);

        assertTrue(limiter.tryAcquire("client-a"));
        assertFalse(limiter.tryAcquire("client-a"));
        clock.setInstant(Instant.ofEpochMilli(2_000));
        assertTrue(limiter.tryAcquire("client-a"));
    }

    @Test
    void rejectsInvalidConfigurationAndKeys() {
        assertThrows(IllegalArgumentException.class,
                () -> new FixedWindowRateLimiter(0, Duration.ofSeconds(1)));
        assertThrows(IllegalArgumentException.class,
                () -> new FixedWindowRateLimiter(1, Duration.ZERO));
        var limiter = new FixedWindowRateLimiter(1, Duration.ofSeconds(1));
        assertThrows(IllegalArgumentException.class, () -> limiter.tryAcquire(" "));
        assertThrows(IllegalArgumentException.class, () -> limiter.tryAcquire(null));
    }

    @Test
    void concurrentRequestsNeverExceedTheConfiguredLimit() throws Exception {
        int limit = 25;
        int callers = 100;
        var limiter = new FixedWindowRateLimiter(limit, Duration.ofMinutes(1),
                Clock.fixed(Instant.ofEpochMilli(60_000), ZoneOffset.UTC));
        var accepted = new AtomicInteger();
        var ready = new CountDownLatch(callers);
        var start = new CountDownLatch(1);

        try (ExecutorService executor = Executors.newFixedThreadPool(10)) {
            @SuppressWarnings("unchecked")
            Future<?>[] tasks = new Future<?>[callers];
            for (int i = 0; i < callers; i++) {
                tasks[i] = executor.submit(() -> {
                    ready.countDown();
                    start.await();
                    if (limiter.tryAcquire("shared-client")) {
                        accepted.incrementAndGet();
                    }
                    return null;
                });
            }
            ready.await();
            start.countDown();
            for (Future<?> task : tasks) {
                task.get();
            }
        }

        assertEquals(limit, accepted.get());
    }

    private static final class MutableClock extends Clock {
        private Instant instant;

        private MutableClock(Instant instant) {
            this.instant = instant;
        }

        void setInstant(Instant instant) {
            this.instant = instant;
        }

        @Override
        public ZoneId getZone() {
            return ZoneOffset.UTC;
        }

        @Override
        public Clock withZone(ZoneId zone) {
            return this;
        }

        @Override
        public Instant instant() {
            return instant;
        }
    }
}
