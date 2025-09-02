# https://v2.tauri.app/reference/javascript/api/namespacewebview/

# webview

Provides APIs to create webviews, communicate with other webviews and manipulate the current webview.

#### [Webview events](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview-events)

Events can be listened to using[Webview.listen](https://v2.tauri.app/reference/javascript/api/namespacewebview/#listen):

```typescript
import { getCurrentWebview } from "@tauri-apps/api/webview";getCurrentWebview().listen("my-webview-event", ({ event, payload }) => { });
```

## [Classes](https://v2.tauri.app/reference/javascript/api/namespacewebview/#classes)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

### [Webview](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview)

Create new webview or get a handle to an existing one.

Webviews are identified by alabela unique identifier that can be used to reference it later.
It may only contain alphanumeric characters`a-zA-Z`plus the following special characters`-`,`/`,`:`and`_`.

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacewebview/#example)

```typescript
import { Window } from "@tauri-apps/api/window"import { Webview } from "@tauri-apps/api/webview"
const appWindow = new Window('uniqueLabel');
appWindow.once('tauri://created', async function () {  // `new Webview` Should be called after the window is successfully created,  // or webview may not be attached to the window since window is not created yet.
  // loading embedded asset:  const webview = new Webview(appWindow, 'theUniqueLabel', {    url: 'path/to/page.html',
    // create a webview with specific logical position and size    x: 0,    y: 0,    width: 800,    height: 600,  });  // alternatively, load a remote URL:  const webview = new Webview(appWindow, 'theUniqueLabel', {    url: 'https://github.com/tauri-apps/tauri',
    // create a webview with specific logical position and size    x: 0,    y: 0,    width: 800,    height: 600,  });
  webview.once('tauri://created', function () {    // webview successfully created  });  webview.once('tauri://error', function (e) {    // an error happened creating the webview  });
  // emit an event to the backend  await webview.emit("some-event", "data");  // listen to an event from the backend  const unlisten = await webview.listen("event-name", e => { });  unlisten();});
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewebview/#since)

2.0.0

#### [Extended by](https://v2.tauri.app/reference/javascript/api/namespacewebview/#extended-by)

* [`WebviewWindow`](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow)

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacewebview/#constructors)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [new Webview()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#new-webview)

```ts
new Webview(   window,   label,   options): Webview
```

Creates a new Webview.

| Parameter | Type | Description |
| --- | --- | --- |
| `window` | [`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window) | the window to add this webview to. |
| `label` | `string` | The unique webview label. Must be alphanumeric:`a-zA-Z-/:_`. |
| `options` | [`WebviewOptions`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webviewoptions) | - |

[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview)

The[Webview](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview)instance to communicate with the webview.

```typescript
import { Window } from '@tauri-apps/api/window'import { Webview } from '@tauri-apps/api/webview'const appWindow = new Window('my-label')
appWindow.once('tauri://created', async function() {  const webview = new Webview(appWindow, 'my-label', {    url: 'https://github.com/tauri-apps/tauri',
    // create a webview with specific logical position and size    x: 0,    y: 0,    width: 800,    height: 600,  });
  webview.once('tauri://created', function () {    // webview successfully created  });  webview.once('tauri://error', function (e) {    // an error happened creating the webview  });});
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L193](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L193)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewebview/#properties)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`label` | `string` | The webview label. It is a unique identifier for the webview, can be used to reference it later. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L154](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L154) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`listeners` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,[`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`any`>[]> | Local event listeners. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L159](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L159) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`window` | [`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window) | The window hosting this webview. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L156](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L156) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacewebview/#methods)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [clearAllBrowsingData()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#clearallbrowsingdata)

```ts
clearAllBrowsingData(): Promise<void>
```

Clears all browsing data for this webview.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().clearAllBrowsingData();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L588](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L588)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [close()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#close)

```ts
close(): Promise<void>
```

Closes the webview.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().close();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L435](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L435)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [emit()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#emit)

```ts
emit<T>(event, payload?): Promise<void>
```

Emits an event to all[targets](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget).

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `event` | `string` | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `payload`? | `T` | Event payload. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().emit('webview-loaded', { loggedIn: true, token: 'authToken' });
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L324](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L324)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [emitTo()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#emitto)

```ts
emitTo<T>(   target,   event,payload?): Promise<void>
```

Emits an event to all[targets](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget)matching the given target.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `target` | `string`|[`EventTarget`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget) | Label of the target Window/Webview/WebviewWindow or raw[EventTarget](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget)object. |
| `event` | `string` | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `payload`? | `T` | Event payload. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().emitTo('main', 'webview-loaded', { loggedIn: true, token: 'authToken' });
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L352](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L352)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [hide()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#hide)

```ts
hide(): Promise<void>
```

Hide the webview.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().hide();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L522](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L522)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [listen()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#listen)

```ts
listen<T>(event, handler): Promise<UnlistenFn>
```

Listen to an emitted event on this webview.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `event` | [`EventName`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventname) | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`T`> | Event handler. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';const unlisten = await getCurrentWebview().listen<string>('state-changed', (event) => {  console.log(`Got error: ${payload}`);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L261](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L261)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [onDragDropEvent()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#ondragdropevent)

```ts
onDragDropEvent(handler): Promise<UnlistenFn>
```

Listen to a file drop event.
The listener is triggered when the user hovers the selected files on the webview,
drops the files or cancels the operation.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<[`DragDropEvent`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#dragdropevent)> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWebview } from "@tauri-apps/api/webview";const unlisten = await getCurrentWebview().onDragDropEvent((event) => { if (event.payload.type === 'over') {   console.log('User hovering', event.payload.position); } else if (event.payload.type === 'drop') {   console.log('User dropped', event.payload.paths); } else {   console.log('File drop cancelled'); }});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

When the debugger panel is open, the drop position of this event may be inaccurate due to a known limitation.
To retrieve the correct drop position, please detach the debugger.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L640](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L640)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [once()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#once)

```ts
once<T>(event, handler): Promise<UnlistenFn>
```

Listen to an emitted event on this webview only once.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `event` | [`EventName`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventname) | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`T`> | Event handler. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';const unlisten = await getCurrent().once<null>('initialized', (event) => {  console.log(`Webview initialized!`);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L296](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L296)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [position()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#position)

```ts
position(): Promise<PhysicalPosition>
```

The position of the top-left hand corner of the webview’s client area relative to the top-left hand corner of the desktop.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)>

The webview’s position.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';const position = await getCurrentWebview().position();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L397](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L397)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [reparent()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#reparent)

```ts
reparent(window): Promise<void>
```

Moves this webview to the given label.

| Parameter | Type |
| --- | --- |
| `window` | `string`|[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)|[`WebviewWindow`](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().reparent('other-window');
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L571](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L571)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [setAutoResize()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#setautoresize)

```ts
setAutoResize(autoResize): Promise<void>
```

Sets whether the webview should automatically grow and shrink its size and position when the parent window resizes.

| Parameter | Type |
| --- | --- |
| `autoResize` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().setAutoResize(true);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L505](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L505)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [setBackgroundColor()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#setbackgroundcolor)

```ts
setBackgroundColor(color): Promise<void>
```

Specify the webview background color.

#### [Platfrom-specific:](https://v2.tauri.app/reference/javascript/api/namespacewebview/#platfrom-specific)

* macOS / iOS: Not implemented.
* Windows:On Windows 7, transparency is not supported and the alpha value will be ignored.On Windows higher than 7: translucent colors are not supported so any alpha value other than`0`will be replaced by`255`

| Parameter | Type |
| --- | --- |
| `color` | `null`|[`Color`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#color) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

2.1.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L606](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L606)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [setFocus()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#setfocus)

```ts
setFocus(): Promise<void>
```

Bring the webview to front and focus.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().setFocus();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L489](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L489)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [setPosition()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#setposition)

```ts
setPosition(position): Promise<void>
```

Sets the webview position.

| Parameter | Type | Description |
| --- | --- | --- |
| `position` | [`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)|[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)|[`Position`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#position) | The new position, in logical or physical pixels. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrent, LogicalPosition } from '@tauri-apps/api/webview';await getCurrentWebview().setPosition(new LogicalPosition(600, 500));
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L470](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L470)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [setSize()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#setsize)

```ts
setSize(size): Promise<void>
```

Resizes the webview.

| Parameter | Type | Description |
| --- | --- | --- |
| `size` | [`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)|[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)|[`Size`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#size) | The logical or physical size. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrent, LogicalSize } from '@tauri-apps/api/webview';await getCurrentWebview().setSize(new LogicalSize(600, 500));
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L452](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L452)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [setZoom()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#setzoom)

```ts
setZoom(scaleFactor): Promise<void>
```

Set webview zoom level.

| Parameter | Type |
| --- | --- |
| `scaleFactor` | `number` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().setZoom(1.5);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L554](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L554)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [show()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#show)

```ts
show(): Promise<void>
```

Show the webview.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().show();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L538](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L538)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [size()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#size)

```ts
size(): Promise<PhysicalSize>
```

The physical size of the webview’s client area.
The client area is the content of the webview, excluding the title bar and borders.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)>

The webview’s size.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';const size = await getCurrentWebview().size();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L414](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L414)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [getAll()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#getall)

```ts
static getAll(): Promise<Webview[]>
```

Gets a list of instances of`Webview`for all available webviews.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview)[]>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L238](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L238)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [getByLabel()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#getbylabel)

```ts
static getByLabel(label): Promise<null | Webview>
```

Gets the Webview for the webview associated with the given label.

| Parameter | Type | Description |
| --- | --- | --- |
| `label` | `string` | The webview label. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview)>

The Webview instance to communicate with the webview or null if the webview doesn’t exist.

```typescript
import { Webview } from '@tauri-apps/api/webview';const mainWebview = Webview.getByLabel('main');
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L224](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L224)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

##### [getCurrent()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#getcurrent)

```ts
static getCurrent(): Webview
```

Get an instance of`Webview`for the current webview.

[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L231](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L231)

## [Interfaces](https://v2.tauri.app/reference/javascript/api/namespacewebview/#interfaces)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

### [WebviewOptions](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webviewoptions)

Configuration for the webview to create.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewebview/#since-2)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewebview/#properties-1)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`acceptFirstMouse?` | `boolean` | Whether clicking an inactive webview also clicks through to the webview on macOS. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L745](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L745) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`allowLinkPreview?` | `boolean` | on macOS and iOS there is a link preview on long pressing links, this is enabled by default. see[https://docs.rs/objc2-web-kit/latest/objc2_web_kit/struct.WKWebView.html#method.allowsLinkPreview](https://docs.rs/objc2-web-kit/latest/objc2_web_kit/struct.WKWebView.html#method.allowsLinkPreview) | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L849](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L849) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`backgroundColor?` | [`Color`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#color) | Set the window and webview background color. Platform-specific: -macOS / iOS: Not implemented. -Windows: - On Windows 7, alpha channel is ignored. - On Windows 8 and newer, if alpha channel is not`0`, it will be ignored.Since2.1.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L821](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L821) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`backgroundThrottling?` | [`BackgroundThrottlingPolicy`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#backgroundthrottlingpolicy) | Change the default background throttling behaviour. By default, browsers use a suspend policy that will throttle timers and even unload the whole tab (view) to free resources after roughly 5 minutes when a view became minimized or hidden. This will pause all tasks until the documents visibility state changes back from hidden to visible by bringing the view back to the foreground. ## Platform-specific -Linux / Windows / Android: Unsupported. Workarounds like a pending WebLock transaction might suffice. -iOS: Supported since version 17.0+. -macOS: Supported since version 14.0+. see[https://github.com/tauri-apps/tauri/issues/5250#issuecomment-2569380578](https://github.com/tauri-apps/tauri/issues/5250#issuecomment-2569380578)Since2.3.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L840](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L840) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`devtools?` | `boolean` | Whether web inspector, which is usually called browser devtools, is enabled or not. Enabled by default. This API works indebugbuilds, but requires`devtools`feature flag to enable it inreleasebuilds. Platform-specific - macOS: This will call private functions onmacOS. - Android: Open`chrome://inspect/#devices`in Chrome to get the devtools window. Wry’s`WebView`devtools API isn’t supported on Android. - iOS: Open Safari > Develop > [Your Device Name] > [Your WebView] to get the devtools window.Since2.1.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L808](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L808) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`disableInputAccessoryView?` | `boolean` | Allows disabling the input accessory view on iOS. The accessory view is the view that appears above the keyboard when a text input element is focused. It usually displays a view with “Done”, “Next” buttons. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L856](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L856) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`dragDropEnabled?` | `boolean` | Whether the drag and drop is enabled or not on the webview. By default it is enabled. Disabling it is required to use HTML5 drag and drop on the frontend on Windows. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L741](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L741) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`focus?` | `boolean` | Whether the webview should have focus or notSince2.1.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L735](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L735) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`height` | `number` | The initial height. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L723](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L723) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`incognito?` | `boolean` | Whether or not the webview should be launched in incognito mode. Platform-specific -Android:Unsupported. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L757](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L757) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`javascriptDisabled?` | `boolean` | Whether we should disable JavaScript code execution on the webview or not. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L844](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L844) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`proxyUrl?` | `string` | The proxy URL for the WebView for all network requests. Must be either a`http://`or a`socks5://`URL. Platform-specific -macOS: Requires the`macos-proxy`feature flag and only compiles for macOS 14+. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L767](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L767) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`transparent?` | `boolean` | Whether the webview is transparent or not. Note that on`macOS`this requires the`macos-private-api`feature flag, enabled under`tauri.conf.json > app > macOSPrivateApi`. WARNING: Using private APIs on`macOS`prevents your application from being accepted to the`App Store`. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L729](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L729) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`url?` | `string` | Remote URL or local file path to open. - URL such as`https://github.com/tauri-apps`is opened directly on a Tauri webview. - data: URL such as`data:text/html,<html>...`is only supported with the`webview-data-url`Cargo feature for the`tauri`dependency. - local file path or route such as`/path/to/page.html`or`/users`is appended to the application URL (the devServer URL on development, or`tauri://localhost/`and`https://tauri.localhost/`on production). | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L715](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L715) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`useHttpsScheme?` | `boolean` | Sets whether the custom protocols should use`https://<scheme>.localhost`instead of the default`http://<scheme>.localhost`on Windows and Android. Defaults to`false`. #### Note Using a`https`scheme will NOT allow mixed content when trying to fetch`http`endpoints and therefore will not match the behavior of the`<scheme>://localhost`protocols used on macOS and Linux. #### Warning Changing this value between releases will change the IndexedDB, cookies and localstorage location and your app will not be able to access them.Since2.1.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L794](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L794) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`userAgent?` | `string` | The user agent for the webview. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L749](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L749) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`width` | `number` | The initial width. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L721](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L721) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`x` | `number` | The initial vertical position. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L717](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L717) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`y` | `number` | The initial horizontal position. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L719](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L719) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebview/)`zoomHotkeysEnabled?` | `boolean` | Whether page zooming by hotkeys is enabled Platform-specific: -Windows: Controls WebView2’s[`IsZoomControlEnabled`](https://learn.microsoft.com/en-us/microsoft-edge/webview2/reference/winrt/microsoft_web_webview2_core/corewebview2settings?view=webview2-winrt-1.0.2420.47#iszoomcontrolenabled)setting. -MacOS / Linux: Injects a polyfill that zooms in and out with`ctrl/command`+`-/=`, 20% in each step, ranging from 20% to 1000%. Requires`webview:allow-set-webview-zoom`permission -Android / iOS: Unsupported. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L779](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L779) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/api/namespacewebview/#type-aliases)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

### [Color](https://v2.tauri.app/reference/javascript/api/namespacewebview/#color)

```ts
type Color: [number, number, number] | [number, number, number, number] | object | string;
```

An RGBA color. Each value has minimum of 0 and maximum of 255.

It can be either a string`#ffffff`, an array of 3 or 4 elements or an object.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewebview/#since-3)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2079](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2079)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

### [DragDropEvent](https://v2.tauri.app/reference/javascript/api/namespacewebview/#dragdropevent)

```ts
type DragDropEvent: object | object | object | object;
```

The drag and drop event types.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L42](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L42)

## [Functions](https://v2.tauri.app/reference/javascript/api/namespacewebview/#functions)

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

### [getAllWebviews()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#getallwebviews)

```ts
function getAllWebviews(): Promise<Webview[]>
```

Gets a list of instances of`Webview`for all available webviews.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewebview/#returns-22)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview)[]>

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewebview/#since-4)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L69](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L69)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewebview/)

### [getCurrentWebview()](https://v2.tauri.app/reference/javascript/api/namespacewebview/#getcurrentwebview)

```ts
function getCurrentWebview(): Webview
```

Get an instance of`Webview`for the current webview.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewebview/#returns-23)

[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview)

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewebview/#since-5)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L53](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L53)