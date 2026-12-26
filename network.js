// Bound remote waits. Never automatically retry a write.
(() => {
  const request = window.fetch.bind(window);
  window.fetch = (url, options = {}) => {
    if (options.signal || !AbortSignal.timeout) return request(url, options);
    const timeout = options.method === 'POST' || String(url).includes('archive-api') ? 60000 : 18000;
    return request(url, {...options, signal: AbortSignal.timeout(timeout)});
  };
})();
