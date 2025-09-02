# https://v2.tauri.app/reference/javascript/api/namespaceimage/

# image

## [Classes](https://v2.tauri.app/reference/javascript/api/namespaceimage/#classes)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

### [Image](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image)

An RGBA Image in row-major order from top to bottom.

#### [Extends](https://v2.tauri.app/reference/javascript/api/namespaceimage/#extends)

* [`Resource`](https://v2.tauri.app/reference/javascript/api/namespacecore/#resource)

#### [Accessors](https://v2.tauri.app/reference/javascript/api/namespaceimage/#accessors)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

##### [rid](https://v2.tauri.app/reference/javascript/api/namespaceimage/#rid)

```ts
get rid(): number
```

`number`

[`Resource`](https://v2.tauri.app/reference/javascript/api/namespacecore/#resource).[`rid`](https://v2.tauri.app/reference/javascript/api/namespacecore/#rid)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L309](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L309)

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespaceimage/#methods)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

##### [close()](https://v2.tauri.app/reference/javascript/api/namespaceimage/#close)

```ts
close(): Promise<void>
```

Destroys and cleans up this resource from memory.You should not call any method on this object anymore and should drop any reference to it.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

[`Resource`](https://v2.tauri.app/reference/javascript/api/namespacecore/#resource).[`close`](https://v2.tauri.app/reference/javascript/api/namespacecore/#close)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L321](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L321)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

##### [rgba()](https://v2.tauri.app/reference/javascript/api/namespaceimage/#rgba)

```ts
rgba(): Promise<Uint8Array>
```

Returns the RGBA data for this image, in row-major order from top to bottom.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L89](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L89)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

##### [size()](https://v2.tauri.app/reference/javascript/api/namespaceimage/#size)

```ts
size(): Promise<ImageSize>
```

Returns the size of this image.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`ImageSize`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#imagesize)>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L96](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L96)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

##### [fromBytes()](https://v2.tauri.app/reference/javascript/api/namespaceimage/#frombytes)

```ts
static fromBytes(bytes): Promise<Image>
```

Creates a new image using the provided bytes by inferring the file format.
If the format is known, prefer [@link Image.fromPngBytes] or [@link Image.fromIcoBytes].

Only`ico`and`png`are supported (based on activated feature flag).

Note that you need the`image-ico`or`image-png`Cargo features to use this API.
To enable it, change your Cargo.toml file:

```toml
[dependencies]tauri = { version = "...", features = ["...", "image-png"] }
```

| Parameter | Type |
| --- | --- |
| `bytes` | [`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|`number`[] |[`ArrayBuffer`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image)>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L62](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L62)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

##### [fromPath()](https://v2.tauri.app/reference/javascript/api/namespaceimage/#frompath)

```ts
static fromPath(path): Promise<Image>
```

Creates a new image using the provided path.

Only`ico`and`png`are supported (based on activated feature flag).

Note that you need the`image-ico`or`image-png`Cargo features to use this API.
To enable it, change your Cargo.toml file:

```toml
[dependencies]tauri = { version = "...", features = ["...", "image-png"] }
```

| Parameter | Type |
| --- | --- |
| `path` | `string` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image)>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L82](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L82)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

##### [new()](https://v2.tauri.app/reference/javascript/api/namespaceimage/#new)

```ts
static new(   rgba,   width,height): Promise<Image>
```

Creates a new Image using RGBA data, in row-major order from top to bottom, and with specified width and height.

| Parameter | Type |
| --- | --- |
| `rgba` | [`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|`number`[] |[`ArrayBuffer`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer) |
| `width` | `number` |
| `height` | `number` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image)>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L37](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L37)

## [Interfaces](https://v2.tauri.app/reference/javascript/api/namespaceimage/#interfaces)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

### [ImageSize](https://v2.tauri.app/reference/javascript/api/namespaceimage/#imagesize)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespaceimage/#properties)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespaceimage/)`height` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L13](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L13) |
| [](https://v2.tauri.app/reference/javascript/api/namespaceimage/)`width` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L11](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L11) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/api/namespaceimage/#type-aliases)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

### [MenuIcon](https://v2.tauri.app/reference/javascript/api/namespaceimage/#menuicon)

```ts
type MenuIcon:  | NativeIcon  | string  | Image  | Uint8Array  | ArrayBuffer  | number[];
```

A type that represents an icon that can be used in menu items.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L17](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L17)

## [Functions](https://v2.tauri.app/reference/javascript/api/namespaceimage/#functions)

[](https://v2.tauri.app/reference/javascript/api/namespaceimage/)

### [transformImage()](https://v2.tauri.app/reference/javascript/api/namespaceimage/#transformimage)

```ts
function transformImage<T>(image): T
```

Transforms image from various types into a type acceptable by Rust.

See[tauri::image::JsImage](https://docs.rs/tauri/2/tauri/image/enum.JsImage.html)for more information.
Note the API signature is not stable and might change.

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespaceimage/#type-parameters)

| Type Parameter |
| --- |
| `T` |

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespaceimage/#parameters-3)

| Parameter | Type |
| --- | --- |
| `image` | |`null`|`string`|[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|`number`[] |[`ArrayBuffer`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)|[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image) |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceimage/#returns-7)

`T`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L107](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/image.ts#L107)