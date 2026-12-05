function classifyBot(ua) {
  const s = (ua || "").toLowerCase();
  if (!s) return "other";
  if (/chatgpt-user|oai-searchbot|perplexity-user|claude-user|claude-web|mistral-user/.test(s)) return "ai_search_fetch";
  if (/gptbot|claudebot|anthropic-ai|perplexitybot|ccbot|google-extended|bytespider|amazonbot|applebot-extended|meta-externalagent/.test(s)) return "ai_crawler";
  if (/googlebot|bingbot|duckduckbot|yandexbot|baiduspider|applebot|slurp/.test(s)) return "search_crawler";
  if (/python|httpx|aiohttp|requests|urllib|curl|wget|node-fetch|undici|axios|go-http-client|playwright|puppeteer/.test(s)) return "script_agent";
  if (/mozilla\/5\.0|chrome\/|safari\/|firefox\/|edg\//.test(s)) return "browser";
  return "other";
}

export async function onRequest(context) {
  const res = await context.next();
  const url = new URL(context.request.url);
  if (url.pathname === "/style.css" || url.pathname === "/favicon.ico") {
    return res;
  }
  const db = context.env && context.env.DB;
  if (db) {
    const h = context.request.headers;
    const ua = (h.get("user-agent") || "").slice(0, 300);
    const botClass = classifyBot(ua);
    const referer = (h.get("referer") || "").slice(0, 300);
    const country = (context.request.cf && context.request.cf.country) || "";
    const accept = (h.get("accept") || "").slice(0, 120);
    const ts = new Date().toISOString();
    context.waitUntil(
      db
        .prepare(
          "INSERT INTO hits (ts, path, query, method, status, ua, bot_class, referer, country, accept) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
        )
        .bind(ts, url.pathname, url.search.slice(0, 200), context.request.method, res.status, ua, botClass, referer, country, accept)
        .run()
        .catch(() => {})
    );
  }
  return res;
}
