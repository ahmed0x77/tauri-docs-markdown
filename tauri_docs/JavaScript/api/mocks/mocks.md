# https://v2.tauri.app/reference/javascript/api/namespacemocks/

# mocks

## [Interfaces](https://v2.tauri.app/reference/javascript/api/namespacemocks/#interfaces)

[](https://v2.tauri.app/reference/javascript/api/namespacemocks/)

### [MockIPCOptions](https://v2.tauri.app/reference/javascript/api/namespacemocks/#mockipcoptions)

Options for`mockIPC`.

`shouldMockEvents`: If true, the`listen`and`emit`functions will be mocked, allowing you to test event handling without a real backend.This will consume any events emitted with the`plugin:event`prefix.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacemocks/#since)

2.7.0

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacemocks/#properties)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacemocks/)`shouldMockEvents?` | `boolean` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/mocks.ts#L24](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/mocks.ts#L24) |

## [Functions](https://v2.tauri.app/reference/javascript/api/namespacemocks/#functions)

[](https://v2.tauri.app/reference/javascript/api/namespacemocks/)

### [clearMocks()](https://v2.tauri.app/reference/javascript/api/namespacemocks/#clearmocks)

```ts
function clearMocks(): void
```

Clears mocked functions/data injected by the other functions in this module.
When using a test runner that doesn’t provide a fresh window object for each test, calling this function will reset tauri specific properties.

```js
import { mockWindows, clearMocks } from "@tauri-apps/api/mocks"
afterEach(() => {   clearMocks()})
test("mocked windows", () => {   mockWindows("main", "second", "third");
   expect(window.__TAURI_INTERNALS__).toHaveProperty("metadata")})
test("no mocked windows", () => {   expect(window.__TAURI_INTERNALS__).not.toHaveProperty("metadata")})
```

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacemocks/#returns)

`void`

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacemocks/#since-1)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/mocks.ts#L316](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/mocks.ts#L316)

---

[](https://v2.tauri.app/reference/javascript/api/namespacemocks/)

### [mockConvertFileSrc()](https://v2.tauri.app/reference/javascript/api/namespacemocks/#mockconvertfilesrc)

```ts
function mockConvertFileSrc(osName): void
```

Mock`convertFileSrc`function

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacemocks/#parameters)

| Parameter | Type | Description |
| --- | --- | --- |
| `osName` | `string` | The operating system to mock, can be one of linux, macos, or windows |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacemocks/#returns-1)

`void`

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacemocks/#example-1)

```js
import { mockConvertFileSrc } from "@tauri-apps/api/mocks";import { convertFileSrc } from "@tauri-apps/api/core";
mockConvertFileSrc("windows")
const url = convertFileSrc("C:\\Users\\user\\file.txt")
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacemocks/#since-2)

1.6.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/mocks.ts#L277](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/mocks.ts#L277)

---

[](https://v2.tauri.app/reference/javascript/api/namespacemocks/)

### [mockIPC()](https://v2.tauri.app/reference/javascript/api/namespacemocks/#mockipc)

```ts
function mockIPC(cb, options?): void
```

Intercepts all IPC requests with the given mock handler.

This function can be used when testing tauri frontend applications or when running the frontend in a Node.js context during static site generation.

Testing setup using Vitest:

```ts
import { mockIPC, clearMocks } from "@tauri-apps/api/mocks"import { invoke } from "@tauri-apps/api/core"
afterEach(() => {   clearMocks()})
test("mocked command", () => { mockIPC((cmd, payload) => {  switch (cmd) {    case "add":      return (payload.a as number) + (payload.b as number);    default:      break;    } });
 expect(invoke('add', { a: 12, b: 15 })).resolves.toBe(27);})
```

The callback function can also return a Promise:

```js
import { mockIPC, clearMocks } from "@tauri-apps/api/mocks"import { invoke } from "@tauri-apps/api/core"
afterEach(() => {   clearMocks()})
test("mocked command", () => { mockIPC((cmd, payload) => {  if(cmd === "get_data") {   return fetch("https://example.com/data.json")     .then((response) => response.json())  } });
 expect(invoke('get_data')).resolves.toBe({ foo: 'bar' });})
```

`listen`can also be mocked with direct calls to the`emit`function. This functionality is opt-in via the`shouldMockEvents`option:

```js
import { mockIPC, clearMocks } from "@tauri-apps/api/mocks"import { emit, listen } from "@tauri-apps/api/event"
afterEach(() => {   clearMocks()})
test("mocked event", () => { mockIPC(() => {}, { shouldMockEvents: true }); // enable event mocking
 const eventHandler = vi.fn(); listen('test-event', eventHandler); // typically in component setup or similar
 emit('test-event', { foo: 'bar' }); expect(eventHandler).toHaveBeenCalledWith({   event: 'test-event',   payload: { foo: 'bar' } });})
```

`emitTo`is currentlynotsupported by this mock implementation.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacemocks/#parameters-1)

| Parameter | Type |
| --- | --- |
| `cb` | (`cmd`,`payload`?) =>`unknown` |
| `options`? | [`MockIPCOptions`](https://v2.tauri.app/reference/javascript/api/namespacemocks/#mockipcoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacemocks/#returns-2)

`void`

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacemocks/#since-3)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/mocks.ts#L104](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/mocks.ts#L104)

---

[](https://v2.tauri.app/reference/javascript/api/namespacemocks/)

### [mockWindows()](https://v2.tauri.app/reference/javascript/api/namespacemocks/#mockwindows)

```ts
function mockWindows(current, ..._additionalWindows): void
```

Mocks one or many window labels.
In non-tauri context it is required to call this functionbeforeusing the`@tauri-apps/api/window`module.

This function only mocks thepresenceof windows,
window properties (e.g. width and height) can be mocked like regular IPC calls using the`mockIPC`function.

```js
import { mockWindows } from "@tauri-apps/api/mocks";import { getCurrentWindow } from "@tauri-apps/api/window";
mockWindows("main", "second", "third");
const win = getCurrentWindow();
win.label // "main"
```

```js
import { mockWindows } from "@tauri-apps/api/mocks";
mockWindows("main", "second", "third");
mockIPC((cmd, args) => { if (cmd === "plugin:event|emit") {   console.log('emit event', args?.event, args?.payload); }});
const { emit } = await import("@tauri-apps/api/event");await emit('loaded'); // this will cause the mocked IPC handler to log to the console.
```

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacemocks/#parameters-2)

| Parameter | Type | Description |
| --- | --- | --- |
| `current` | `string` | Label of window this JavaScript context is running in. |
| …`_additionalWindows` | `string`[] | - |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacemocks/#returns-3)

`void`

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacemocks/#since-4)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/mocks.ts#L248](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/mocks.ts#L248)