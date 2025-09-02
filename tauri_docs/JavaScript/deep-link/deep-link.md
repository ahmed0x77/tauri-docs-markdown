# https://v2.tauri.app/reference/javascript/deep-link/

# @tauri-apps/plugin-deep-link

## [Functions](https://v2.tauri.app/reference/javascript/deep-link/#functions)

[](https://v2.tauri.app/reference/javascript/deep-link/)

### [getCurrent()](https://v2.tauri.app/reference/javascript/deep-link/#getcurrent)

```ts
function getCurrent(): Promise<string[] | null>
```

Get the current URLs that triggered the deep link. Use this on app load to check whether your app was started via a deep link.

#### [Returns](https://v2.tauri.app/reference/javascript/deep-link/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`[] |`null`>

#### [Example](https://v2.tauri.app/reference/javascript/deep-link/#example)

```typescript
import { getCurrent } from '@tauri-apps/plugin-deep-link';const urls = await getCurrent();
```

#### [-Windows / Linux: This function reads the command line arguments and checks if there’s only one value, which must be an URL with scheme matching one of the configured values.](https://v2.tauri.app/reference/javascript/deep-link/#--windows--linux-this-function-reads-the-command-line-arguments-and-checks-if-theres-only-one-value-which-must-be-an-url-with-scheme-matching-one-of-the-configured-values)

Note that you must manually check the arguments when registering deep link schemes dynamically with [`Self::register`].
Additionally, the deep link might have been provided as a CLI argument so you should check if its format matches what you expect..

#### [Since](https://v2.tauri.app/reference/javascript/deep-link/#since)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/deep-link/guest-js/index.ts#L23](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/deep-link/guest-js/index.ts#L23)

---

[](https://v2.tauri.app/reference/javascript/deep-link/)

### [isRegistered()](https://v2.tauri.app/reference/javascript/deep-link/#isregistered)

```ts
function isRegistered(protocol): Promise<boolean>
```

Check whether the app is the default handler for the specified protocol.

#### [Parameters](https://v2.tauri.app/reference/javascript/deep-link/#parameters)

| Parameter | Type | Description |
| --- | --- | --- |
| `protocol` | `string` | The name of the protocol without`://`. |

#### [Returns](https://v2.tauri.app/reference/javascript/deep-link/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

#### [Example](https://v2.tauri.app/reference/javascript/deep-link/#example-1)

```typescript
import { isRegistered } from '@tauri-apps/plugin-deep-link';await isRegistered("my-scheme");
```

#### [-macOS / Android / iOS: Unsupported.](https://v2.tauri.app/reference/javascript/deep-link/#--macos--android--ios-unsupported)

#### [Since](https://v2.tauri.app/reference/javascript/deep-link/#since-1)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/deep-link/guest-js/index.ts#L80](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/deep-link/guest-js/index.ts#L80)

---

[](https://v2.tauri.app/reference/javascript/deep-link/)

### [onOpenUrl()](https://v2.tauri.app/reference/javascript/deep-link/#onopenurl)

```ts
function onOpenUrl(handler): Promise<UnlistenFn>
```

Helper function for the`deep-link://new-url`event to run a function each time the protocol is triggered while the app is running. Use`getCurrent`on app load to check whether your app was started via a deep link.

#### [Parameters](https://v2.tauri.app/reference/javascript/deep-link/#parameters-1)

| Parameter | Type |
| --- | --- |
| `handler` | (`urls`) =>`void` |

#### [Returns](https://v2.tauri.app/reference/javascript/deep-link/#returns-2)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`UnlistenFn`>

#### [Example](https://v2.tauri.app/reference/javascript/deep-link/#example-2)

```typescript
import { onOpenUrl } from '@tauri-apps/plugin-deep-link';await onOpenUrl((urls) => { console.log(urls) });
```

#### [-Windows / Linux: Unsupported without the single-instance plugin. The OS will spawn a new app instance passing the URL as a CLI argument.](https://v2.tauri.app/reference/javascript/deep-link/#--windows--linux-unsupported-without-the-single-instance-plugin-the-os-will-spawn-a-new-app-instance-passing-the-url-as-a-cli-argument)

#### [Since](https://v2.tauri.app/reference/javascript/deep-link/#since-2)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/deep-link/guest-js/index.ts#L99](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/deep-link/guest-js/index.ts#L99)

---

[](https://v2.tauri.app/reference/javascript/deep-link/)

### [register()](https://v2.tauri.app/reference/javascript/deep-link/#register)

```ts
function register(protocol): Promise<null>
```

Register the app as the default handler for the specified protocol.

#### [Parameters](https://v2.tauri.app/reference/javascript/deep-link/#parameters-2)

| Parameter | Type | Description |
| --- | --- | --- |
| `protocol` | `string` | The name of the protocol without`://`. For example, if you want your app to handle`tauri://`links, call this method with`tauri`as the protocol. |

#### [Returns](https://v2.tauri.app/reference/javascript/deep-link/#returns-3)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`>

#### [Example](https://v2.tauri.app/reference/javascript/deep-link/#example-3)

```typescript
import { register } from '@tauri-apps/plugin-deep-link';await register("my-scheme");
```

#### [-macOS / Android / iOS: Unsupported.](https://v2.tauri.app/reference/javascript/deep-link/#--macos--android--ios-unsupported-1)

#### [Since](https://v2.tauri.app/reference/javascript/deep-link/#since-3)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/deep-link/guest-js/index.ts#L42](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/deep-link/guest-js/index.ts#L42)

---

[](https://v2.tauri.app/reference/javascript/deep-link/)

### [unregister()](https://v2.tauri.app/reference/javascript/deep-link/#unregister)

```ts
function unregister(protocol): Promise<null>
```

Unregister the app as the default handler for the specified protocol.

#### [Parameters](https://v2.tauri.app/reference/javascript/deep-link/#parameters-3)

| Parameter | Type | Description |
| --- | --- | --- |
| `protocol` | `string` | The name of the protocol without`://`. |

#### [Returns](https://v2.tauri.app/reference/javascript/deep-link/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`>

#### [Example](https://v2.tauri.app/reference/javascript/deep-link/#example-4)

```typescript
import { unregister } from '@tauri-apps/plugin-deep-link';await unregister("my-scheme");
```

#### [-macOS / Linux / Android / iOS: Unsupported.](https://v2.tauri.app/reference/javascript/deep-link/#--macos--linux--android--ios-unsupported)

#### [Since](https://v2.tauri.app/reference/javascript/deep-link/#since-4)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/deep-link/guest-js/index.ts#L61](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/deep-link/guest-js/index.ts#L61)