# https://v2.tauri.app/reference/javascript/process/

# @tauri-apps/plugin-process

Perform operations on the current process.

## [Functions](https://v2.tauri.app/reference/javascript/process/#functions)

[](https://v2.tauri.app/reference/javascript/process/)

### [exit()](https://v2.tauri.app/reference/javascript/process/#exit)

```ts
function exit(code): Promise<void>
```

Exits immediately with the given`exitCode`.

#### [Parameters](https://v2.tauri.app/reference/javascript/process/#parameters)

| Parameter | Type | Default value | Description |
| --- | --- | --- | --- |
| `code` | `number` | `0` | The exit code to use. |

#### [Returns](https://v2.tauri.app/reference/javascript/process/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/process/#example)

```typescript
import { exit } from '@tauri-apps/plugin-process';await exit(1);
```

#### [Since](https://v2.tauri.app/reference/javascript/process/#since)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/process/guest-js/index.ts#L25](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/process/guest-js/index.ts#L25)

---

[](https://v2.tauri.app/reference/javascript/process/)

### [relaunch()](https://v2.tauri.app/reference/javascript/process/#relaunch)

```ts
function relaunch(): Promise<void>
```

Exits the current instance of the app then relaunches it.

#### [Returns](https://v2.tauri.app/reference/javascript/process/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/process/#example-1)

```typescript
import { relaunch } from '@tauri-apps/plugin-process';await relaunch();
```

#### [Since](https://v2.tauri.app/reference/javascript/process/#since-1)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/process/guest-js/index.ts#L41](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/process/guest-js/index.ts#L41)