# https://v2.tauri.app/reference/javascript/updater/

# @tauri-apps/plugin-updater

## [Classes](https://v2.tauri.app/reference/javascript/updater/#classes)

[](https://v2.tauri.app/reference/javascript/updater/)

### [Update](https://v2.tauri.app/reference/javascript/updater/#update)

#### [Extends](https://v2.tauri.app/reference/javascript/updater/#extends)

* `Resource`

#### [Constructors](https://v2.tauri.app/reference/javascript/updater/#constructors)

[](https://v2.tauri.app/reference/javascript/updater/)

##### [new Update()](https://v2.tauri.app/reference/javascript/updater/#new-update)

```ts
new Update(metadata): Update
```

| Parameter | Type |
| --- | --- |
| `metadata` | `UpdateMetadata` |

[`Update`](https://v2.tauri.app/reference/javascript/updater/#update)

`Resource.constructor`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L69](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L69)

#### [Properties](https://v2.tauri.app/reference/javascript/updater/#properties)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/updater/)`available` | `boolean` | DeprecatedThis is always true, check if the return value is`null`instead when using[`check`](https://v2.tauri.app/reference/javascript/updater/#check) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L61](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L61) |
| [](https://v2.tauri.app/reference/javascript/updater/)`body?` | `string` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L65](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L65) |
| [](https://v2.tauri.app/reference/javascript/updater/)`currentVersion` | `string` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L62](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L62) |
| [](https://v2.tauri.app/reference/javascript/updater/)`date?` | `string` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L64](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L64) |
| [](https://v2.tauri.app/reference/javascript/updater/)`rawJson` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,`unknown`> | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L66](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L66) |
| [](https://v2.tauri.app/reference/javascript/updater/)`version` | `string` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L63](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L63) |

#### [Accessors](https://v2.tauri.app/reference/javascript/updater/#accessors)

[](https://v2.tauri.app/reference/javascript/updater/)

##### [rid](https://v2.tauri.app/reference/javascript/updater/#rid)

```ts
get rid(): number
```

`number`

`Resource.rid`

Source: undefined

#### [Methods](https://v2.tauri.app/reference/javascript/updater/#methods)

[](https://v2.tauri.app/reference/javascript/updater/)

##### [close()](https://v2.tauri.app/reference/javascript/updater/#close)

```ts
close(): Promise<void>
```

Destroys and cleans up this resource from memory.You should not call any method on this object anymore and should drop any reference to it.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`Resource.close`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L129](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L129)

[](https://v2.tauri.app/reference/javascript/updater/)

##### [download()](https://v2.tauri.app/reference/javascript/updater/#download)

```ts
download(onEvent?, options?): Promise<void>
```

Download the updater package

| Parameter | Type |
| --- | --- |
| `onEvent`? | (`progress`) =>`void` |
| `options`? | [`DownloadOptions`](https://v2.tauri.app/reference/javascript/updater/#downloadoptions) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L80](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L80)

[](https://v2.tauri.app/reference/javascript/updater/)

##### [downloadAndInstall()](https://v2.tauri.app/reference/javascript/updater/#downloadandinstall)

```ts
downloadAndInstall(onEvent?, options?): Promise<void>
```

Downloads the updater package and installs it

| Parameter | Type |
| --- | --- |
| `onEvent`? | (`progress`) =>`void` |
| `options`? | [`DownloadOptions`](https://v2.tauri.app/reference/javascript/updater/#downloadoptions) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L113](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L113)

[](https://v2.tauri.app/reference/javascript/updater/)

##### [install()](https://v2.tauri.app/reference/javascript/updater/#install)

```ts
install(): Promise<void>
```

Install downloaded updater package

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L98](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L98)

## [Interfaces](https://v2.tauri.app/reference/javascript/updater/#interfaces)

[](https://v2.tauri.app/reference/javascript/updater/)

### [CheckOptions](https://v2.tauri.app/reference/javascript/updater/#checkoptions)

Options used when checking for updates

#### [Properties](https://v2.tauri.app/reference/javascript/updater/#properties-1)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/updater/)`allowDowngrades?` | `boolean` | Allow downgrades to previous versions by not checking if the current version is greater than the available version. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L28](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L28) |
| [](https://v2.tauri.app/reference/javascript/updater/)`headers?` | `HeadersInit` | Request headers | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L12](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L12) |
| [](https://v2.tauri.app/reference/javascript/updater/)`proxy?` | `string` | A proxy url to be used when checking and downloading updates. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L20](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L20) |
| [](https://v2.tauri.app/reference/javascript/updater/)`target?` | `string` | Target identifier for the running application. This is sent to the backend. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L24](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L24) |
| [](https://v2.tauri.app/reference/javascript/updater/)`timeout?` | `number` | Timeout in milliseconds | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L16](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L16) |

---

[](https://v2.tauri.app/reference/javascript/updater/)

### [DownloadOptions](https://v2.tauri.app/reference/javascript/updater/#downloadoptions)

Options used when downloading an update

#### [Properties](https://v2.tauri.app/reference/javascript/updater/#properties-2)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/updater/)`headers?` | `HeadersInit` | Request headers | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L36](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L36) |
| [](https://v2.tauri.app/reference/javascript/updater/)`timeout?` | `number` | Timeout in milliseconds | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L40](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L40) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/updater/#type-aliases)

[](https://v2.tauri.app/reference/javascript/updater/)

### [DownloadEvent](https://v2.tauri.app/reference/javascript/updater/#downloadevent)

```ts
type DownloadEvent: object | object | object;
```

Updater download event

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L53](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L53)

## [Functions](https://v2.tauri.app/reference/javascript/updater/#functions)

[](https://v2.tauri.app/reference/javascript/updater/)

### [check()](https://v2.tauri.app/reference/javascript/updater/#check)

```ts
function check(options?): Promise<Update | null>
```

Check for updates, resolves to`null`if no updates are available

#### [Parameters](https://v2.tauri.app/reference/javascript/updater/#parameters-3)

| Parameter | Type |
| --- | --- |
| `options`? | [`CheckOptions`](https://v2.tauri.app/reference/javascript/updater/#checkoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/updater/#returns-6)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Update`](https://v2.tauri.app/reference/javascript/updater/#update)|`null`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L136](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/updater/guest-js/index.ts#L136)