// Fetch a URL through a fresh public proxy.
// npm install undici
import { ProxyAgent, fetch } from "undici";

const api = "https://gimmeproxy.com/api/getProxy?curl=true&protocol=http";

async function viaProxy(url, attempts = 8) {
  for (let i = 0; i < attempts; i++) {
    const proxy = await (await fetch(api)).text();
    if (proxy.startsWith("{")) continue; // {"error": ...}: nothing matched
    try {
      return await fetch(url, { dispatcher: new ProxyAgent(proxy), signal: AbortSignal.timeout(30_000) });
    } catch {
      // dead proxy: rotate
    }
  }
  throw new Error("no working proxy");
}

console.log((await viaProxy("https://example.com/")).status);
