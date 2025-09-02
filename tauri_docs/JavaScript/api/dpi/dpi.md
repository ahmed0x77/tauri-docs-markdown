# https://v2.tauri.app/reference/javascript/api/namespacedpi/

# dpi

## [Classes](https://v2.tauri.app/reference/javascript/api/namespacedpi/#classes)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

### [LogicalPosition](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)

A position represented in logical pixels.
For an explanation of what logical pixels are, see description of[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize).

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacedpi/#since)

2.0.0

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacedpi/#constructors)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [new LogicalPosition()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-logicalposition)

```ts
new LogicalPosition(x, y): LogicalPosition
```

| Parameter | Type |
| --- | --- |
| `x` | `number` |
| `y` | `number` |

[`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L219](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L219)

##### [new LogicalPosition()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-logicalposition-1)

```ts
new LogicalPosition(object): LogicalPosition
```

| Parameter | Type |
| --- | --- |
| `object` | `object` |
| `object.Logical` | `object` |
| `object.Logical.x` | `number` |
| `object.Logical.y` | `number` |

[`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L220](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L220)

##### [new LogicalPosition()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-logicalposition-2)

```ts
new LogicalPosition(object): LogicalPosition
```

| Parameter | Type |
| --- | --- |
| `object` | `object` |
| `object.x` | `number` |
| `object.y` | `number` |

[`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L221](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L221)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacedpi/#properties)

| Property | Modifier | Type | Default value | Defined in |
| --- | --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`type` | `readonly` | `"Logical"` | `'Logical'` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L215](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L215) |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`x` | `public` | `number` | `undefined` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L216](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L216) |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`y` | `public` | `number` | `undefined` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L217](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L217) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacedpi/#methods)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [__TAURI_TO_IPC_KEY__()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#__tauri_to_ipc_key__)

```ts
__TAURI_TO_IPC_KEY__(): object
```

`object`

| Name | Type | Defined in |
| --- | --- | --- |
| `x` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L263](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L263) |
| `y` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L264](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L264) |

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L261](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L261)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toJSON()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tojson)

```ts
toJSON(): object
```

`object`

| Name | Type | Defined in |
| --- | --- | --- |
| `x` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L263](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L263) |
| `y` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L264](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L264) |

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L268](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L268)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toPhysical()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tophysical)

```ts
toPhysical(scaleFactor): PhysicalPosition
```

Converts the logical position to a physical one.

| Parameter | Type |
| --- | --- |
| `scaleFactor` | `number` |

[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)

```typescript
import { LogicalPosition } from '@tauri-apps/api/dpi';import { getCurrentWindow } from '@tauri-apps/api/window';
const appWindow = getCurrentWindow();const factor = await appWindow.scaleFactor();const position = new LogicalPosition(400, 500);const physical = position.toPhysical(factor);
```

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L257](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L257)

---

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

### [LogicalSize](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)

A size represented in logical pixels.
Logical pixels are scaled according to the window’s DPI scale.
Most browser APIs (i.e.`MouseEvent`’s`clientX`) will return logical pixels.

For logical-pixel-based position, see[`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition).

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacedpi/#since-2)

2.0.0

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacedpi/#constructors-1)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [new LogicalSize()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-logicalsize)

```ts
new LogicalSize(width, height): LogicalSize
```

| Parameter | Type |
| --- | --- |
| `width` | `number` |
| `height` | `number` |

[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L21](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L21)

##### [new LogicalSize()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-logicalsize-1)

```ts
new LogicalSize(object): LogicalSize
```

| Parameter | Type |
| --- | --- |
| `object` | `object` |
| `object.Logical` | `object` |
| `object.Logical.height` | `number` |
| `object.Logical.width` | `number` |

[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L22](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L22)

##### [new LogicalSize()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-logicalsize-2)

```ts
new LogicalSize(object): LogicalSize
```

| Parameter | Type |
| --- | --- |
| `object` | `object` |
| `object.height` | `number` |
| `object.width` | `number` |

[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L23](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L23)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacedpi/#properties-1)

| Property | Modifier | Type | Default value | Defined in |
| --- | --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`height` | `public` | `number` | `undefined` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L19](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L19) |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`type` | `readonly` | `"Logical"` | `'Logical'` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L17](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L17) |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`width` | `public` | `number` | `undefined` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L18](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L18) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacedpi/#methods-1)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [__TAURI_TO_IPC_KEY__()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#__tauri_to_ipc_key__-1)

```ts
__TAURI_TO_IPC_KEY__(): object
```

`object`

| Name | Type | Defined in |
| --- | --- | --- |
| `height` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L66](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L66) |
| `width` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L65](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L65) |

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L63](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L63)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toJSON()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tojson-1)

```ts
toJSON(): object
```

`object`

| Name | Type | Defined in |
| --- | --- | --- |
| `height` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L66](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L66) |
| `width` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L65](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L65) |

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L70](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L70)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toPhysical()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tophysical-1)

```ts
toPhysical(scaleFactor): PhysicalSize
```

Converts the logical size to a physical one.

| Parameter | Type |
| --- | --- |
| `scaleFactor` | `number` |

[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)

```typescript
import { LogicalSize } from '@tauri-apps/api/dpi';import { getCurrentWindow } from '@tauri-apps/api/window';
const appWindow = getCurrentWindow();const factor = await appWindow.scaleFactor();const size = new LogicalSize(400, 500);const physical = size.toPhysical(factor);
```

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L59](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L59)

---

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

### [PhysicalPosition](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)

A position represented in physical pixels.

For an explanation of what physical pixels are, see description of[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize).

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacedpi/#since-4)

2.0.0

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacedpi/#constructors-2)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [new PhysicalPosition()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-physicalposition)

```ts
new PhysicalPosition(x, y): PhysicalPosition
```

| Parameter | Type |
| --- | --- |
| `x` | `number` |
| `y` | `number` |

[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L286](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L286)

##### [new PhysicalPosition()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-physicalposition-1)

```ts
new PhysicalPosition(object): PhysicalPosition
```

| Parameter | Type |
| --- | --- |
| `object` | `object` |
| `object.Physical` | `object` |
| `object.Physical.x` | `number` |
| `object.Physical.y` | `number` |

[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L287](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L287)

##### [new PhysicalPosition()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-physicalposition-2)

```ts
new PhysicalPosition(object): PhysicalPosition
```

| Parameter | Type |
| --- | --- |
| `object` | `object` |
| `object.x` | `number` |
| `object.y` | `number` |

[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L288](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L288)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacedpi/#properties-2)

| Property | Modifier | Type | Default value | Defined in |
| --- | --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`type` | `readonly` | `"Physical"` | `'Physical'` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L282](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L282) |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`x` | `public` | `number` | `undefined` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L283](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L283) |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`y` | `public` | `number` | `undefined` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L284](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L284) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacedpi/#methods-2)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [__TAURI_TO_IPC_KEY__()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#__tauri_to_ipc_key__-2)

```ts
__TAURI_TO_IPC_KEY__(): object
```

`object`

| Name | Type | Defined in |
| --- | --- | --- |
| `x` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L330](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L330) |
| `y` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L331](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L331) |

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L328](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L328)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toJSON()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tojson-2)

```ts
toJSON(): object
```

`object`

| Name | Type | Defined in |
| --- | --- | --- |
| `x` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L330](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L330) |
| `y` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L331](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L331) |

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L335](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L335)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toLogical()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tological)

```ts
toLogical(scaleFactor): LogicalPosition
```

Converts the physical position to a logical one.

| Parameter | Type |
| --- | --- |
| `scaleFactor` | `number` |

[`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)

```typescript
import { PhysicalPosition } from '@tauri-apps/api/dpi';import { getCurrentWindow } from '@tauri-apps/api/window';
const appWindow = getCurrentWindow();const factor = await appWindow.scaleFactor();const position = new PhysicalPosition(400, 500);const physical = position.toLogical(factor);
```

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L324](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L324)

---

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

### [PhysicalSize](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)

A size represented in physical pixels.

Physical pixels represent actual screen pixels, and are DPI-independent.
For high-DPI windows, this means that any point in the window on the screen
will have a different position in logical pixels (@linkcode LogicalSize).

For physical-pixel-based position, see[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition).

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacedpi/#since-6)

2.0.0

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacedpi/#constructors-3)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [new PhysicalSize()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-physicalsize)

```ts
new PhysicalSize(width, height): PhysicalSize
```

| Parameter | Type |
| --- | --- |
| `width` | `number` |
| `height` | `number` |

[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L92](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L92)

##### [new PhysicalSize()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-physicalsize-1)

```ts
new PhysicalSize(object): PhysicalSize
```

| Parameter | Type |
| --- | --- |
| `object` | `object` |
| `object.Physical` | `object` |
| `object.Physical.height` | `number` |
| `object.Physical.width` | `number` |

[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L93](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L93)

##### [new PhysicalSize()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-physicalsize-2)

```ts
new PhysicalSize(object): PhysicalSize
```

| Parameter | Type |
| --- | --- |
| `object` | `object` |
| `object.height` | `number` |
| `object.width` | `number` |

[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L94](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L94)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacedpi/#properties-3)

| Property | Modifier | Type | Default value | Defined in |
| --- | --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`height` | `public` | `number` | `undefined` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L90](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L90) |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`type` | `readonly` | `"Physical"` | `'Physical'` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L88](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L88) |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`width` | `public` | `number` | `undefined` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L89](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L89) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacedpi/#methods-3)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [__TAURI_TO_IPC_KEY__()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#__tauri_to_ipc_key__-3)

```ts
__TAURI_TO_IPC_KEY__(): object
```

`object`

| Name | Type | Defined in |
| --- | --- | --- |
| `height` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L133](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L133) |
| `width` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L132](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L132) |

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L130](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L130)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toJSON()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tojson-3)

```ts
toJSON(): object
```

`object`

| Name | Type | Defined in |
| --- | --- | --- |
| `height` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L133](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L133) |
| `width` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L132](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L132) |

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L137](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L137)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toLogical()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tological-1)

```ts
toLogical(scaleFactor): LogicalSize
```

Converts the physical size to a logical one.

| Parameter | Type |
| --- | --- |
| `scaleFactor` | `number` |

[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const appWindow = getCurrentWindow();const factor = await appWindow.scaleFactor();const size = await appWindow.innerSize(); // PhysicalSizeconst logical = size.toLogical(factor);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L126](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L126)

---

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

### [Position](https://v2.tauri.app/reference/javascript/api/namespacedpi/#position)

A position represented either in physical or in logical pixels.

This type is basically a union type of[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)and[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)but comes in handy when using`tauri::Position`in Rust as an argument to a command, as this class
automatically serializes into a valid format so it can be deserialized correctly into`tauri::Position`

So instead of

```typescript
import { invoke } from '@tauri-apps/api/core';import { LogicalPosition, PhysicalPosition } from '@tauri-apps/api/dpi';
const position: LogicalPosition | PhysicalPosition = someFunction(); // where someFunction returns either LogicalPosition or PhysicalPositionconst validPosition = position instanceof LogicalPosition  ? { Logical: { x: position.x, y: position.y } }  : { Physical: { x: position.x, y: position.y } }await invoke("do_something_with_position", { position: validPosition });
```

You can just use[`Position`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#position)

```typescript
import { invoke } from '@tauri-apps/api/core';import { LogicalPosition, PhysicalPosition, Position } from '@tauri-apps/api/dpi';
const position: LogicalPosition | PhysicalPosition = someFunction(); // where someFunction returns either LogicalPosition or PhysicalPositionconst validPosition = new Position(position);await invoke("do_something_with_position", { position: validPosition });
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacedpi/#since-7)

2.1.0

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacedpi/#constructors-4)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [new Position()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-position)

```ts
new Position(position): Position
```

| Parameter | Type |
| --- | --- |
| `position` | [`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)|[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition) |

[`Position`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#position)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L375](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L375)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacedpi/#properties-4)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`position` | [`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)|[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition) | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L373](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L373) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacedpi/#methods-4)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [__TAURI_TO_IPC_KEY__()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#__tauri_to_ipc_key__-4)

```ts
__TAURI_TO_IPC_KEY__(): object
```

`object`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L391](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L391)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toJSON()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tojson-4)

```ts
toJSON(): object
```

`object`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L400](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L400)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toLogical()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tological-2)

```ts
toLogical(scaleFactor): LogicalPosition
```

| Parameter | Type |
| --- | --- |
| `scaleFactor` | `number` |

[`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L379](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L379)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toPhysical()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tophysical-2)

```ts
toPhysical(scaleFactor): PhysicalPosition
```

| Parameter | Type |
| --- | --- |
| `scaleFactor` | `number` |

[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L385](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L385)

---

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

### [Size](https://v2.tauri.app/reference/javascript/api/namespacedpi/#size)

A size represented either in physical or in logical pixels.

This type is basically a union type of[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)and[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)but comes in handy when using`tauri::Size`in Rust as an argument to a command, as this class
automatically serializes into a valid format so it can be deserialized correctly into`tauri::Size`

So instead of

```typescript
import { invoke } from '@tauri-apps/api/core';import { LogicalSize, PhysicalSize } from '@tauri-apps/api/dpi';
const size: LogicalSize | PhysicalSize = someFunction(); // where someFunction returns either LogicalSize or PhysicalSizeconst validSize = size instanceof LogicalSize  ? { Logical: { width: size.width, height: size.height } }  : { Physical: { width: size.width, height: size.height } }await invoke("do_something_with_size", { size: validSize });
```

You can just use[`Size`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#size)

```typescript
import { invoke } from '@tauri-apps/api/core';import { LogicalSize, PhysicalSize, Size } from '@tauri-apps/api/dpi';
const size: LogicalSize | PhysicalSize = someFunction(); // where someFunction returns either LogicalSize or PhysicalSizeconst validSize = new Size(size);await invoke("do_something_with_size", { size: validSize });
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacedpi/#since-8)

2.1.0

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacedpi/#constructors-5)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [new Size()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#new-size)

```ts
new Size(size): Size
```

| Parameter | Type |
| --- | --- |
| `size` | [`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)|[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize) |

[`Size`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#size)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L177](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L177)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacedpi/#properties-5)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacedpi/)`size` | [`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)|[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize) | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L175](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L175) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacedpi/#methods-5)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [__TAURI_TO_IPC_KEY__()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#__tauri_to_ipc_key__-5)

```ts
__TAURI_TO_IPC_KEY__(): object
```

`object`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L193](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L193)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toJSON()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tojson-5)

```ts
toJSON(): object
```

`object`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L202](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L202)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toLogical()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tological-3)

```ts
toLogical(scaleFactor): LogicalSize
```

| Parameter | Type |
| --- | --- |
| `scaleFactor` | `number` |

[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L181](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L181)

[](https://v2.tauri.app/reference/javascript/api/namespacedpi/)

##### [toPhysical()](https://v2.tauri.app/reference/javascript/api/namespacedpi/#tophysical-3)

```ts
toPhysical(scaleFactor): PhysicalSize
```

| Parameter | Type |
| --- | --- |
| `scaleFactor` | `number` |

[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L187](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/dpi.ts#L187)