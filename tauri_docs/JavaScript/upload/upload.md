# https://v2.tauri.app/reference/javascript/upload/

# @tauri-apps/plugin-upload

## [Functions](https://v2.tauri.app/reference/javascript/upload/#functions)

[](https://v2.tauri.app/reference/javascript/upload/)

### [download()](https://v2.tauri.app/reference/javascript/upload/#download)

```ts
function download(   url,   filePath,   progressHandler?,   headers?,body?): Promise<void>
```

#### [Parameters](https://v2.tauri.app/reference/javascript/upload/#parameters)

| Parameter | Type |
| --- | --- |
| `url` | `string` |
| `filePath` | `string` |
| `progressHandler`? | `ProgressHandler` |
| `headers`? | [`Map`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Map)<`string`,`string`> |
| `body`? | `string` |

#### [Returns](https://v2.tauri.app/reference/javascript/upload/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/upload/guest-js/index.ts#L44](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/upload/guest-js/index.ts#L44)

---

[](https://v2.tauri.app/reference/javascript/upload/)

### [upload()](https://v2.tauri.app/reference/javascript/upload/#upload)

```ts
function upload(   url,   filePath,   progressHandler?,headers?): Promise<string>
```

#### [Parameters](https://v2.tauri.app/reference/javascript/upload/#parameters-1)

| Parameter | Type |
| --- | --- |
| `url` | `string` |
| `filePath` | `string` |
| `progressHandler`? | `ProgressHandler` |
| `headers`? | [`Map`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Map)<`string`,`string`> |

#### [Returns](https://v2.tauri.app/reference/javascript/upload/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/upload/guest-js/index.ts#L16](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/upload/guest-js/index.ts#L16)