# gimmeproxy API: free rotating proxy API

[gimmeproxy.com](https://gimmeproxy.com/) returns one random, verified public proxy per request. No account and no key for 240 requests per IP per day.

```sh
curl 'https://gimmeproxy.com/api/getProxy?curl=true'
# http://192.0.2.24:8080
```

Every proxy in the pool carried a real HTTPS request through it within the last 60 minutes, and live proxies are checked again about every 45 minutes. Each call draws again at random from that pool, which is the rotation.

This repository holds the API description and examples. The service itself is at [gimmeproxy.com](https://gimmeproxy.com/); the full reference is at [gimmeproxy.com/docs](https://gimmeproxy.com/docs).

## Quick start

Ask for a proxy, then send your request through it:

```sh
p=$(curl -s 'https://gimmeproxy.com/api/getProxy?curl=true&protocol=http')
curl -sS --connect-timeout 5 -m 30 -x "$p" https://example.com/
```

Without `curl=true` the answer is a JSON record:

```json
{
  "supportsHttps": true,
  "protocol": "http",
  "ip": "192.0.2.24",
  "port": "8080",
  "anonymityLevel": 1,
  "country": "US",
  "curl": "http://192.0.2.24:8080",
  "speed": 15.45,
  "verifiedSecondsAgo": 240
}
```

(Shortened. [`openapi.json`](openapi.json) lists every field.)

## Parameters

All are optional query parameters of `GET https://gimmeproxy.com/api/getProxy`.

| Parameter | Example | Meaning |
| --- | --- | --- |
| `country` | `US,DE` | Only these countries (ISO codes, comma-separated) |
| `notCountry` | `CN` | Not these countries |
| `protocol` | `socks5` | `http`, `socks4` or `socks5` |
| `port` | `8080` | An exact port |
| `minSpeed` | `100` | Minimum measured speed in KB/s |
| `maxCheckPeriod` | `600` | Verified at most this many seconds ago (default 3600) |
| `anonymityLevel` | `1` | 1: the destination saw the proxy's address, not yours |
| `curl` | `true` | Answer with `protocol://ip:port` only |
| `ipPort` | `true` | Answer with `ip:port` only |
| `api_key` | | A paid key: the plan's limits replace the free allowance |

Capability filters (`get`, `post`, `cookies`, `referer`, `user-agent`, `supportsHttps`) apply only with the value `true`. The `websites` filter needs a paid key.

When nothing matches, the answer is HTTP 200 with `{"error":"no more proxies left"}`. Loosen a filter and ask again.

## Limits

- 240 requests per IP per day without a key. `Rate-Limit-Remaining` and `Rate-Limit-Reset` in the response say what is left.
- Past the limit the API answers `429`.
- [Paid keys](https://gimmeproxy.com/pricing) raise the limit.

Each API call counts once, however many requests you send through the proxy it returned. Keeping a proxy until it fails uses far fewer calls than asking before every request.

## Examples

- [`examples/curl.sh`](examples/curl.sh): fetch a URL through a fresh proxy, retrying with another one on failure
- [`examples/rotate.py`](examples/rotate.py): rotation on failure with Python `requests`
- [`examples/fetch.mjs`](examples/fetch.mjs): Node.js with `undici`

## What to expect from public proxies

The proxies are public open proxies found on public lists and verified by gimmeproxy. They are shared with everyone, can be slow and can go offline between the check and your request. Set a timeout, and ask for another proxy when one fails.

A public proxy is run by a stranger. Over plain HTTP its operator can read and change what passes, so use HTTPS and keep logins and payments off public proxies.

gimmeproxy hands out proxy addresses. It does not carry your traffic.

## Community wrappers

Built by others on this API. They are not maintained by gimmeproxy.

| Language | Project |
| --- | --- |
| Python | [ericfourrier/gimmeproxy-api](https://github.com/ericfourrier/gimmeproxy-api), [DeyaaMuhammad/GimmeProxyApi](https://github.com/DeyaaMuhammad/GimmeProxyApi) |
| Node.js | [gimmeproxy](https://www.npmjs.com/package/gimmeproxy) ([mitom/gimmeproxy](https://github.com/mitom/gimmeproxy)), [gimmeproxy-request](https://www.npmjs.com/package/gimmeproxy-request) |
| Go | [simonfrey/proxyfy](https://github.com/simonfrey/proxyfy) (archived) |
| .NET | [DevEnterpriseSoftware/GimmeProxy](https://github.com/DevEnterpriseSoftware/GimmeProxy) |
| PHP | [lukeKuzmish/gimmeproxy](https://github.com/lukeKuzmish/gimmeproxy) |
| R | [getProxy](https://cran.r-project.org/package=getProxy) on CRAN |
| Shell | [disketteomelette/getproxies](https://github.com/disketteomelette/getproxies): refreshes Proxychains |

Wrote one? Open an issue and it gets listed.

## Links

- [API reference](https://gimmeproxy.com/docs)
- [Live proxy lists](https://gimmeproxy.com/free-proxy-list) by country and protocol
- [How proxies are verified](https://gimmeproxy.com/how-it-works)
- [Guides](https://gimmeproxy.com/guides): Python, cURL, SOCKS5 or HTTP, retries
- [Contact](https://gimmeproxy.com/contact)

The examples are under the MIT licence.
