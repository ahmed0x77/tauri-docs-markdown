# https://v2.tauri.app/reference/javascript/api/namespaceapp/

# app

## [Enumerations](https://v2.tauri.app/reference/javascript/api/namespaceapp/#enumerations)

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [BundleType](https://v2.tauri.app/reference/javascript/api/namespaceapp/#bundletype)

Bundle type of the current application.

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/api/namespaceapp/#enumeration-members)

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

##### [App](https://v2.tauri.app/reference/javascript/api/namespaceapp/#app)

```ts
App: "app";
```

macOS app bundle

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L48](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L48)

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

##### [AppImage](https://v2.tauri.app/reference/javascript/api/namespaceapp/#appimage)

```ts
AppImage: "appimage";
```

Linux AppImage

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L46](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L46)

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

##### [Deb](https://v2.tauri.app/reference/javascript/api/namespaceapp/#deb)

```ts
Deb: "deb";
```

Linux Debian package

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L42](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L42)

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

##### [Msi](https://v2.tauri.app/reference/javascript/api/namespaceapp/#msi)

```ts
Msi: "msi";
```

Windows MSI

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L40](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L40)

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

##### [Nsis](https://v2.tauri.app/reference/javascript/api/namespaceapp/#nsis)

```ts
Nsis: "nsis";
```

Windows NSIS

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L38](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L38)

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

##### [Rpm](https://v2.tauri.app/reference/javascript/api/namespaceapp/#rpm)

```ts
Rpm: "rpm";
```

Linux RPM

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L44](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L44)

## [Type Aliases](https://v2.tauri.app/reference/javascript/api/namespaceapp/#type-aliases)

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [DataStoreIdentifier](https://v2.tauri.app/reference/javascript/api/namespaceapp/#datastoreidentifier)

```ts
type DataStoreIdentifier: [number, number, number, number, number, number, number, number, number, number, number, number, number, number, number, number];
```

Identifier type used for data stores on macOS and iOS.

Represents a 128-bit identifier, commonly expressed as a 16-byte UUID.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L14](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L14)

## [Functions](https://v2.tauri.app/reference/javascript/api/namespaceapp/#functions)

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [defaultWindowIcon()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#defaultwindowicon)

```ts
function defaultWindowIcon(): Promise<Image | null>
```

Gets the default window icon.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image)|`null`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example)

```typescript
import { defaultWindowIcon } from '@tauri-apps/api/app';const icon = await defaultWindowIcon();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L197](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L197)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [fetchDataStoreIdentifiers()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#fetchdatastoreidentifiers)

```ts
function fetchDataStoreIdentifiers(): Promise<DataStoreIdentifier[]>
```

Fetches the data store identifiers on macOS and iOS.

See[https://developer.apple.com/documentation/webkit/wkwebsitedatastore](https://developer.apple.com/documentation/webkit/wkwebsitedatastore)for more information.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`DataStoreIdentifier`](https://v2.tauri.app/reference/javascript/api/namespaceapp/#datastoreidentifier)[]>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-1)

```typescript
import { fetchDataStoreIdentifiers } from '@tauri-apps/api/app';const ids = await fetchDataStoreIdentifiers();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-1)

2.4.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L160](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L160)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [getBundleType()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#getbundletype)

```ts
function getBundleType(): Promise<BundleType>
```

Gets the application bundle type.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-2)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`BundleType`](https://v2.tauri.app/reference/javascript/api/namespaceapp/#bundletype)>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-2)

```typescript
import { getBundleType } from '@tauri-apps/api/app';const type = await getBundleType();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-2)

2.5.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L251](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L251)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [getIdentifier()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#getidentifier)

```ts
function getIdentifier(): Promise<string>
```

Gets the application identifier.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-3)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

The application identifier as configured in`tauri.conf.json`.

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-3)

```typescript
import { getIdentifier } from '@tauri-apps/api/app';const identifier = await getIdentifier();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-3)

2.4.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L112](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L112)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [getName()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#getname)

```ts
function getName(): Promise<string>
```

Gets the application name.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-4)

```typescript
import { getName } from '@tauri-apps/api/app';const appName = await getName();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-4)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L81](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L81)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [getTauriVersion()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#gettauriversion)

```ts
function getTauriVersion(): Promise<string>
```

Gets the Tauri framework version used by this application.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-5)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-5)

```typescript
import { getTauriVersion } from '@tauri-apps/api/app';const tauriVersion = await getTauriVersion();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-5)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L96](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L96)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [getVersion()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#getversion)

```ts
function getVersion(): Promise<string>
```

Gets the application version.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-6)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-6)

```typescript
import { getVersion } from '@tauri-apps/api/app';const appVersion = await getVersion();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-6)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L67](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L67)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [hide()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#hide)

```ts
function hide(): Promise<void>
```

Hides the application on macOS.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-7)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-7)

```typescript
import { hide } from '@tauri-apps/api/app';await hide();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-7)

1.2.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L143](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L143)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [removeDataStore()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#removedatastore)

```ts
function removeDataStore(uuid): Promise<void>
```

Removes the data store with the given identifier.

Note that any webview using this data store should be closed before running this API.

See[https://developer.apple.com/documentation/webkit/wkwebsitedatastore](https://developer.apple.com/documentation/webkit/wkwebsitedatastore)for more information.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespaceapp/#parameters)

| Parameter | Type |
| --- | --- |
| `uuid` | [`DataStoreIdentifier`](https://v2.tauri.app/reference/javascript/api/namespaceapp/#datastoreidentifier) |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-8)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-8)

```typescript
import { fetchDataStoreIdentifiers, removeDataStore } from '@tauri-apps/api/app';for (const id of (await fetchDataStoreIdentifiers())) {  await removeDataStore(id);}
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-8)

2.4.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L181](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L181)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [setDockVisibility()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#setdockvisibility)

```ts
function setDockVisibility(visible): Promise<void>
```

Sets the dock visibility for the application on macOS.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespaceapp/#parameters-1)

| Parameter | Type | Description |
| --- | --- | --- |
| `visible` | `boolean` | Whether the dock should be visible or not. |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-9)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-9)

```typescript
import { setDockVisibility } from '@tauri-apps/api/app';await setDockVisibility(false);
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-9)

2.5.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L236](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L236)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [setTheme()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#settheme)

```ts
function setTheme(theme?): Promise<void>
```

Sets the application’s theme. Pass in`null`or`undefined`to follow
the system theme.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespaceapp/#parameters-2)

| Parameter | Type |
| --- | --- |
| `theme`? | `null`|[`Theme`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme-2) |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-10)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-10)

```typescript
import { setTheme } from '@tauri-apps/api/app';await setTheme('dark');
```

Platform-specific

* iOS / Android:Unsupported.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-10)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L219](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L219)

---

[](https://v2.tauri.app/reference/javascript/api/namespaceapp/)

### [show()](https://v2.tauri.app/reference/javascript/api/namespaceapp/#show)

```ts
function show(): Promise<void>
```

Shows the application on macOS. This function does not automatically
focus any specific app window.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespaceapp/#returns-11)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespaceapp/#example-11)

```typescript
import { show } from '@tauri-apps/api/app';await show();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespaceapp/#since-11)

1.2.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L128](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/app.ts#L128)