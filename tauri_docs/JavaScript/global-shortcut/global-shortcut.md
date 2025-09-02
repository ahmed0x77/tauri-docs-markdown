# https://v2.tauri.app/reference/javascript/global-shortcut/

# @tauri-apps/plugin-global-shortcut

Register global shortcuts.

## [Interfaces](https://v2.tauri.app/reference/javascript/global-shortcut/#interfaces)

[](https://v2.tauri.app/reference/javascript/global-shortcut/)

### [ShortcutEvent](https://v2.tauri.app/reference/javascript/global-shortcut/#shortcutevent)

#### [Properties](https://v2.tauri.app/reference/javascript/global-shortcut/#properties)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/global-shortcut/)`id` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L15](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L15) |
| [](https://v2.tauri.app/reference/javascript/global-shortcut/)`shortcut` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L14](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L14) |
| [](https://v2.tauri.app/reference/javascript/global-shortcut/)`state` | `"Released"`|`"Pressed"` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L16](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L16) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/global-shortcut/#type-aliases)

[](https://v2.tauri.app/reference/javascript/global-shortcut/)

### [ShortcutHandler()](https://v2.tauri.app/reference/javascript/global-shortcut/#shortcuthandler)

```ts
type ShortcutHandler: (event) => void;
```

#### [Parameters](https://v2.tauri.app/reference/javascript/global-shortcut/#parameters)

| Parameter | Type |
| --- | --- |
| `event` | [`ShortcutEvent`](https://v2.tauri.app/reference/javascript/global-shortcut/#shortcutevent) |

#### [Returns](https://v2.tauri.app/reference/javascript/global-shortcut/#returns)

`void`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L19](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L19)

## [Functions](https://v2.tauri.app/reference/javascript/global-shortcut/#functions)

[](https://v2.tauri.app/reference/javascript/global-shortcut/)

### [isRegistered()](https://v2.tauri.app/reference/javascript/global-shortcut/#isregistered)

```ts
function isRegistered(shortcut): Promise<boolean>
```

Determines whether the given shortcut is registered by this application or not.

If the shortcut is registered by another application, it will still return`false`.

#### [Parameters](https://v2.tauri.app/reference/javascript/global-shortcut/#parameters-1)

| Parameter | Type | Description |
| --- | --- | --- |
| `shortcut` | `string` | shortcut definition, modifiers and key separated by ”+” e.g. CmdOrControl+Q |

#### [Returns](https://v2.tauri.app/reference/javascript/global-shortcut/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

#### [Example](https://v2.tauri.app/reference/javascript/global-shortcut/#example)

```typescript
import { isRegistered } from '@tauri-apps/plugin-global-shortcut';const isRegistered = await isRegistered('CommandOrControl+P');
```

#### [Since](https://v2.tauri.app/reference/javascript/global-shortcut/#since)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L117](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L117)

---

[](https://v2.tauri.app/reference/javascript/global-shortcut/)

### [register()](https://v2.tauri.app/reference/javascript/global-shortcut/#register)

```ts
function register(shortcuts, handler): Promise<void>
```

Register a global shortcut or a list of shortcuts.

The handler is called when any of the registered shortcuts are pressed by the user.

If the shortcut is already taken by another application, the handler will not be triggered.
Make sure the shortcut is as unique as possible while still taking user experience into consideration.

#### [Parameters](https://v2.tauri.app/reference/javascript/global-shortcut/#parameters-2)

| Parameter | Type | Description |
| --- | --- | --- |
| `shortcuts` | `string`|`string`[] | - |
| `handler` | [`ShortcutHandler`](https://v2.tauri.app/reference/javascript/global-shortcut/#shortcuthandler) | Shortcut handler callback - takes the triggered shortcut as argument |

#### [Returns](https://v2.tauri.app/reference/javascript/global-shortcut/#returns-2)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/global-shortcut/#example-1)

```typescript
import { register } from '@tauri-apps/plugin-global-shortcut';
// register a single hotkeyawait register('CommandOrControl+Shift+C', (event) => {  if (event.state === "Pressed") {      console.log('Shortcut triggered');  }});
// or register multiple hotkeys at onceawait register(['CommandOrControl+Shift+C', 'Alt+A'], (event) => {  console.log(`Shortcut ${event.shortcut} triggered`);});
```

#### [Since](https://v2.tauri.app/reference/javascript/global-shortcut/#since-1)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L51](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L51)

---

[](https://v2.tauri.app/reference/javascript/global-shortcut/)

### [unregister()](https://v2.tauri.app/reference/javascript/global-shortcut/#unregister)

```ts
function unregister(shortcuts): Promise<void>
```

Unregister a global shortcut or a list of shortcuts.

#### [Parameters](https://v2.tauri.app/reference/javascript/global-shortcut/#parameters-3)

| Parameter | Type |
| --- | --- |
| `shortcuts` | `string`|`string`[] |

#### [Returns](https://v2.tauri.app/reference/javascript/global-shortcut/#returns-3)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/global-shortcut/#example-2)

```typescript
import { unregister } from '@tauri-apps/plugin-global-shortcut';
// unregister a single hotkeyawait unregister('CmdOrControl+Space');
// or unregister multiple hotkeys at the same timeawait unregister(['CmdOrControl+Space', 'Alt+A']);
```

#### [Since](https://v2.tauri.app/reference/javascript/global-shortcut/#since-2)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L82](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L82)

---

[](https://v2.tauri.app/reference/javascript/global-shortcut/)

### [unregisterAll()](https://v2.tauri.app/reference/javascript/global-shortcut/#unregisterall)

```ts
function unregisterAll(): Promise<void>
```

Unregister all global shortcuts.

#### [Returns](https://v2.tauri.app/reference/javascript/global-shortcut/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/global-shortcut/#example-3)

```typescript
import { unregisterAll } from '@tauri-apps/plugin-global-shortcut';await unregisterAll();
```

#### [Since](https://v2.tauri.app/reference/javascript/global-shortcut/#since-3)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L98](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/global-shortcut/guest-js/index.ts#L98)