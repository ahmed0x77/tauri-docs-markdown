# https://v2.tauri.app/reference/javascript/window-state/

# @tauri-apps/plugin-window-state

## [Enumerations](https://v2.tauri.app/reference/javascript/window-state/#enumerations)

[](https://v2.tauri.app/reference/javascript/window-state/)

### [StateFlags](https://v2.tauri.app/reference/javascript/window-state/#stateflags)

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/window-state/#enumeration-members)

[](https://v2.tauri.app/reference/javascript/window-state/)

##### [ALL](https://v2.tauri.app/reference/javascript/window-state/#all)

```ts
ALL: 63;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L15](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L15)

[](https://v2.tauri.app/reference/javascript/window-state/)

##### [DECORATIONS](https://v2.tauri.app/reference/javascript/window-state/#decorations)

```ts
DECORATIONS: 16;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L13](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L13)

[](https://v2.tauri.app/reference/javascript/window-state/)

##### [FULLSCREEN](https://v2.tauri.app/reference/javascript/window-state/#fullscreen)

```ts
FULLSCREEN: 32;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L14](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L14)

[](https://v2.tauri.app/reference/javascript/window-state/)

##### [MAXIMIZED](https://v2.tauri.app/reference/javascript/window-state/#maximized)

```ts
MAXIMIZED: 4;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L11](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L11)

[](https://v2.tauri.app/reference/javascript/window-state/)

##### [POSITION](https://v2.tauri.app/reference/javascript/window-state/#position)

```ts
POSITION: 2;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L10](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L10)

[](https://v2.tauri.app/reference/javascript/window-state/)

##### [SIZE](https://v2.tauri.app/reference/javascript/window-state/#size)

```ts
SIZE: 1;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L9](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L9)

[](https://v2.tauri.app/reference/javascript/window-state/)

##### [VISIBLE](https://v2.tauri.app/reference/javascript/window-state/#visible)

```ts
VISIBLE: 8;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L12](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L12)

## [Functions](https://v2.tauri.app/reference/javascript/window-state/#functions)

[](https://v2.tauri.app/reference/javascript/window-state/)

### [filename()](https://v2.tauri.app/reference/javascript/window-state/#filename)

```ts
function filename(): Promise<string>
```

Get the name of the file used to store window state.

#### [Returns](https://v2.tauri.app/reference/javascript/window-state/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L44](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L44)

---

[](https://v2.tauri.app/reference/javascript/window-state/)

### [restoreState()](https://v2.tauri.app/reference/javascript/window-state/#restorestate)

```ts
function restoreState(label, flags?): Promise<void>
```

Restore the state for the specified window from disk.

#### [Parameters](https://v2.tauri.app/reference/javascript/window-state/#parameters)

| Parameter | Type |
| --- | --- |
| `label` | `string` |
| `flags`? | [`StateFlags`](https://v2.tauri.app/reference/javascript/window-state/#stateflags) |

#### [Returns](https://v2.tauri.app/reference/javascript/window-state/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L28](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L28)

---

[](https://v2.tauri.app/reference/javascript/window-state/)

### [restoreStateCurrent()](https://v2.tauri.app/reference/javascript/window-state/#restorestatecurrent)

```ts
function restoreStateCurrent(flags?): Promise<void>
```

Restore the state for the current window from disk.

#### [Parameters](https://v2.tauri.app/reference/javascript/window-state/#parameters-1)

| Parameter | Type |
| --- | --- |
| `flags`? | [`StateFlags`](https://v2.tauri.app/reference/javascript/window-state/#stateflags) |

#### [Returns](https://v2.tauri.app/reference/javascript/window-state/#returns-2)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L38](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L38)

---

[](https://v2.tauri.app/reference/javascript/window-state/)

### [saveWindowState()](https://v2.tauri.app/reference/javascript/window-state/#savewindowstate)

```ts
function saveWindowState(flags?): Promise<void>
```

Save the state of all open windows to disk.

#### [Parameters](https://v2.tauri.app/reference/javascript/window-state/#parameters-2)

| Parameter | Type |
| --- | --- |
| `flags`? | [`StateFlags`](https://v2.tauri.app/reference/javascript/window-state/#stateflags) |

#### [Returns](https://v2.tauri.app/reference/javascript/window-state/#returns-3)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L21](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/window-state/guest-js/index.ts#L21)