/**
 * Cloudflare Worker: Zero-Latency AI Crawler & Referral Attribution Logger
 *
 * Tracks ChatGPT-User, OAI-SearchBot, PerplexityBot, ClaudeBot, GPTBot,
 * and human AI-referral traffic (chatgpt.com / perplexity.ai) without adding latency
 * to the origin response (via ctx.waitUntil).
 */

const AI_BOT_PATTERNS = [
  { name: "ChatGPT-User", type: "user_triggered_search", re: /ChatGPT-User/i },
  { name: "OAI-SearchBot", type: "search_index", re: /OAI-SearchBot/i },
  { name: "PerplexityBot", type: "search_index", re: /PerplexityBot/i },
  { name: "Perplexity-User", type: "user_triggered_search", re: /Perplexity-User/i },
  { name: "ClaudeBot", type: "search_index", re: /ClaudeBot|Claude-Web/i },
  { name: "GPTBot", type: "training_crawler", re: /GPTBot/i },
  { name: "Google-Extended", type: "training_crawler", re: /Google-Extended/i },
];

function classifyAiTraffic(request) {
  const ua = request.headers.get("user-agent") || "";
  const referer = request.headers.get("referer") || "";

  for (const bot of AI_BOT_PATTERNS) {
    if (bot.re.test(ua)) {
      return { kind: "ai_bot", bot: bot.name, category: bot.type };
    }
  }
  if (/chatgpt\.com|perplexity\.ai|claude\.ai/i.test(referer)) {
    return { kind: "ai_referral", referer };
  }
  return null;
}

export default {
  async fetch(request, env, ctx) {
    const response = await fetch(request);
    const signal = classifyAiTraffic(request);

    if (signal && env.GEO_TELEMETRY_KV) {
      const url = new URL(request.url);
      const day = new Date().toISOString().slice(0, 10);
      const event = {
        ts: new Date().toISOString(),
        host: url.hostname,
        path: url.pathname,
        status: response.status,
        ...signal,
      };
      ctx.waitUntil(
        env.GEO_TELEMETRY_KV.put(
          `evt:${url.hostname}:${day}:${crypto.randomUUID()}`,
          JSON.stringify(event),
          { expirationTtl: 60 * 60 * 24 * 45 }
        )
      );
    }
    return response;
  },
};
