# https://v2.tauri.app/reference/javascript/barcode-scanner/

# @tauri-apps/plugin-barcode-scanner

## [Enumerations](https://v2.tauri.app/reference/javascript/barcode-scanner/#enumerations)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

### [Format](https://v2.tauri.app/reference/javascript/barcode-scanner/#format)

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/barcode-scanner/#enumeration-members)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [Aztec](https://v2.tauri.app/reference/javascript/barcode-scanner/#aztec)

```ts
Aztec: "AZTEC";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L30](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L30)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [Codabar](https://v2.tauri.app/reference/javascript/barcode-scanner/#codabar)

```ts
Codabar: "CODABAR";
```

Not supported on iOS.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L28](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L28)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [Code128](https://v2.tauri.app/reference/javascript/barcode-scanner/#code128)

```ts
Code128: "CODE_128";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L24](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L24)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [Code39](https://v2.tauri.app/reference/javascript/barcode-scanner/#code39)

```ts
Code39: "CODE_39";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L22](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L22)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [Code93](https://v2.tauri.app/reference/javascript/barcode-scanner/#code93)

```ts
Code93: "CODE_93";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L23](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L23)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [DataMatrix](https://v2.tauri.app/reference/javascript/barcode-scanner/#datamatrix)

```ts
DataMatrix: "DATA_MATRIX";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L31](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L31)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [EAN13](https://v2.tauri.app/reference/javascript/barcode-scanner/#ean13)

```ts
EAN13: "EAN_13";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L21](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L21)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [EAN8](https://v2.tauri.app/reference/javascript/barcode-scanner/#ean8)

```ts
EAN8: "EAN_8";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L20](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L20)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [GS1DataBar](https://v2.tauri.app/reference/javascript/barcode-scanner/#gs1databar)

```ts
GS1DataBar: "GS1_DATA_BAR";
```

Not supported on Android. Requires iOS 15.4+

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L36](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L36)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [GS1DataBarExpanded](https://v2.tauri.app/reference/javascript/barcode-scanner/#gs1databarexpanded)

```ts
GS1DataBarExpanded: "GS1_DATA_BAR_EXPANDED";
```

Not supported on Android. Requires iOS 15.4+

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L44](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L44)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [GS1DataBarLimited](https://v2.tauri.app/reference/javascript/barcode-scanner/#gs1databarlimited)

```ts
GS1DataBarLimited: "GS1_DATA_BAR_LIMITED";
```

Not supported on Android. Requires iOS 15.4+

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L40](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L40)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [ITF](https://v2.tauri.app/reference/javascript/barcode-scanner/#itf)

```ts
ITF: "ITF";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L29](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L29)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [PDF417](https://v2.tauri.app/reference/javascript/barcode-scanner/#pdf417)

```ts
PDF417: "PDF_417";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L32](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L32)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [QRCode](https://v2.tauri.app/reference/javascript/barcode-scanner/#qrcode)

```ts
QRCode: "QR_CODE";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L14](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L14)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [UPC_A](https://v2.tauri.app/reference/javascript/barcode-scanner/#upc_a)

```ts
UPC_A: "UPC_A";
```

Not supported on iOS.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L18](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L18)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

##### [UPC_E](https://v2.tauri.app/reference/javascript/barcode-scanner/#upc_e)

```ts
UPC_E: "UPC_E";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L19](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L19)

## [Interfaces](https://v2.tauri.app/reference/javascript/barcode-scanner/#interfaces)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

### [ScanOptions](https://v2.tauri.app/reference/javascript/barcode-scanner/#scanoptions)

#### [Properties](https://v2.tauri.app/reference/javascript/barcode-scanner/#properties)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/barcode-scanner/)`cameraDirection?` | `"back"`|`"front"` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L48](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L48) |
| [](https://v2.tauri.app/reference/javascript/barcode-scanner/)`formats?` | [`Format`](https://v2.tauri.app/reference/javascript/barcode-scanner/#format)[] | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L49](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L49) |
| [](https://v2.tauri.app/reference/javascript/barcode-scanner/)`windowed?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L50](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L50) |

---

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

### [Scanned](https://v2.tauri.app/reference/javascript/barcode-scanner/#scanned)

#### [Properties](https://v2.tauri.app/reference/javascript/barcode-scanner/#properties-1)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/barcode-scanner/)`bounds` | `unknown` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L56](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L56) |
| [](https://v2.tauri.app/reference/javascript/barcode-scanner/)`content` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L54](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L54) |
| [](https://v2.tauri.app/reference/javascript/barcode-scanner/)`format` | [`Format`](https://v2.tauri.app/reference/javascript/barcode-scanner/#format) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L55](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L55) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/barcode-scanner/#type-aliases)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

### [PermissionState](https://v2.tauri.app/reference/javascript/barcode-scanner/#permissionstate)

```ts
type PermissionState: "granted" | "denied" | "prompt" | "prompt-with-rationale";
```

Source: undefined

## [Functions](https://v2.tauri.app/reference/javascript/barcode-scanner/#functions)

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

### [cancel()](https://v2.tauri.app/reference/javascript/barcode-scanner/#cancel)

```ts
function cancel(): Promise<void>
```

Cancel the current scan process.

#### [Returns](https://v2.tauri.app/reference/javascript/barcode-scanner/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L70](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L70)

---

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

### [checkPermissions()](https://v2.tauri.app/reference/javascript/barcode-scanner/#checkpermissions)

```ts
function checkPermissions(): Promise<PermissionState>
```

Get permission state.

#### [Returns](https://v2.tauri.app/reference/javascript/barcode-scanner/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`PermissionState`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L77](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L77)

---

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

### [openAppSettings()](https://v2.tauri.app/reference/javascript/barcode-scanner/#openappsettings)

```ts
function openAppSettings(): Promise<void>
```

Open application settings. Useful if permission was denied and the user must manually enable it.

#### [Returns](https://v2.tauri.app/reference/javascript/barcode-scanner/#returns-2)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L95](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L95)

---

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

### [requestPermissions()](https://v2.tauri.app/reference/javascript/barcode-scanner/#requestpermissions)

```ts
function requestPermissions(): Promise<PermissionState>
```

Request permissions to use the camera.

#### [Returns](https://v2.tauri.app/reference/javascript/barcode-scanner/#returns-3)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`PermissionState`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L86](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L86)

---

[](https://v2.tauri.app/reference/javascript/barcode-scanner/)

### [scan()](https://v2.tauri.app/reference/javascript/barcode-scanner/#scan)

```ts
function scan(options?): Promise<Scanned>
```

Start scanning.

#### [Parameters](https://v2.tauri.app/reference/javascript/barcode-scanner/#parameters)

| Parameter | Type | Description |
| --- | --- | --- |
| `options`? | [`ScanOptions`](https://v2.tauri.app/reference/javascript/barcode-scanner/#scanoptions) |  |

#### [Returns](https://v2.tauri.app/reference/javascript/barcode-scanner/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Scanned`](https://v2.tauri.app/reference/javascript/barcode-scanner/#scanned)>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L63](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/barcode-scanner/guest-js/index.ts#L63)