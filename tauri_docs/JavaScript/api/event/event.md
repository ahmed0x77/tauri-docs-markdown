# https://v2.tauri.app/reference/javascript/api/namespaceevent/

# event

The event system allows you to emit events to the backend and listen to events from it.

This package is also accessible with`window.__TAURI__.event`when[`app.withGlobalTauri`](https://v2.tauri.app/reference/config/#withglobaltauri)in`tauri.conf.json`is set to`true`.

## [Enumerations](https://v2.tauri.app/reference/javascript/api/namespaceevent/#enumerations)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [TauriEvent](https://v2.tauri.app/reference/javascript/api/namespaceevent/#taurievent)

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceevent/#since)

1.1.0

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/api/namespaceevent/#enumeration-members)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [DRAG_DROP](https://v2.tauri.app/reference/javascript/api/namespaceevent/#drag_drop)

```ts
DRAG_DROP: "tauri://drag-drop";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L71](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L71)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [DRAG_ENTER](https://v2.tauri.app/reference/javascript/api/namespaceevent/#drag_enter)

```ts
DRAG_ENTER: "tauri://drag-enter";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L69](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L69)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [DRAG_LEAVE](https://v2.tauri.app/reference/javascript/api/namespaceevent/#drag_leave)

```ts
DRAG_LEAVE: "tauri://drag-leave";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L72](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L72)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [DRAG_OVER](https://v2.tauri.app/reference/javascript/api/namespaceevent/#drag_over)

```ts
DRAG_OVER: "tauri://drag-over";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L70](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L70)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [WEBVIEW_CREATED](https://v2.tauri.app/reference/javascript/api/namespaceevent/#webview_created)

```ts
WEBVIEW_CREATED: "tauri://webview-created";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L68](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L68)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [WINDOW_BLUR](https://v2.tauri.app/reference/javascript/api/namespaceevent/#window_blur)

```ts
WINDOW_BLUR: "tauri://blur";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L64](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L64)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [WINDOW_CLOSE_REQUESTED](https://v2.tauri.app/reference/javascript/api/namespaceevent/#window_close_requested)

```ts
WINDOW_CLOSE_REQUESTED: "tauri://close-requested";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L61](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L61)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [WINDOW_CREATED](https://v2.tauri.app/reference/javascript/api/namespaceevent/#window_created)

```ts
WINDOW_CREATED: "tauri://window-created";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L67](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L67)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [WINDOW_DESTROYED](https://v2.tauri.app/reference/javascript/api/namespaceevent/#window_destroyed)

```ts
WINDOW_DESTROYED: "tauri://destroyed";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L62](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L62)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [WINDOW_FOCUS](https://v2.tauri.app/reference/javascript/api/namespaceevent/#window_focus)

```ts
WINDOW_FOCUS: "tauri://focus";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L63](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L63)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [WINDOW_MOVED](https://v2.tauri.app/reference/javascript/api/namespaceevent/#window_moved)

```ts
WINDOW_MOVED: "tauri://move";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L60](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L60)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [WINDOW_RESIZED](https://v2.tauri.app/reference/javascript/api/namespaceevent/#window_resized)

```ts
WINDOW_RESIZED: "tauri://resize";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L59](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L59)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [WINDOW_SCALE_FACTOR_CHANGED](https://v2.tauri.app/reference/javascript/api/namespaceevent/#window_scale_factor_changed)

```ts
WINDOW_SCALE_FACTOR_CHANGED: "tauri://scale-change";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L65](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L65)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

##### [WINDOW_THEME_CHANGED](https://v2.tauri.app/reference/javascript/api/namespaceevent/#window_theme_changed)

```ts
WINDOW_THEME_CHANGED: "tauri://theme-changed";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L66](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L66)

## [Interfaces](https://v2.tauri.app/reference/javascript/api/namespaceevent/#interfaces)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [Event<T>](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventt)

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#type-parameters)

| Type Parameter |
| --- |
| `T` |

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespaceevent/#properties)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespaceevent/)`event` | [`EventName`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventname) | Event name | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L32](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L32) |
| [](https://v2.tauri.app/reference/javascript/api/namespaceevent/)`id` | `number` | Event identifier used to unlisten | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L34](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L34) |
| [](https://v2.tauri.app/reference/javascript/api/namespaceevent/)`payload` | `T` | Event payload | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L36](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L36) |

---

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [Options](https://v2.tauri.app/reference/javascript/api/namespaceevent/#options)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespaceevent/#properties-1)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespaceevent/)`target?` | `string`|[`EventTarget`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget) | The event target to listen to, defaults to`{ kind: 'Any' }`, see[EventTarget](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget). If a string is provided, EventTarget.AnyLabel is used. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L52](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L52) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/api/namespaceevent/#type-aliases)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [EventCallback()<T>](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)

```ts
type EventCallback<T>: (event) => void;
```

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#type-parameters-1)

| Type Parameter |
| --- |
| `T` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#parameters)

| Parameter | Type |
| --- | --- |
| `event` | [`Event`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventt)<`T`> |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceevent/#returns)

`void`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L39](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L39)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [EventName](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventname)

```ts
type EventName: `${TauriEvent}` | string & Record<never, never>;
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L44](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L44)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [EventTarget](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget)

```ts
type EventTarget:  | object  | object  | object  | object  | object  | object;
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L22](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L22)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [UnlistenFn()](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)

```ts
type UnlistenFn: () => void;
```

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceevent/#returns-1)

`void`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L42](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L42)

## [Functions](https://v2.tauri.app/reference/javascript/api/namespaceevent/#functions)

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [emit()](https://v2.tauri.app/reference/javascript/api/namespaceevent/#emit)

```ts
function emit<T>(event, payload?): Promise<void>
```

Emits an event to all[targets](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget).

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#type-parameters-2)

| Type Parameter |
| --- |
| `T` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#parameters-1)

| Parameter | Type | Description |
| --- | --- | --- |
| `event` | `string` | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `payload`? | `T` | Event payload. |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceevent/#returns-2)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceevent/#example)

```typescript
import { emit } from '@tauri-apps/api/event';await emit('frontend-loaded', { loggedIn: true, token: 'authToken' });
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceevent/#since-1)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L186](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L186)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [emitTo()](https://v2.tauri.app/reference/javascript/api/namespaceevent/#emitto)

```ts
function emitTo<T>(   target,   event,payload?): Promise<void>
```

Emits an event to all[targets](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget)matching the given target.

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#type-parameters-3)

| Type Parameter |
| --- |
| `T` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#parameters-2)

| Parameter | Type | Description |
| --- | --- | --- |
| `target` | `string`|[`EventTarget`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget) | Label of the target Window/Webview/WebviewWindow or raw[EventTarget](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget)object. |
| `event` | `string` | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `payload`? | `T` | Event payload. |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceevent/#returns-3)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceevent/#example-1)

```typescript
import { emitTo } from '@tauri-apps/api/event';await emitTo('main', 'frontend-loaded', { loggedIn: true, token: 'authToken' });
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceevent/#since-2)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L208](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L208)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [listen()](https://v2.tauri.app/reference/javascript/api/namespaceevent/#listen)

```ts
function listen<T>(   event,   handler,options?): Promise<UnlistenFn>
```

Listen to an emitted event to any[target](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget).

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#type-parameters-4)

| Type Parameter |
| --- |
| `T` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#parameters-3)

| Parameter | Type | Description |
| --- | --- | --- |
| `event` | [`EventName`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventname) | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`T`> | Event handler callback. |
| `options`? | [`Options`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#options) | Event listening options. |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceevent/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceevent/#example-2)

```typescript
import { listen } from '@tauri-apps/api/event';const unlisten = await listen<string>('error', (event) => {  console.log(`Got error, payload: ${event.payload}`);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceevent/#since-3)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L113](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L113)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceevent/)

### [once()](https://v2.tauri.app/reference/javascript/api/namespaceevent/#once)

```ts
function once<T>(   event,   handler,options?): Promise<UnlistenFn>
```

Listens once to an emitted event to any[target](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget).

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#type-parameters-5)

| Type Parameter |
| --- |
| `T` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespaceevent/#parameters-4)

| Parameter | Type | Description |
| --- | --- | --- |
| `event` | [`EventName`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventname) | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`T`> | Event handler callback. |
| `options`? | [`Options`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#options) | Event listening options. |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceevent/#returns-5)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceevent/#example-3)

```typescript
import { once } from '@tauri-apps/api/event';interface LoadedPayload {  loggedIn: boolean,  token: string}const unlisten = await once<LoadedPayload>('loaded', (event) => {  console.log(`App is loaded, loggedIn: ${event.payload.loggedIn}, token: ${event.payload.token}`);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceevent/#since-4)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L157](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/event.ts#L157)