'use strict';

/**
 * A small in-memory limiter: at most `max` submissions per visitor per form within the
 * window. Good enough for a single server; it resets when the server restarts.
 */
function createRateLimiter({ max, windowMinutes }) {
  const windowMs = windowMinutes * 60 * 1000;
  const hits = new Map();

  const timer = setInterval(() => {
    const cutoff = Date.now() - windowMs;
    for (const [key, times] of hits) {
      const recent = times.filter((t) => t > cutoff);
      if (recent.length) hits.set(key, recent);
      else hits.delete(key);
    }
  }, 60 * 1000);
  timer.unref();

  return function allow(key) {
    const now = Date.now();
    const recent = (hits.get(key) || []).filter((t) => t > now - windowMs);
    if (recent.length >= max) {
      hits.set(key, recent);
      return false;
    }
    recent.push(now);
    hits.set(key, recent);
    return true;
  };
}

module.exports = { createRateLimiter };
