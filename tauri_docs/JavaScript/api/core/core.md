# https://v2.tauri.app/reference/javascript/api/namespacecore/

# core

Invoke your custom commands.

This package is also accessible with`window.__TAURI__.core`when[`app.withGlobalTauri`](https://v2.tauri.app/reference/config/#withglobaltauri)in`tauri.conf.json`is set to`true`.

## [Classes](https://v2.tauri.app/reference/javascript/api/namespacecore/#classes)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [Channel<T>](https://v2.tauri.app/reference/javascript/api/namespacecore/#channelt)

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#type-parameters)

| Type Parameter | Default type |
| --- | --- |
| `T` | `unknown` |

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacecore/#constructors)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

##### [new Channel()](https://v2.tauri.app/reference/javascript/api/namespacecore/#new-channel)

```ts
new Channel<T>(onmessage?): Channel<T>
```

| Parameter | Type |
| --- | --- |
| `onmessage`? | (`response`) =>`void` |

[`Channel`](https://v2.tauri.app/reference/javascript/api/namespacecore/#channelt)<`T`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L87](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L87)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacecore/#properties)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacecore/)`id` | `number` | The callback id returned from[`transformCallback`](https://v2.tauri.app/reference/javascript/api/namespacecore/#transformcallback) | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L79](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L79) |

#### [Accessors](https://v2.tauri.app/reference/javascript/api/namespacecore/#accessors)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

##### [onmessage](https://v2.tauri.app/reference/javascript/api/namespacecore/#onmessage)

```ts
get onmessage(): (response) => void
```

```ts
set onmessage(handler): void
```

| Parameter | Type |
| --- | --- |
| `handler` | (`response`) =>`void` |

`Function`

| Parameter | Type |
| --- | --- |
| `response` | `T` |

`void`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L142](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L142)

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacecore/#methods)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

##### [__TAURI_TO_IPC_KEY__()](https://v2.tauri.app/reference/javascript/api/namespacecore/#__tauri_to_ipc_key__)

```ts
__TAURI_TO_IPC_KEY__(): string
```

`string`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L146](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L146)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

##### [toJSON()](https://v2.tauri.app/reference/javascript/api/namespacecore/#tojson)

```ts
toJSON(): string
```

`string`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L150](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L150)

---

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [PluginListener](https://v2.tauri.app/reference/javascript/api/namespacecore/#pluginlistener)

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacecore/#constructors-1)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

##### [new PluginListener()](https://v2.tauri.app/reference/javascript/api/namespacecore/#new-pluginlistener)

```ts
new PluginListener(   plugin,   event,   channelId): PluginListener
```

| Parameter | Type |
| --- | --- |
| `plugin` | `string` |
| `event` | `string` |
| `channelId` | `number` |

[`PluginListener`](https://v2.tauri.app/reference/javascript/api/namespacecore/#pluginlistener)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L161](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L161)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacecore/#properties-1)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacecore/)`channelId` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L159](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L159) |
| [](https://v2.tauri.app/reference/javascript/api/namespacecore/)`event` | `string` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L158](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L158) |
| [](https://v2.tauri.app/reference/javascript/api/namespacecore/)`plugin` | `string` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L157](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L157) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacecore/#methods-1)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

##### [unregister()](https://v2.tauri.app/reference/javascript/api/namespacecore/#unregister)

```ts
unregister(): Promise<void>
```

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L167](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L167)

---

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [Resource](https://v2.tauri.app/reference/javascript/api/namespacecore/#resource)

A rust-backed resource stored through`tauri::Manager::resources_table`API.

The resource lives in the main process and does not exist
in the Javascript world, and thus will not be cleaned up automatiacally
except on application exit. If you want to clean it up early, call[`Resource.close`](https://v2.tauri.app/reference/javascript/api/namespacecore/#close)

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacecore/#example)

```typescript
import { Resource, invoke } from '@tauri-apps/api/core';export class DatabaseHandle extends Resource {  static async open(path: string): Promise<DatabaseHandle> {    const rid: number = await invoke('open_db', { path });    return new DatabaseHandle(rid);  }
  async execute(sql: string): Promise<void> {    await invoke('execute_sql', { rid: this.rid, sql });  }}
```

#### [Extended by](https://v2.tauri.app/reference/javascript/api/namespacecore/#extended-by)

* [`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image)
* [`TrayIcon`](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayicon)

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacecore/#constructors-2)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

##### [new Resource()](https://v2.tauri.app/reference/javascript/api/namespacecore/#new-resource)

```ts
new Resource(rid): Resource
```

| Parameter | Type |
| --- | --- |
| `rid` | `number` |

[`Resource`](https://v2.tauri.app/reference/javascript/api/namespacecore/#resource)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L313](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L313)

#### [Accessors](https://v2.tauri.app/reference/javascript/api/namespacecore/#accessors-1)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

##### [rid](https://v2.tauri.app/reference/javascript/api/namespacecore/#rid)

```ts
get rid(): number
```

`number`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L309](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L309)

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacecore/#methods-2)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

##### [close()](https://v2.tauri.app/reference/javascript/api/namespacecore/#close)

```ts
close(): Promise<void>
```

Destroys and cleans up this resource from memory.You should not call any method on this object anymore and should drop any reference to it.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L321](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L321)

## [Interfaces](https://v2.tauri.app/reference/javascript/api/namespacecore/#interfaces)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [InvokeOptions](https://v2.tauri.app/reference/javascript/api/namespacecore/#invokeoptions)

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacecore/#since)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacecore/#properties-2)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacecore/)`headers` | `HeadersInit` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L224](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L224) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/api/namespacecore/#type-aliases)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [InvokeArgs](https://v2.tauri.app/reference/javascript/api/namespacecore/#invokeargs)

```ts
type InvokeArgs: Record<string, unknown> | number[] | ArrayBuffer | Uint8Array;
```

Command arguments.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacecore/#since-1)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L218](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L218)

---

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [PermissionState](https://v2.tauri.app/reference/javascript/api/namespacecore/#permissionstate)

```ts
type PermissionState: "granted" | "denied" | "prompt" | "prompt-with-rationale";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L193](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L193)

## [Variables](https://v2.tauri.app/reference/javascript/api/namespacecore/#variables)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [SERIALIZE_TO_IPC_FN](https://v2.tauri.app/reference/javascript/api/namespacecore/#serialize_to_ipc_fn)

```ts
const SERIALIZE_TO_IPC_FN: "__TAURI_TO_IPC_KEY__" = '__TAURI_TO_IPC_KEY__';
```

A key to be used to implement a special function
on your types that define how your type should be serialized
when passing across the IPC.

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacecore/#example-1)

Given a type in Rust that looks like this

```rs
#[derive(serde::Serialize, serde::Deserialize)enum UserId {  String(String),  Number(u32),}
```

`UserId::String("id")`would be serialized into`{ String: "id" }`and so we need to pass the same structure back to Rust

```ts
import { SERIALIZE_TO_IPC_FN } from "@tauri-apps/api/core"
class UserIdString {  id  constructor(id) {    this.id = id  }
  [SERIALIZE_TO_IPC_FN]() {    return { String: this.id }  }}
class UserIdNumber {  id  constructor(id) {    this.id = id  }
  [SERIALIZE_TO_IPC_FN]() {    return { Number: this.id }  }}
type UserId = UserIdString | UserIdNumber
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L59](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L59)

## [Functions](https://v2.tauri.app/reference/javascript/api/namespacecore/#functions)

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [addPluginListener()](https://v2.tauri.app/reference/javascript/api/namespacecore/#addpluginlistener)

```ts
function addPluginListener<T>(   plugin,   event,cb): Promise<PluginListener>
```

Adds a listener to a plugin event.

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#type-parameters-1)

| Type Parameter |
| --- |
| `T` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#parameters-5)

| Parameter | Type |
| --- | --- |
| `plugin` | `string` |
| `event` | `string` |
| `cb` | (`payload`) =>`void` |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacecore/#returns-10)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PluginListener`](https://v2.tauri.app/reference/javascript/api/namespacecore/#pluginlistener)>

The listener object to stop listening to the events.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacecore/#since-2)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L182](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L182)

---

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [checkPermissions()](https://v2.tauri.app/reference/javascript/api/namespacecore/#checkpermissions)

```ts
function checkPermissions<T>(plugin): Promise<T>
```

Get permission state for a plugin.

This should be used by plugin authors to wrap their actual implementation.

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#type-parameters-2)

| Type Parameter |
| --- |
| `T` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#parameters-6)

| Parameter | Type |
| --- | --- |
| `plugin` | `string` |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacecore/#returns-11)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`T`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L200](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L200)

---

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [convertFileSrc()](https://v2.tauri.app/reference/javascript/api/namespacecore/#convertfilesrc)

```ts
function convertFileSrc(filePath, protocol): string
```

Convert a device file path to an URL that can be loaded by the webview.
Note that`asset:`and`http://asset.localhost`must be added to[`app.security.csp`](https://v2.tauri.app/reference/config/#csp-1)in`tauri.conf.json`.
Example CSP value:`"csp": "default-src 'self' ipc: http://ipc.localhost; img-src 'self' asset: http://asset.localhost"`to use the asset protocol on image sources.

Additionally,`"enable" : "true"`must be added to[`app.security.assetProtocol`](https://v2.tauri.app/reference/config/#assetprotocolconfig)in`tauri.conf.json`and its access scope must be defined on the`scope`array on the same`assetProtocol`object.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#parameters-7)

| Parameter | Type | Default value | Description |
| --- | --- | --- | --- |
| `filePath` | `string` | `undefined` | The file path. |
| `protocol` | `string` | `'asset'` | The protocol to use. Defaults to`asset`. You only need to set this when using a custom protocol. |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacecore/#returns-12)

`string`

the URL that can be used as source on the webview.

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacecore/#example-2)

```typescript
import { appDataDir, join } from '@tauri-apps/api/path';import { convertFileSrc } from '@tauri-apps/api/core';const appDataDirPath = await appDataDir();const filePath = await join(appDataDirPath, 'assets/video.mp4');const assetUrl = convertFileSrc(filePath);
const video = document.getElementById('my-video');const source = document.createElement('source');source.type = 'video/mp4';source.src = assetUrl;video.appendChild(source);video.load();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacecore/#since-3)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L280](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L280)

---

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [invoke()](https://v2.tauri.app/reference/javascript/api/namespacecore/#invoke)

```ts
function invoke<T>(   cmd,   args,options?): Promise<T>
```

Sends a message to the backend.

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#type-parameters-3)

| Type Parameter |
| --- |
| `T` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#parameters-8)

| Parameter | Type | Description |
| --- | --- | --- |
| `cmd` | `string` | The command name. |
| `args` | [`InvokeArgs`](https://v2.tauri.app/reference/javascript/api/namespacecore/#invokeargs) | The optional arguments to pass to the command. |
| `options`? | [`InvokeOptions`](https://v2.tauri.app/reference/javascript/api/namespacecore/#invokeoptions) | The request options. |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacecore/#returns-13)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`T`>

A promise resolving or rejecting to the backend response.

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacecore/#example-3)

```typescript
import { invoke } from '@tauri-apps/api/core';await invoke('login', { user: 'tauri', password: 'poiwe3h4r5ip3yrhtew9ty' });
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacecore/#since-4)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L242](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L242)

---

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [isTauri()](https://v2.tauri.app/reference/javascript/api/namespacecore/#istauri)

```ts
function isTauri(): boolean
```

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacecore/#returns-14)

`boolean`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L328](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L328)

---

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [requestPermissions()](https://v2.tauri.app/reference/javascript/api/namespacecore/#requestpermissions)

```ts
function requestPermissions<T>(plugin): Promise<T>
```

Request permissions.

This should be used by plugin authors to wrap their actual implementation.

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#type-parameters-4)

| Type Parameter |
| --- |
| `T` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#parameters-9)

| Parameter | Type |
| --- | --- |
| `plugin` | `string` |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacecore/#returns-15)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`T`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L209](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L209)

---

[](https://v2.tauri.app/reference/javascript/api/namespacecore/)

### [transformCallback()](https://v2.tauri.app/reference/javascript/api/namespacecore/#transformcallback)

```ts
function transformCallback<T>(callback?, once?): number
```

Stores the callback in a known location, and returns an identifier that can be passed to the backend.
The backend uses the identifier to`eval()`the callback.

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#type-parameters-5)

| Type Parameter | Default type |
| --- | --- |
| `T` | `unknown` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacecore/#parameters-10)

| Parameter | Type | Default value |
| --- | --- | --- |
| `callback`? | (`response`) =>`void` | `undefined` |
| `once`? | `boolean` | `false` |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacecore/#returns-16)

`number`

An unique identifier associated with the callback function.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacecore/#since-5)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L69](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L69)