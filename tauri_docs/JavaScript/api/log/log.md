# https://v2.tauri.app/reference/javascript/log/

# @tauri-apps/plugin-log

## [Enumerations](https://v2.tauri.app/reference/javascript/log/#enumerations)

[](https://v2.tauri.app/reference/javascript/log/)

### [LogLevel](https://v2.tauri.app/reference/javascript/log/#loglevel)

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/log/#enumeration-members)

[](https://v2.tauri.app/reference/javascript/log/)

##### [Debug](https://v2.tauri.app/reference/javascript/log/#debug)

```ts
Debug: 2;
```

The “debug” level.

Designates lower priority information.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L26](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L26)

[](https://v2.tauri.app/reference/javascript/log/)

##### [Error](https://v2.tauri.app/reference/javascript/log/#error)

```ts
Error: 5;
```

The “error” level.

Designates very serious errors.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L44](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L44)

[](https://v2.tauri.app/reference/javascript/log/)

##### [Info](https://v2.tauri.app/reference/javascript/log/#info)

```ts
Info: 3;
```

The “info” level.

Designates useful information.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L32](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L32)

[](https://v2.tauri.app/reference/javascript/log/)

##### [Trace](https://v2.tauri.app/reference/javascript/log/#trace)

```ts
Trace: 1;
```

The “trace” level.

Designates very low priority, often extremely verbose, information.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L20](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L20)

[](https://v2.tauri.app/reference/javascript/log/)

##### [Warn](https://v2.tauri.app/reference/javascript/log/#warn)

```ts
Warn: 4;
```

The “warn” level.

Designates hazardous situations.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L38](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L38)

## [Interfaces](https://v2.tauri.app/reference/javascript/log/#interfaces)

[](https://v2.tauri.app/reference/javascript/log/)

### [LogOptions](https://v2.tauri.app/reference/javascript/log/#logoptions)

#### [Properties](https://v2.tauri.app/reference/javascript/log/#properties)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/log/)`file?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L9](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L9) |
| [](https://v2.tauri.app/reference/javascript/log/)`keyValues?` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,`undefined`|`string`> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L11](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L11) |
| [](https://v2.tauri.app/reference/javascript/log/)`line?` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L10](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L10) |

## [Functions](https://v2.tauri.app/reference/javascript/log/#functions)

[](https://v2.tauri.app/reference/javascript/log/)

### [attachConsole()](https://v2.tauri.app/reference/javascript/log/#attachconsole)

```ts
function attachConsole(): Promise<UnlistenFn>
```

Attaches a listener that writes log entries to the console as they come in.

#### [Returns](https://v2.tauri.app/reference/javascript/log/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`UnlistenFn`>

a function to cancel the listener.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L277](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L277)

---

[](https://v2.tauri.app/reference/javascript/log/)

### [attachLogger()](https://v2.tauri.app/reference/javascript/log/#attachlogger)

```ts
function attachLogger(fn): Promise<UnlistenFn>
```

Attaches a listener for the log, and calls the passed function for each log entry.

#### [Parameters](https://v2.tauri.app/reference/javascript/log/#parameters)

| Parameter | Type | Description |
| --- | --- | --- |
| `fn` | `LoggerFn` |  |

#### [Returns](https://v2.tauri.app/reference/javascript/log/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`UnlistenFn`>

a function to cancel the listener.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L256](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L256)

---

[](https://v2.tauri.app/reference/javascript/log/)

### [debug()](https://v2.tauri.app/reference/javascript/log/#debug-1)

```ts
function debug(message, options?): Promise<void>
```

Logs a message at the debug level.

#### [Parameters](https://v2.tauri.app/reference/javascript/log/#parameters-1)

| Parameter | Type | Description |
| --- | --- | --- |
| `message` | `string` | # Examples`import { debug } from '@tauri-apps/plugin-log'; const pos = { x: 3.234, y: -1.223 }; debug(`New position: x: {pos.x}, y: {pos.y}`);` |
| `options`? | [`LogOptions`](https://v2.tauri.app/reference/javascript/log/#logoptions) | - |

#### [Returns](https://v2.tauri.app/reference/javascript/log/#returns-2)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L214](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L214)

---

[](https://v2.tauri.app/reference/javascript/log/)

### [error()](https://v2.tauri.app/reference/javascript/log/#error-1)

```ts
function error(message, options?): Promise<void>
```

Logs a message at the error level.

#### [Parameters](https://v2.tauri.app/reference/javascript/log/#parameters-2)

| Parameter | Type | Description |
| --- | --- | --- |
| `message` | `string` | # Examples`import { error } from '@tauri-apps/plugin-log'; const err_info = "No connection"; const port = 22; error(`Error: ${err_info} on port ${port}`);` |
| `options`? | [`LogOptions`](https://v2.tauri.app/reference/javascript/log/#logoptions) | - |

#### [Returns](https://v2.tauri.app/reference/javascript/log/#returns-3)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L148](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L148)

---

[](https://v2.tauri.app/reference/javascript/log/)

### [info()](https://v2.tauri.app/reference/javascript/log/#info-1)

```ts
function info(message, options?): Promise<void>
```

Logs a message at the info level.

#### [Parameters](https://v2.tauri.app/reference/javascript/log/#parameters-3)

| Parameter | Type | Description |
| --- | --- | --- |
| `message` | `string` | # Examples`import { info } from '@tauri-apps/plugin-log'; const conn_info = { port: 40, speed: 3.20 }; info(`Connected to port {conn_info.port} at {conn_info.speed} Mb/s`);` |
| `options`? | [`LogOptions`](https://v2.tauri.app/reference/javascript/log/#logoptions) | - |

#### [Returns](https://v2.tauri.app/reference/javascript/log/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L192](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L192)

---

[](https://v2.tauri.app/reference/javascript/log/)

### [trace()](https://v2.tauri.app/reference/javascript/log/#trace-1)

```ts
function trace(message, options?): Promise<void>
```

Logs a message at the trace level.

#### [Parameters](https://v2.tauri.app/reference/javascript/log/#parameters-4)

| Parameter | Type | Description |
| --- | --- | --- |
| `message` | `string` | # Examples`import { trace } from '@tauri-apps/plugin-log'; let pos = { x: 3.234, y: -1.223 }; trace(`Position is: x: {pos.x}, y: {pos.y}`);` |
| `options`? | [`LogOptions`](https://v2.tauri.app/reference/javascript/log/#logoptions) | - |

#### [Returns](https://v2.tauri.app/reference/javascript/log/#returns-5)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L236](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L236)

---

[](https://v2.tauri.app/reference/javascript/log/)

### [warn()](https://v2.tauri.app/reference/javascript/log/#warn-1)

```ts
function warn(message, options?): Promise<void>
```

Logs a message at the warn level.

#### [Parameters](https://v2.tauri.app/reference/javascript/log/#parameters-5)

| Parameter | Type | Description |
| --- | --- | --- |
| `message` | `string` | # Examples`import { warn } from '@tauri-apps/plugin-log'; const warn_description = "Invalid Input"; warn(`Warning! {warn_description}!`);` |
| `options`? | [`LogOptions`](https://v2.tauri.app/reference/javascript/log/#logoptions) | - |

#### [Returns](https://v2.tauri.app/reference/javascript/log/#returns-6)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L170](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/log/guest-js/index.ts#L170)