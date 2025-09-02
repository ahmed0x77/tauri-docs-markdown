# https://v2.tauri.app/reference/javascript/biometric/

# @tauri-apps/plugin-biometric

## [Enumerations](https://v2.tauri.app/reference/javascript/biometric/#enumerations)

[](https://v2.tauri.app/reference/javascript/biometric/)

### [BiometryType](https://v2.tauri.app/reference/javascript/biometric/#biometrytype)

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/biometric/#enumeration-members)

[](https://v2.tauri.app/reference/javascript/biometric/)

##### [FaceID](https://v2.tauri.app/reference/javascript/biometric/#faceid)

```ts
FaceID: 2;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L12](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L12)

[](https://v2.tauri.app/reference/javascript/biometric/)

##### [Iris](https://v2.tauri.app/reference/javascript/biometric/#iris)

```ts
Iris: 3;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L14](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L14)

[](https://v2.tauri.app/reference/javascript/biometric/)

##### [None](https://v2.tauri.app/reference/javascript/biometric/#none)

```ts
None: 0;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L8](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L8)

[](https://v2.tauri.app/reference/javascript/biometric/)

##### [TouchID](https://v2.tauri.app/reference/javascript/biometric/#touchid)

```ts
TouchID: 1;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L10](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L10)

## [Interfaces](https://v2.tauri.app/reference/javascript/biometric/#interfaces)

[](https://v2.tauri.app/reference/javascript/biometric/)

### [AuthOptions](https://v2.tauri.app/reference/javascript/biometric/#authoptions)

#### [Properties](https://v2.tauri.app/reference/javascript/biometric/#properties)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/biometric/)`allowDeviceCredential?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L36](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L36) |
| [](https://v2.tauri.app/reference/javascript/biometric/)`cancelTitle?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L37](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L37) |
| [](https://v2.tauri.app/reference/javascript/biometric/)`confirmationRequired?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L45](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L45) |
| [](https://v2.tauri.app/reference/javascript/biometric/)`fallbackTitle?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L40](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L40) |
| [](https://v2.tauri.app/reference/javascript/biometric/)`maxAttemps?` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L46](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L46) |
| [](https://v2.tauri.app/reference/javascript/biometric/)`subtitle?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L44](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L44) |
| [](https://v2.tauri.app/reference/javascript/biometric/)`title?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L43](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L43) |

---

[](https://v2.tauri.app/reference/javascript/biometric/)

### [Status](https://v2.tauri.app/reference/javascript/biometric/#status)

#### [Properties](https://v2.tauri.app/reference/javascript/biometric/#properties-1)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/biometric/)`biometryType` | [`BiometryType`](https://v2.tauri.app/reference/javascript/biometric/#biometrytype) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L19](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L19) |
| [](https://v2.tauri.app/reference/javascript/biometric/)`error?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L20](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L20) |
| [](https://v2.tauri.app/reference/javascript/biometric/)`errorCode?` | |`"appCancel"`|`"authenticationFailed"`|`"invalidContext"`|`"notInteractive"`|`"passcodeNotSet"`|`"systemCancel"`|`"userCancel"`|`"userFallback"`|`"biometryLockout"`|`"biometryNotAvailable"`|`"biometryNotEnrolled"` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L21](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L21) |
| [](https://v2.tauri.app/reference/javascript/biometric/)`isAvailable` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L18](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L18) |

## [Functions](https://v2.tauri.app/reference/javascript/biometric/#functions)

[](https://v2.tauri.app/reference/javascript/biometric/)

### [authenticate()](https://v2.tauri.app/reference/javascript/biometric/#authenticate)

```ts
function authenticate(reason, options?): Promise<void>
```

Prompts the user for authentication using the system interface (touchID, faceID or Android Iris).
Rejects if the authentication fails.

```javascript
import { authenticate } from "@tauri-apps/plugin-biometric";await authenticate('Open your wallet');
```

#### [Parameters](https://v2.tauri.app/reference/javascript/biometric/#parameters)

| Parameter | Type | Description |
| --- | --- | --- |
| `reason` | `string` |  |
| `options`? | [`AuthOptions`](https://v2.tauri.app/reference/javascript/biometric/#authoptions) |  |

#### [Returns](https://v2.tauri.app/reference/javascript/biometric/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L69](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L69)

---

[](https://v2.tauri.app/reference/javascript/biometric/)

### [checkStatus()](https://v2.tauri.app/reference/javascript/biometric/#checkstatus)

```ts
function checkStatus(): Promise<Status>
```

Checks if the biometric authentication is available.

#### [Returns](https://v2.tauri.app/reference/javascript/biometric/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Status`](https://v2.tauri.app/reference/javascript/biometric/#status)>

a promise resolving to an object containing all the information about the status of the biometry.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L53](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/biometric/guest-js/index.ts#L53)