# https://v2.tauri.app/reference/javascript/clipboard-manager/

# @tauri-apps/plugin-clipboard-manager

Read and write to the system clipboard.

## [Functions](https://v2.tauri.app/reference/javascript/clipboard-manager/#functions)

[](https://v2.tauri.app/reference/javascript/clipboard-manager/)

### [clear()](https://v2.tauri.app/reference/javascript/clipboard-manager/#clear)

```ts
function clear(): Promise<void>
```

Clears the clipboard.

Platform-specific

* Android:Only supported on SDK 28+. For older releases we write an empty string to the clipboard instead.

#### [Returns](https://v2.tauri.app/reference/javascript/clipboard-manager/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/clipboard-manager/#example)

```typescript
import { clear } from '@tauri-apps/plugin-clipboard-manager';await clear();
```

#### [Since](https://v2.tauri.app/reference/javascript/clipboard-manager/#since)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L147](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L147)

---

[](https://v2.tauri.app/reference/javascript/clipboard-manager/)

### [readImage()](https://v2.tauri.app/reference/javascript/clipboard-manager/#readimage)

```ts
function readImage(): Promise<Image>
```

Gets the clipboard content as Uint8Array image.

Platform-specific

* Android / iOS:Not supported.

#### [Returns](https://v2.tauri.app/reference/javascript/clipboard-manager/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`Image`>

#### [Example](https://v2.tauri.app/reference/javascript/clipboard-manager/#example-1)

```typescript
import { readImage } from '@tauri-apps/plugin-clipboard-manager';
const clipboardImage = await readImage();const blob = new Blob([await clipboardImage.rgba()], { type: 'image' })const url = URL.createObjectURL(blob)
```

#### [Since](https://v2.tauri.app/reference/javascript/clipboard-manager/#since-1)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L99](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L99)

---

[](https://v2.tauri.app/reference/javascript/clipboard-manager/)

### [readText()](https://v2.tauri.app/reference/javascript/clipboard-manager/#readtext)

```ts
function readText(): Promise<string>
```

Gets the clipboard content as plain text.

#### [Returns](https://v2.tauri.app/reference/javascript/clipboard-manager/#returns-2)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/clipboard-manager/#example-2)

```typescript
import { readText } from '@tauri-apps/plugin-clipboard-manager';const clipboardText = await readText();
```

#### [Since](https://v2.tauri.app/reference/javascript/clipboard-manager/#since-2)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L46](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L46)

---

[](https://v2.tauri.app/reference/javascript/clipboard-manager/)

### [writeHtml()](https://v2.tauri.app/reference/javascript/clipboard-manager/#writehtml)

```ts
function writeHtml(html, altText?): Promise<void>
```

* Writes HTML or fallbacks to write provided plain text to the clipboard.

Platform-specific

* Android / iOS:Not supported.

#### [Parameters](https://v2.tauri.app/reference/javascript/clipboard-manager/#parameters)

| Parameter | Type |
| --- | --- |
| `html` | `string` |
| `altText`? | `string` |

#### [Returns](https://v2.tauri.app/reference/javascript/clipboard-manager/#returns-3)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/clipboard-manager/#example-3)

```typescript
import { writeHtml } from '@tauri-apps/plugin-clipboard-manager';await writeHtml('<h1>Tauri is awesome!</h1>', 'plaintext');// The following will write "<h1>Tauri is awesome</h1>" as plain textawait writeHtml('<h1>Tauri is awesome!</h1>', '<h1>Tauri is awesome</h1>');// we can read html data only as a string so there's just readText(), no readHtml()assert(await readText(), '<h1>Tauri is awesome!</h1>');
```

#### [Since](https://v2.tauri.app/reference/javascript/clipboard-manager/#since-3)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L126](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L126)

---

[](https://v2.tauri.app/reference/javascript/clipboard-manager/)

### [writeImage()](https://v2.tauri.app/reference/javascript/clipboard-manager/#writeimage)

```ts
function writeImage(image): Promise<void>
```

Writes image buffer to the clipboard.

Platform-specific

* Android / iOS:Not supported.

#### [Parameters](https://v2.tauri.app/reference/javascript/clipboard-manager/#parameters-1)

| Parameter | Type |
| --- | --- |
| `image` | |`string`|`number`[] |[`ArrayBuffer`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)|[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|`Image` |

#### [Returns](https://v2.tauri.app/reference/javascript/clipboard-manager/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/clipboard-manager/#example-4)

```typescript
import { writeImage } from '@tauri-apps/plugin-clipboard-manager';const buffer = [  // A red pixel  255, 0, 0, 255,
 // A green pixel  0, 255, 0, 255,];await writeImage(buffer);
```

#### [Since](https://v2.tauri.app/reference/javascript/clipboard-manager/#since-4)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L74](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L74)

---

[](https://v2.tauri.app/reference/javascript/clipboard-manager/)

### [writeText()](https://v2.tauri.app/reference/javascript/clipboard-manager/#writetext)

```ts
function writeText(text, opts?): Promise<void>
```

Writes plain text to the clipboard.

#### [Parameters](https://v2.tauri.app/reference/javascript/clipboard-manager/#parameters-2)

| Parameter | Type |
| --- | --- |
| `text` | `string` |
| `opts`? | `object` |
| `opts.label`? | `string` |

#### [Returns](https://v2.tauri.app/reference/javascript/clipboard-manager/#returns-5)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/clipboard-manager/#example-5)

```typescript
import { writeText, readText } from '@tauri-apps/plugin-clipboard-manager';await writeText('Tauri is awesome!');assert(await readText(), 'Tauri is awesome!');
```

#### [Since](https://v2.tauri.app/reference/javascript/clipboard-manager/#since-5)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L27](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/clipboard-manager/guest-js/index.ts#L27)