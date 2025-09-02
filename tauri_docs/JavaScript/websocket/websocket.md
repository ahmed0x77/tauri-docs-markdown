# https://v2.tauri.app/reference/javascript/websocket/

# @tauri-apps/plugin-websocket

## [Classes](https://v2.tauri.app/reference/javascript/websocket/#classes)

[](https://v2.tauri.app/reference/javascript/websocket/)

### [default](https://v2.tauri.app/reference/javascript/websocket/#default)

#### [Constructors](https://v2.tauri.app/reference/javascript/websocket/#constructors)

[](https://v2.tauri.app/reference/javascript/websocket/)

##### [new default()](https://v2.tauri.app/reference/javascript/websocket/#new-default)

```ts
new default(id, listeners): default
```

| Parameter | Type |
| --- | --- |
| `id` | `number` |
| `listeners` | [`Set`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Set)<(`arg`) =>`void`> |

[`default`](https://v2.tauri.app/reference/javascript/websocket/#default)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L63](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L63)

#### [Properties](https://v2.tauri.app/reference/javascript/websocket/#properties)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/websocket/)`id` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L60](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L60) |

#### [Methods](https://v2.tauri.app/reference/javascript/websocket/#methods)

[](https://v2.tauri.app/reference/javascript/websocket/)

##### [addListener()](https://v2.tauri.app/reference/javascript/websocket/#addlistener)

```ts
addListener(cb): () => void
```

| Parameter | Type |
| --- | --- |
| `cb` | (`arg`) =>`void` |

`Function`

`void`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L92](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L92)

[](https://v2.tauri.app/reference/javascript/websocket/)

##### [disconnect()](https://v2.tauri.app/reference/javascript/websocket/#disconnect)

```ts
disconnect(): Promise<void>
```

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L119](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L119)

[](https://v2.tauri.app/reference/javascript/websocket/)

##### [send()](https://v2.tauri.app/reference/javascript/websocket/#send)

```ts
send(message): Promise<void>
```

| Parameter | Type |
| --- | --- |
| `message` | `string`|`number`[] |[`Message`](https://v2.tauri.app/reference/javascript/websocket/#message) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L100](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L100)

[](https://v2.tauri.app/reference/javascript/websocket/)

##### [connect()](https://v2.tauri.app/reference/javascript/websocket/#connect)

```ts
static connect(url, config?): Promise<default>
```

| Parameter | Type |
| --- | --- |
| `url` | `string` |
| `config`? | [`ConnectionConfig`](https://v2.tauri.app/reference/javascript/websocket/#connectionconfig) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`default`](https://v2.tauri.app/reference/javascript/websocket/#default)>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L68](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L68)

## [Interfaces](https://v2.tauri.app/reference/javascript/websocket/#interfaces)

[](https://v2.tauri.app/reference/javascript/websocket/)

### [CloseFrame](https://v2.tauri.app/reference/javascript/websocket/#closeframe)

#### [Properties](https://v2.tauri.app/reference/javascript/websocket/#properties-1)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/websocket/)`code` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L48](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L48) |
| [](https://v2.tauri.app/reference/javascript/websocket/)`reason` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L49](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L49) |

---

[](https://v2.tauri.app/reference/javascript/websocket/)

### [ConnectionConfig](https://v2.tauri.app/reference/javascript/websocket/#connectionconfig)

#### [Properties](https://v2.tauri.app/reference/javascript/websocket/#properties-2)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/websocket/)`acceptUnmaskedFrames?` | `boolean` | When set to true, the server will accept and handle unmasked frames from the client. According to the RFC 6455, the server must close the connection to the client in such cases, however it seems like there are some popular libraries that are sending unmasked frames, ignoring the RFC. By default this option is set to false, i.e. according to RFC 6455. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L35](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L35) |
| [](https://v2.tauri.app/reference/javascript/websocket/)`headers?` | `HeadersInit` | Additional connect request headers. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L39](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L39) |
| [](https://v2.tauri.app/reference/javascript/websocket/)`maxFrameSize?` | `number`|`"none"` | The maximum size of a single incoming message frame. The string “none” means no size limit. The limit is for frame payload NOT including the frame header. The default value is 16 MiB which should be reasonably big for all normal use-cases but small enough to prevent memory eating by a malicious user. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L31](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L31) |
| [](https://v2.tauri.app/reference/javascript/websocket/)`maxMessageSize?` | `number`|`"none"` | The maximum size of an incoming message. The string “none” means no size limit. The default value is 64 MiB which should be reasonably big for all normal use-cases but small enough to prevent memory eating by a malicious user. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L27](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L27) |
| [](https://v2.tauri.app/reference/javascript/websocket/)`maxWriteBufferSize?` | `number` | The max size of the write buffer in bytes. Setting this can provide backpressure in the case the write buffer is filling up due to write errors. The default value is unlimited. Note: The write buffer only builds up past write_buffer_size when writes to the underlying stream are failing. So the write buffer can not fill up if you are not observing write errors. Note: Should always be at least write_buffer_size + 1 message and probably a little more depending on error handling strategy. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L23](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L23) |
| [](https://v2.tauri.app/reference/javascript/websocket/)`readBufferSize?` | `number` | Read buffer capacity. The default value is 128 KiB. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L11](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L11) |
| [](https://v2.tauri.app/reference/javascript/websocket/)`writeBufferSize?` | `number` | The target minimum size of the write buffer to reach before writing the data to the underlying stream. The default value is 128 KiB. If set to 0 each message will be eagerly written to the underlying stream. It is often more optimal to allow them to buffer a little, hence the default value. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L16](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L16) |

---

[](https://v2.tauri.app/reference/javascript/websocket/)

### [MessageKind<T, D>](https://v2.tauri.app/reference/javascript/websocket/#messagekindt-d)

#### [Type Parameters](https://v2.tauri.app/reference/javascript/websocket/#type-parameters)

| Type Parameter |
| --- |
| `T` |
| `D` |

#### [Properties](https://v2.tauri.app/reference/javascript/websocket/#properties-3)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/websocket/)`data` | `D` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L44](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L44) |
| [](https://v2.tauri.app/reference/javascript/websocket/)`type` | `T` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L43](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L43) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/websocket/#type-aliases)

[](https://v2.tauri.app/reference/javascript/websocket/)

### [Message](https://v2.tauri.app/reference/javascript/websocket/#message)

```ts
type Message:  | MessageKind<"Text", string>  | MessageKind<"Binary", number[]>  | MessageKind<"Ping", number[]>  | MessageKind<"Pong", number[]>| MessageKind<"Close", CloseFrame | null>;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L52](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/websocket/guest-js/index.ts#L52)