# https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/

# webviewWindow

## [References](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#references)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

### [Color](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#color)

Re-exports[Color](https://v2.tauri.app/reference/javascript/api/namespacewebview/#color)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

### [DragDropEvent](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#dragdropevent)

Re-exports[DragDropEvent](https://v2.tauri.app/reference/javascript/api/namespacewebview/#dragdropevent)

## [Classes](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#classes)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

### [WebviewWindow](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow)

Create new webview or get a handle to an existing one.

Webviews are identified by alabela unique identifier that can be used to reference it later.
It may only contain alphanumeric characters`a-zA-Z`plus the following special characters`-`,`/`,`:`and`_`.

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#example)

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

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#since)

2.0.0

#### [Extends](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#extends)

* [`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview).[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#constructors)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [new WebviewWindow()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#new-webviewwindow)

```ts
new WebviewWindow(label, options): WebviewWindow
```

Creates a new[Window](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)hosting a[Webview](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview).

| Parameter | Type | Description |
| --- | --- | --- |
| `label` | `string` | The unique webview label. Must be alphanumeric:`a-zA-Z-/:_`. |
| `options` | [`Omit`](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[`WebviewOptions`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webviewoptions),`"x"`|`"y"`|`"width"`|`"height"`> &[`WindowOptions`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#windowoptions) | - |

[`WebviewWindow`](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow)

The[WebviewWindow](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow)instance to communicate with the window and webview.

```typescript
import { WebviewWindow } from '@tauri-apps/api/webviewWindow'const webview = new WebviewWindow('my-label', {  url: 'https://github.com/tauri-apps/tauri'});webview.once('tauri://created', function () { // webview successfully created});webview.once('tauri://error', function (e) { // an error happened creating the webview});
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`constructor`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#constructors-1)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L75](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L75)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#properties)

| Property | Type | Description | Inherited from | Defined in |
| --- | --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)`label` | `string` | The webview label. It is a unique identifier for the webview, can be used to reference it later. | [`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`label`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#label) | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L51](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L51) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)`listeners` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,[`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`any`>[]> | Local event listeners. | [`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`listeners`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#listeners) | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L54](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L54) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)`window` | [`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window) | The window hosting this webview. | [`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview).[`window`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#window) | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L156](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L156) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#methods)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [center()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#center)

```ts
center(): Promise<void>
```

Centers the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().center();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`center`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#center)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L835](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L835)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [clearAllBrowsingData()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#clearallbrowsingdata)

```ts
clearAllBrowsingData(): Promise<void>
```

Clears all browsing data for this webview.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().clearAllBrowsingData();
```

[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview).[`clearAllBrowsingData`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#clearallbrowsingdata)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L588](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L588)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [clearEffects()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#cleareffects)

```ts
clearEffects(): Promise<void>
```

Clear any applied effects if possible.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`clearEffects`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#cleareffects)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1223](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1223)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [close()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#close)

```ts
close(): Promise<void>
```

Closes the webview.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().close();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`close`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#close)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L435](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L435)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [destroy()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#destroy)

```ts
destroy(): Promise<void>
```

Destroys the window. Behaves like[Window.close](https://v2.tauri.app/reference/javascript/api/namespacewindow/#close)but forces the window close instead of emitting a closeRequested event.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().destroy();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`destroy`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#destroy)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1160](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1160)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [emit()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#emit)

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

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`emit`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#emit)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L324](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L324)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [emitTo()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#emitto)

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

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`emitTo`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#emitto)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L352](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L352)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [hide()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#hide)

```ts
hide(): Promise<void>
```

Hide the webview.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().hide();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`hide`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#hide)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L522](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L522)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [innerPosition()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#innerposition)

```ts
innerPosition(): Promise<PhysicalPosition>
```

The position of the top-left hand corner of the window’s client area relative to the top-left hand corner of the desktop.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)>

The window’s inner position.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const position = await getCurrentWindow().innerPosition();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`innerPosition`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#innerposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L537](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L537)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [innerSize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#innersize)

```ts
innerSize(): Promise<PhysicalSize>
```

The physical size of the window’s client area.
The client area is the content of the window, excluding the title bar and borders.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)>

The window’s inner size.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const size = await getCurrentWindow().innerSize();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`innerSize`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#innersize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L570](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L570)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isAlwaysOnTop()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#isalwaysontop)

```ts
isAlwaysOnTop(): Promise<boolean>
```

Whether the window is configured to be always on top of other windows or not.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is visible or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const alwaysOnTop = await getCurrentWindow().isAlwaysOnTop();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isAlwaysOnTop`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isalwaysontop)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L817](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L817)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isClosable()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#isclosable)

```ts
isClosable(): Promise<boolean>
```

Gets the window’s native close button state.

Platform-specific

* iOS / Android:Unsupported.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window’s native close button is enabled or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const closable = await getCurrentWindow().isClosable();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isClosable`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isclosable)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L750](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L750)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isDecorated()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#isdecorated)

```ts
isDecorated(): Promise<boolean>
```

Gets the window’s current decorated state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is decorated or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const decorated = await getCurrentWindow().isDecorated();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isDecorated`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isdecorated)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L671](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L671)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isEnabled()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#isenabled)

```ts
isEnabled(): Promise<boolean>
```

Whether the window is enabled or disabled.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setEnabled(false);
```

2.0.0

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isEnabled`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isenabled)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L927](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L927)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isFocused()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#isfocused)

```ts
isFocused(): Promise<boolean>
```

Gets the window’s current focus state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is focused or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const focused = await getCurrentWindow().isFocused();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isFocused`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isfocused)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L655](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L655)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isFullscreen()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#isfullscreen)

```ts
isFullscreen(): Promise<boolean>
```

Gets the window’s current fullscreen state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is in fullscreen mode or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const fullscreen = await getCurrentWindow().isFullscreen();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isFullscreen`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isfullscreen)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L609](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L609)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isMaximizable()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#ismaximizable)

```ts
isMaximizable(): Promise<boolean>
```

Gets the window’s native maximize button state.

Platform-specific

* Linux / iOS / Android:Unsupported.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window’s native maximize button is enabled or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const maximizable = await getCurrentWindow().isMaximizable();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isMaximizable`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#ismaximizable)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L708](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L708)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isMaximized()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#ismaximized)

```ts
isMaximized(): Promise<boolean>
```

Gets the window’s current maximized state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is maximized or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const maximized = await getCurrentWindow().isMaximized();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isMaximized`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#ismaximized)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L639](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L639)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isMinimizable()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#isminimizable)

```ts
isMinimizable(): Promise<boolean>
```

Gets the window’s native minimize button state.

Platform-specific

* Linux / iOS / Android:Unsupported.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window’s native minimize button is enabled or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const minimizable = await getCurrentWindow().isMinimizable();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isMinimizable`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isminimizable)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L729](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L729)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isMinimized()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#isminimized)

```ts
isMinimized(): Promise<boolean>
```

Gets the window’s current minimized state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const minimized = await getCurrentWindow().isMinimized();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isMinimized`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isminimized)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L623](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L623)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isResizable()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#isresizable)

```ts
isResizable(): Promise<boolean>
```

Gets the window’s current resizable state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is resizable or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const resizable = await getCurrentWindow().isResizable();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isResizable`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isresizable)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L687](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L687)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [isVisible()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#isvisible)

```ts
isVisible(): Promise<boolean>
```

Gets the window’s current visible state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is visible or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const visible = await getCurrentWindow().isVisible();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`isVisible`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isvisible)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L766](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L766)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [listen()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#listen)

```ts
listen<T>(event, handler): Promise<UnlistenFn>
```

Listen to an emitted event on this webivew window.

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
import { WebviewWindow } from '@tauri-apps/api/webviewWindow';const unlisten = await WebviewWindow.getCurrent().listen<string>('state-changed', (event) => {  console.log(`Got error: ${payload}`);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`listen`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#listen)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L155](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L155)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [maximize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#maximize)

```ts
maximize(): Promise<void>
```

Maximizes the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().maximize();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`maximize`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#maximize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1030](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1030)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [minimize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#minimize)

```ts
minimize(): Promise<void>
```

Minimizes the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().minimize();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`minimize`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#minimize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1078](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1078)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [onCloseRequested()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#oncloserequested)

```ts
onCloseRequested(handler): Promise<UnlistenFn>
```

Listen to window close requested. Emitted when the user requests to closes the window.

| Parameter | Type |
| --- | --- |
| `handler` | (`event`) =>`void`|[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";import { confirm } from '@tauri-apps/api/dialog';const unlisten = await getCurrentWindow().onCloseRequested(async (event) => {  const confirmed = await confirm('Are you sure?');  if (!confirmed) {    // user did not confirm closing the window; let's prevent it    event.preventDefault();  }});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`onCloseRequested`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#oncloserequested)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1885](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1885)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [onDragDropEvent()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#ondragdropevent)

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

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`onDragDropEvent`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#ondragdropevent)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L640](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L640)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [onFocusChanged()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#onfocuschanged)

```ts
onFocusChanged(handler): Promise<UnlistenFn>
```

Listen to window focus change.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`boolean`> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";const unlisten = await getCurrentWindow().onFocusChanged(({ payload: focused }) => { console.log('Focus changed, window is focused? ' + focused);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`onFocusChanged`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#onfocuschanged)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2001](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2001)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [onMoved()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#onmoved)

```ts
onMoved(handler): Promise<UnlistenFn>
```

Listen to window move.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";const unlisten = await getCurrentWindow().onMoved(({ payload: position }) => { console.log('Window moved', position);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`onMoved`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#onmoved)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1856](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1856)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [onResized()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#onresized)

```ts
onResized(handler): Promise<UnlistenFn>
```

Listen to window resize.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";const unlisten = await getCurrentWindow().onResized(({ payload: size }) => { console.log('Window resized', size);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`onResized`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#onresized)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1832](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1832)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [onScaleChanged()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#onscalechanged)

```ts
onScaleChanged(handler): Promise<UnlistenFn>
```

Listen to window scale change. Emitted when the window’s scale factor has changed.
The following user actions can cause DPI changes:

* Changing the display’s resolution.
* Changing the display’s scale factor (e.g. in Control Panel on Windows).
* Moving the window to a display with a different scale factor.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<[`ScaleFactorChanged`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#scalefactorchanged)> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";const unlisten = await getCurrentWindow().onScaleChanged(({ payload }) => { console.log('Scale changed', payload.scaleFactor, payload.size);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`onScaleChanged`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#onscalechanged)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2041](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2041)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [onThemeChanged()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#onthemechanged)

```ts
onThemeChanged(handler): Promise<UnlistenFn>
```

Listen to the system theme change.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<[`Theme`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme-2)> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";const unlisten = await getCurrentWindow().onThemeChanged(({ payload: theme }) => { console.log('New theme: ' + theme);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`onThemeChanged`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#onthemechanged)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2067](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2067)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [once()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#once)

```ts
once<T>(event, handler): Promise<UnlistenFn>
```

Listen to an emitted event on this webview window only once.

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
import { WebviewWindow } from '@tauri-apps/api/webviewWindow';const unlisten = await WebviewWindow.getCurrent().once<null>('initialized', (event) => {  console.log(`Webview initialized!`);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`once`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#once)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L190](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L190)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [outerPosition()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#outerposition)

```ts
outerPosition(): Promise<PhysicalPosition>
```

The position of the top-left hand corner of the window relative to the top-left hand corner of the desktop.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)>

The window’s outer position.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const position = await getCurrentWindow().outerPosition();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`outerPosition`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#outerposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L553](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L553)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [outerSize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#outersize)

```ts
outerSize(): Promise<PhysicalSize>
```

The physical size of the entire window.
These dimensions include the title bar and borders. If you don’t want that (and you usually don’t), use inner_size instead.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)>

The window’s outer size.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const size = await getCurrentWindow().outerSize();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`outerSize`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#outersize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L590](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L590)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [position()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#position)

```ts
position(): Promise<PhysicalPosition>
```

The position of the top-left hand corner of the webview’s client area relative to the top-left hand corner of the desktop.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)>

The webview’s position.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';const position = await getCurrentWebview().position();
```

[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview).[`position`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#position)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L397](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L397)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [reparent()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#reparent)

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

[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview).[`reparent`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#reparent)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L571](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L571)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [requestUserAttention()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#requestuserattention)

```ts
requestUserAttention(requestType): Promise<void>
```

Requests user attention to the window, this has no effect if the application
is already focused. How requesting for user attention manifests is platform dependent,
see`UserAttentionType`for details.

Providing`null`will unset the request for user attention. Unsetting the request for
user attention might not be done automatically by the WM when the window receives input.

Platform-specific

* macOS:`null`has no effect.
* Linux:Urgency levels have the same effect.

| Parameter | Type |
| --- | --- |
| `requestType` | `null`|[`UserAttentionType`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#userattentiontype) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().requestUserAttention();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`requestUserAttention`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#requestuserattention)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L861](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L861)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [scaleFactor()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#scalefactor)

```ts
scaleFactor(): Promise<number>
```

The scale factor that can be used to map physical pixels to logical pixels.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`number`>

The window’s monitor scale factor.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const factor = await getCurrentWindow().scaleFactor();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`scaleFactor`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#scalefactor)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L521](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L521)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setAlwaysOnBottom()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setalwaysonbottom)

```ts
setAlwaysOnBottom(alwaysOnBottom): Promise<void>
```

Whether the window should always be below other windows.

| Parameter | Type | Description |
| --- | --- | --- |
| `alwaysOnBottom` | `boolean` | Whether the window should always be below other windows or not. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setAlwaysOnBottom(true);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setAlwaysOnBottom`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setalwaysonbottom)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1259](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1259)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setAlwaysOnTop()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setalwaysontop)

```ts
setAlwaysOnTop(alwaysOnTop): Promise<void>
```

Whether the window should always be on top of other windows.

| Parameter | Type | Description |
| --- | --- | --- |
| `alwaysOnTop` | `boolean` | Whether the window should always be on top of other windows or not. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setAlwaysOnTop(true);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setAlwaysOnTop`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setalwaysontop)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1241](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1241)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setAutoResize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setautoresize)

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

[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview).[`setAutoResize`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#setautoresize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L505](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L505)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setBackgroundColor()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setbackgroundcolor)

```ts
setBackgroundColor(color): Promise<void>
```

Set the window and webview background color.

Platform-specific:

* Android / iOS:Unsupported for the window layer.
* macOS / iOS: Not implemented for the webview layer.
* Windows:alpha channel is ignored for the window layer.On Windows 7, alpha channel is ignored for the webview layer.On Windows 8 and newer, if alpha channel is not`0`, it will be ignored.

| Parameter | Type |
| --- | --- |
| `color` | [`Color`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#color) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

2.1.0

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setBackgroundColor`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setbackgroundcolor)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L222](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L222)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setBadgeCount()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setbadgecount)

```ts
setBadgeCount(count?): Promise<void>
```

Sets the badge count. It is app wide and not specific to this window.

Platform-specific

* Windows: Unsupported. Use @{linkcode Window.setOverlayIcon} instead.

| Parameter | Type | Description |
| --- | --- | --- |
| `count`? | `number` | The badge count. Use`undefined`to remove the badge. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setBadgeCount(5);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setBadgeCount`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setbadgecount)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1685](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1685)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setBadgeLabel()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setbadgelabel)

```ts
setBadgeLabel(label?): Promise<void>
```

Sets the badge contmacOS only.

| Parameter | Type | Description |
| --- | --- | --- |
| `label`? | `string` | The badge label. Use`undefined`to remove the badge. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setBadgeLabel("Hello");
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setBadgeLabel`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setbadgelabel)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1704](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1704)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setClosable()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setclosable)

```ts
setClosable(closable): Promise<void>
```

Sets whether the window’s native close button is enabled or not.

Platform-specific

* Linux:GTK+ will do its best to convince the window manager not to show a close button. Depending on the system, this function may not have any effect when called on a window that is already visible
* iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `closable` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setClosable(false);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setClosable`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setclosable)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L995](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L995)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setContentProtected()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setcontentprotected)

```ts
setContentProtected(protected_): Promise<void>
```

Prevents the window contents from being captured by other apps.

| Parameter | Type |
| --- | --- |
| `protected_` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setContentProtected(true);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setContentProtected`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setcontentprotected)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1276](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1276)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setCursorGrab()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setcursorgrab)

```ts
setCursorGrab(grab): Promise<void>
```

Grabs the cursor, preventing it from leaving the window.

There’s no guarantee that the cursor will be hidden. You should
hide it by yourself if you want so.

Platform-specific

* Linux:Unsupported.
* macOS:This locks the cursor in a fixed location, which looks visually awkward.

| Parameter | Type | Description |
| --- | --- | --- |
| `grab` | `boolean` | `true`to grab the cursor icon,`false`to release it. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setCursorGrab(true);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setCursorGrab`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setcursorgrab)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1532](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1532)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setCursorIcon()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setcursoricon)

```ts
setCursorIcon(icon): Promise<void>
```

Modifies the cursor icon of the window.

| Parameter | Type | Description |
| --- | --- | --- |
| `icon` | [`CursorIcon`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#cursoricon) | The new cursor icon. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setCursorIcon('help');
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setCursorIcon`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setcursoricon)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1574](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1574)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setCursorPosition()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setcursorposition)

```ts
setCursorPosition(position): Promise<void>
```

Changes the position of the cursor in window coordinates.

| Parameter | Type | Description |
| --- | --- | --- |
| `position` | [`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)|[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)|[`Position`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#position) | The new cursor position. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow, LogicalPosition } from '@tauri-apps/api/window';await getCurrentWindow().setCursorPosition(new LogicalPosition(600, 300));
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setCursorPosition`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setcursorposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1608](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1608)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setCursorVisible()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setcursorvisible)

```ts
setCursorVisible(visible): Promise<void>
```

Modifies the cursor’s visibility.

Platform-specific

* Windows:The cursor is only hidden within the confines of the window.
* macOS:The cursor is hidden as long as the window has input focus, even if the cursor is
outside of the window.

| Parameter | Type | Description |
| --- | --- | --- |
| `visible` | `boolean` | If`false`, this will hide the cursor. If`true`, this will show the cursor. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setCursorVisible(false);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setCursorVisible`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setcursorvisible)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1556](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1556)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setDecorations()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setdecorations)

```ts
setDecorations(decorations): Promise<void>
```

Whether the window should have borders and bars.

| Parameter | Type | Description |
| --- | --- | --- |
| `decorations` | `boolean` | Whether the window should have borders and bars. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setDecorations(false);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setDecorations`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setdecorations)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1177](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1177)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setEffects()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#seteffects)

```ts
setEffects(effects): Promise<void>
```

Set window effects.

| Parameter | Type |
| --- | --- |
| `effects` | [`Effects`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#effects) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setEffects`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#seteffects)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1213](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1213)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setEnabled()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setenabled)

```ts
setEnabled(enabled): Promise<void>
```

Enable or disable the window.

| Parameter | Type |
| --- | --- |
| `enabled` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setEnabled(false);
```

2.0.0

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setEnabled`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setenabled)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L908](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L908)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setFocus()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setfocus)

```ts
setFocus(): Promise<void>
```

Bring the webview to front and focus.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().setFocus();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setFocus`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setfocus)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L489](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L489)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setFocusable()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setfocusable)

```ts
setFocusable(focusable): Promise<void>
```

Sets whether the window can be focused.

Platform-specific

* macOS: If the window is already focused, it is not possible to unfocus it after calling`set_focusable(false)`.
In this case, you might consider calling[Window.setFocus](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setfocus)but it will move the window to the back i.e. at the bottom in terms of z-order.

| Parameter | Type | Description |
| --- | --- | --- |
| `focusable` | `boolean` | Whether the window can be focused. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setFocusable(true);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setFocusable`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setfocusable)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1457](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1457)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setFullscreen()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setfullscreen)

```ts
setFullscreen(fullscreen): Promise<void>
```

Sets the window fullscreen state.

| Parameter | Type | Description |
| --- | --- | --- |
| `fullscreen` | `boolean` | Whether the window should go to fullscreen or not. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setFullscreen(true);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setFullscreen`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setfullscreen)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1401](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1401)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setIcon()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#seticon)

```ts
setIcon(icon): Promise<void>
```

Sets the window icon.

| Parameter | Type | Description |
| --- | --- | --- |
| `icon` | |`string`|[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|`number`[] |[`ArrayBuffer`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)|[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image) | Icon bytes or path to the icon file. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setIcon('/tauri/awesome.png');
```

Note that you may need the`image-ico`or`image-png`Cargo features to use this API.
To enable it, change your Cargo.toml file:

```toml
[dependencies]tauri = { version = "...", features = ["...", "image-png"] }
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setIcon`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#seticon)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1482](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1482)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setIgnoreCursorEvents()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setignorecursorevents)

```ts
setIgnoreCursorEvents(ignore): Promise<void>
```

Changes the cursor events behavior.

| Parameter | Type | Description |
| --- | --- | --- |
| `ignore` | `boolean` | `true`to ignore the cursor events;`false`to process them as usual. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setIgnoreCursorEvents(true);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setIgnoreCursorEvents`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setignorecursorevents)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1629](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1629)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setMaxSize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setmaxsize)

```ts
setMaxSize(size): Promise<void>
```

Sets the window maximum inner size. If the`size`argument is undefined, the constraint is unset.

| Parameter | Type | Description |
| --- | --- | --- |
| `size` | |`undefined`|`null`|[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)|[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)|[`Size`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#size) | The logical or physical inner size, or`null`to unset the constraint. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow, LogicalSize } from '@tauri-apps/api/window';await getCurrentWindow().setMaxSize(new LogicalSize(600, 500));
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setMaxSize`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setmaxsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1332](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1332)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setMaximizable()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setmaximizable)

```ts
setMaximizable(maximizable): Promise<void>
```

Sets whether the window’s native maximize button is enabled or not.
If resizable is set to false, this setting is ignored.

Platform-specific

* macOS:Disables the “zoom” button in the window titlebar, which is also used to enter fullscreen mode.
* Linux / iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `maximizable` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setMaximizable(false);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setMaximizable`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setmaximizable)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L950](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L950)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setMinSize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setminsize)

```ts
setMinSize(size): Promise<void>
```

Sets the window minimum inner size. If the`size`argument is not provided, the constraint is unset.

| Parameter | Type | Description |
| --- | --- | --- |
| `size` | |`undefined`|`null`|[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)|[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)|[`Size`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#size) | The logical or physical inner size, or`null`to unset the constraint. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow, PhysicalSize } from '@tauri-apps/api/window';await getCurrentWindow().setMinSize(new PhysicalSize(600, 500));
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setMinSize`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setminsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1312](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1312)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setMinimizable()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setminimizable)

```ts
setMinimizable(minimizable): Promise<void>
```

Sets whether the window’s native minimize button is enabled or not.

Platform-specific

* Linux / iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `minimizable` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setMinimizable(false);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setMinimizable`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setminimizable)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L972](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L972)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setOverlayIcon()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setoverlayicon)

```ts
setOverlayIcon(icon?): Promise<void>
```

Sets the overlay icon.Windows onlyThe overlay icon can be set for every window.

Note that you may need the`image-ico`or`image-png`Cargo features to use this API.
To enable it, change your Cargo.toml file:

```toml
[dependencies]tauri = { version = "...", features = ["...", "image-png"] }
```

| Parameter | Type | Description |
| --- | --- | --- |
| `icon`? | |`string`|[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|`number`[] |[`ArrayBuffer`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)|[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image) | Icon bytes or path to the icon file. Use`undefined`to remove the overlay icon. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setOverlayIcon("/tauri/awesome.png");
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setOverlayIcon`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setoverlayicon)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1733](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1733)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setPosition()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setposition)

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

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setPosition`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L470](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L470)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setProgressBar()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setprogressbar)

```ts
setProgressBar(state): Promise<void>
```

Sets the taskbar progress state.

Platform-specific

* Linux / macOS: Progress bar is app-wide and not specific to this window.
* Linux: Only supported desktop environments with`libunity`(e.g. GNOME).

| Parameter | Type |
| --- | --- |
| `state` | [`ProgressBarState`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#progressbarstate) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow, ProgressBarStatus } from '@tauri-apps/api/window';await getCurrentWindow().setProgressBar({  status: ProgressBarStatus.Normal,  progress: 50,});
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setProgressBar`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setprogressbar)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1761](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1761)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setResizable()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setresizable)

```ts
setResizable(resizable): Promise<void>
```

Updates the window resizable flag.

| Parameter | Type |
| --- | --- |
| `resizable` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setResizable(false);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setResizable`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setresizable)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L889](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L889)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setShadow()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setshadow)

```ts
setShadow(enable): Promise<void>
```

Whether or not the window should have shadow.

Platform-specific

* Windows:`false`has no effect on decorated window, shadows are always ON.`true`will make undecorated window have a 1px white border,
and on Windows 11, it will have a rounded corners.
* Linux:Unsupported.

| Parameter | Type |
| --- | --- |
| `enable` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setShadow(false);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setShadow`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setshadow)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1203](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1203)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setSimpleFullscreen()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setsimplefullscreen)

```ts
setSimpleFullscreen(fullscreen): Promise<void>
```

On macOS, Toggles a fullscreen mode that doesn’t require a new macOS space. Returns a boolean indicating whether the transition was successful (this won’t work if the window was already in the native fullscreen).
This is how fullscreen used to work on macOS in versions before Lion. And allows the user to have a fullscreen window without using another space or taking control over the entire monitor.

On other platforms, this is the same as[Window.setFullscreen](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setfullscreen).

| Parameter | Type | Description |
| --- | --- | --- |
| `fullscreen` | `boolean` | Whether the window should go to simple fullscreen or not. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setSimpleFullscreen`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setsimplefullscreen)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1417](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1417)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setSize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setsize)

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

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setSize`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L452](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L452)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setSizeConstraints()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setsizeconstraints)

```ts
setSizeConstraints(constraints): Promise<void>
```

Sets the window inner size constraints.

| Parameter | Type | Description |
| --- | --- | --- |
| `constraints` | `undefined`|`null`|[`WindowSizeConstraints`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#windowsizeconstraints) | The logical or physical inner size, or`null`to unset the constraint. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setSizeConstraints({ minWidth: 300 });
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setSizeConstraints`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setsizeconstraints)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1352](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1352)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setSkipTaskbar()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setskiptaskbar)

```ts
setSkipTaskbar(skip): Promise<void>
```

Whether the window icon should be hidden from the taskbar or not.

Platform-specific

* macOS:Unsupported.

| Parameter | Type | Description |
| --- | --- | --- |
| `skip` | `boolean` | true to hide window icon, false to show it. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setSkipTaskbar(true);
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setSkipTaskbar`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setskiptaskbar)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1506](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1506)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setTheme()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#settheme)

```ts
setTheme(theme?): Promise<void>
```

Set window theme, pass in`null`or`undefined`to follow system theme

Platform-specific

* Linux / macOS: Theme is app-wide and not specific to this window.
* iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `theme`? | `null`|[`Theme`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme-2) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

2.0.0

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setTheme`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#settheme)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1806](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1806)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setTitle()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#settitle)

```ts
setTitle(title): Promise<void>
```

Sets the window title.

| Parameter | Type | Description |
| --- | --- | --- |
| `title` | `string` | The new title |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setTitle('Tauri');
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setTitle`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#settitle)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1013](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1013)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setTitleBarStyle()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#settitlebarstyle)

```ts
setTitleBarStyle(style): Promise<void>
```

Sets the title bar style.macOS only.

| Parameter | Type |
| --- | --- |
| `style` | [`TitleBarStyle`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#titlebarstyle-1) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

2.0.0

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setTitleBarStyle`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#settitlebarstyle)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1789](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1789)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setVisibleOnAllWorkspaces()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setvisibleonallworkspaces)

```ts
setVisibleOnAllWorkspaces(visible): Promise<void>
```

Sets whether the window should be visible on all workspaces or virtual desktops.

Platform-specific

* Windows / iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `visible` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

2.0.0

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`setVisibleOnAllWorkspaces`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setvisibleonallworkspaces)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1777](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1777)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [setZoom()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#setzoom)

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

[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview).[`setZoom`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#setzoom)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L554](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L554)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [show()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#show)

```ts
show(): Promise<void>
```

Show the webview.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWebview } from '@tauri-apps/api/webview';await getCurrentWebview().show();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`show`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#show)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L538](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L538)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [size()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#size)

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

[`Webview`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#webview).[`size`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#size)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L414](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webview.ts#L414)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [startDragging()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#startdragging)

```ts
startDragging(): Promise<void>
```

Starts dragging the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().startDragging();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`startDragging`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#startdragging)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1646](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1646)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [startResizeDragging()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#startresizedragging)

```ts
startResizeDragging(direction): Promise<void>
```

Starts resize-dragging the window.

| Parameter | Type |
| --- | --- |
| `direction` | `ResizeDirection` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().startResizeDragging();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`startResizeDragging`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#startresizedragging)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1662](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1662)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [theme()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#theme)

```ts
theme(): Promise<null | Theme>
```

Gets the window’s current theme.

Platform-specific

* macOS:Theme was introduced on macOS 10.14. Returns`light`on macOS 10.13 and below.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|[`Theme`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme-2)>

The window theme.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const theme = await getCurrentWindow().theme();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`theme`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L801](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L801)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [title()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#title)

```ts
title(): Promise<string>
```

Gets the window’s current title.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const title = await getCurrentWindow().title();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`title`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#title)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L780](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L780)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [toggleMaximize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#togglemaximize)

```ts
toggleMaximize(): Promise<void>
```

Toggles the window maximized state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().toggleMaximize();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`toggleMaximize`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#togglemaximize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1062](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1062)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [unmaximize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#unmaximize)

```ts
unmaximize(): Promise<void>
```

Unmaximizes the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().unmaximize();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`unmaximize`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#unmaximize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1046](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1046)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [unminimize()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#unminimize)

```ts
unminimize(): Promise<void>
```

Unminimizes the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().unminimize();
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`unminimize`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#unminimize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1094](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1094)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [getAll()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#getall)

```ts
static getAll(): Promise<WebviewWindow[]>
```

Gets a list of instances of`Webview`for all available webviews.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`WebviewWindow`](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow)[]>

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`getAll`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#getall)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L132](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L132)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [getByLabel()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#getbylabel)

```ts
static getByLabel(label): Promise<null | WebviewWindow>
```

Gets the Webview for the webview associated with the given label.

| Parameter | Type | Description |
| --- | --- | --- |
| `label` | `string` | The webview label. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|[`WebviewWindow`](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow)>

The Webview instance to communicate with the webview or null if the webview doesn’t exist.

```typescript
import { Webview } from '@tauri-apps/api/webviewWindow';const mainWebview = Webview.getByLabel('main');
```

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`getByLabel`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#getbylabel)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L112](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L112)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

##### [getCurrent()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#getcurrent)

```ts
static getCurrent(): WebviewWindow
```

Get an instance of`Webview`for the current webview.

[`WebviewWindow`](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow)

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window).[`getCurrent`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#getcurrent)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L125](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L125)

## [Functions](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#functions)

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

### [getAllWebviewWindows()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#getallwebviewwindows)

```ts
function getAllWebviewWindows(): Promise<WebviewWindow[]>
```

Gets a list of instances of`Webview`for all available webview windows.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#returns-90)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`WebviewWindow`](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow)[]>

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#since-7)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L34](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L34)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/)

### [getCurrentWebviewWindow()](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#getcurrentwebviewwindow)

```ts
function getCurrentWebviewWindow(): WebviewWindow
```

Get an instance of`Webview`for the current webview window.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#returns-91)

[`WebviewWindow`](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow)

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#since-8)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L23](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/webviewWindow.ts#L23)