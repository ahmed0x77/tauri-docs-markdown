# https://v2.tauri.app/reference/javascript/http/

# @tauri-apps/plugin-http

Make HTTP requests with the Rust backend.

## [Security](https://v2.tauri.app/reference/javascript/http/#security)

This API has a scope configuration that forces you to restrict the URLs that can be accessed using glob patterns.

For instance, this scope configuration only allows making HTTP requests to all subdomains for`tauri.app`except for`https://private.tauri.app`:

```json
{  "permissions": [    {      "identifier": "http:default",      "allow": [{ "url": "https://*.tauri.app" }],      "deny": [{ "url": "https://private.tauri.app" }]    }  ]}
```

Trying to execute any API with a URL not configured on the scope results in a promise rejection due to denied access.

## [Interfaces](https://v2.tauri.app/reference/javascript/http/#interfaces)

[](https://v2.tauri.app/reference/javascript/http/)

### [ClientOptions](https://v2.tauri.app/reference/javascript/http/#clientoptions)

Options to configure the Rust client used to make fetch requests

#### [Since](https://v2.tauri.app/reference/javascript/http/#since)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/http/#properties)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/http/)`connectTimeout?` | `number` | Timeout in milliseconds | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L82](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L82) |
| [](https://v2.tauri.app/reference/javascript/http/)`danger?` | [`DangerousSettings`](https://v2.tauri.app/reference/javascript/http/#dangeroussettings) | Configuration for dangerous settings on the client such as disabling SSL verification. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L90](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L90) |
| [](https://v2.tauri.app/reference/javascript/http/)`maxRedirections?` | `number` | Defines the maximum number of redirects the client should follow. If set to 0, no redirects will be followed. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L80](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L80) |
| [](https://v2.tauri.app/reference/javascript/http/)`proxy?` | [`Proxy`](https://v2.tauri.app/reference/javascript/http/#proxy-1) | Configuration of a proxy that a Client should pass requests to. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L86](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L86) |

---

[](https://v2.tauri.app/reference/javascript/http/)

### [DangerousSettings](https://v2.tauri.app/reference/javascript/http/#dangeroussettings)

Configuration for dangerous settings on the client such as disabling SSL verification.

#### [Since](https://v2.tauri.app/reference/javascript/http/#since-1)

2.3.0

#### [Properties](https://v2.tauri.app/reference/javascript/http/#properties-1)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/http/)`acceptInvalidCerts?` | `boolean` | Disables SSL verification. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L102](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L102) |
| [](https://v2.tauri.app/reference/javascript/http/)`acceptInvalidHostnames?` | `boolean` | Disables hostname verification. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L106](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L106) |

---

[](https://v2.tauri.app/reference/javascript/http/)

### [Proxy](https://v2.tauri.app/reference/javascript/http/#proxy)

Configuration of a proxy that a Client should pass requests to.

#### [Since](https://v2.tauri.app/reference/javascript/http/#since-2)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/http/#properties-2)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/http/)`all?` | `string`|[`ProxyConfig`](https://v2.tauri.app/reference/javascript/http/#proxyconfig) | Proxy all traffic to the passed URL. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L40](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L40) |
| [](https://v2.tauri.app/reference/javascript/http/)`http?` | `string`|[`ProxyConfig`](https://v2.tauri.app/reference/javascript/http/#proxyconfig) | Proxy all HTTP traffic to the passed URL. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L44](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L44) |
| [](https://v2.tauri.app/reference/javascript/http/)`https?` | `string`|[`ProxyConfig`](https://v2.tauri.app/reference/javascript/http/#proxyconfig) | Proxy all HTTPS traffic to the passed URL. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L48](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L48) |

---

[](https://v2.tauri.app/reference/javascript/http/)

### [ProxyConfig](https://v2.tauri.app/reference/javascript/http/#proxyconfig)

#### [Properties](https://v2.tauri.app/reference/javascript/http/#properties-3)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/http/)`basicAuth?` | `object` | Set the`Proxy-Authorization`header using Basic auth. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L59](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L59) |
| [](https://v2.tauri.app/reference/javascript/http/)`basicAuth.password` | `string` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L61](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L61) |
| [](https://v2.tauri.app/reference/javascript/http/)`basicAuth.username` | `string` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L60](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L60) |
| [](https://v2.tauri.app/reference/javascript/http/)`noProxy?` | `string` | A configuration for filtering out requests that shouldn’t be proxied. Entries are expected to be comma-separated (whitespace between entries is ignored) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L67](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L67) |
| [](https://v2.tauri.app/reference/javascript/http/)`url` | `string` | The URL of the proxy server. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L55](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L55) |

## [Functions](https://v2.tauri.app/reference/javascript/http/#functions)

[](https://v2.tauri.app/reference/javascript/http/)

### [fetch()](https://v2.tauri.app/reference/javascript/http/#fetch)

```ts
function fetch(input, init?): Promise<Response>
```

Fetch a resource from the network. It returns a`Promise`that resolves to the`Response`to that`Request`, whether it is successful or not.

#### [Parameters](https://v2.tauri.app/reference/javascript/http/#parameters)

| Parameter | Type |
| --- | --- |
| `input` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL)|[`Request`](https://developer.mozilla.org/docs/Web/API/Request) |
| `init`? | `RequestInit`&[`ClientOptions`](https://v2.tauri.app/reference/javascript/http/#clientoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/http/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Response`](https://developer.mozilla.org/docs/Web/API/Response)>

#### [Example](https://v2.tauri.app/reference/javascript/http/#example)

```typescript
const response = await fetch("http://my.json.host/data.json");console.log(response.status);  // e.g. 200console.log(response.statusText); // e.g. "OK"const jsonData = await response.json();
```

#### [Since](https://v2.tauri.app/reference/javascript/http/#since-3)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L125](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/guest-js/index.ts#L125)