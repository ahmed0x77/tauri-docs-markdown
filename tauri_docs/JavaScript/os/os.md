# https://v2.tauri.app/reference/javascript/os/

# @tauri-apps/plugin-os

Provides operating system-related utility methods and properties.

## [Type Aliases](https://v2.tauri.app/reference/javascript/os/#type-aliases)

[](https://v2.tauri.app/reference/javascript/os/)

### [Arch](https://v2.tauri.app/reference/javascript/os/#arch)

```ts
type Arch:  | "x86"  | "x86_64"  | "arm"  | "aarch64"  | "mips"  | "mips64"  | "powerpc"  | "powerpc64"  | "riscv64"  | "s390x"  | "sparc64";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L42](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L42)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [Family](https://v2.tauri.app/reference/javascript/os/#family)

```ts
type Family: "unix" | "windows";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L97](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L97)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [OsType](https://v2.tauri.app/reference/javascript/os/#ostype)

```ts
type OsType:  | "linux"  | "windows"  | "macos"  | "ios"  | "android";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L40](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L40)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [Platform](https://v2.tauri.app/reference/javascript/os/#platform)

```ts
type Platform:  | "linux"  | "macos"  | "ios"  | "freebsd"  | "dragonfly"  | "netbsd"  | "openbsd"  | "solaris"  | "android"  | "windows";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L28](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L28)

## [Functions](https://v2.tauri.app/reference/javascript/os/#functions)

[](https://v2.tauri.app/reference/javascript/os/)

### [arch()](https://v2.tauri.app/reference/javascript/os/#arch-1)

```ts
function arch(): Arch
```

Returns the current operating system architecture.
Possible values are`'x86'`,`'x86_64'`,`'arm'`,`'aarch64'`,`'mips'`,`'mips64'`,`'powerpc'`,`'powerpc64'`,`'riscv64'`,`'s390x'`,`'sparc64'`.

#### [Returns](https://v2.tauri.app/reference/javascript/os/#returns)

[`Arch`](https://v2.tauri.app/reference/javascript/os/#arch)

#### [Example](https://v2.tauri.app/reference/javascript/os/#example)

```typescript
import { arch } from '@tauri-apps/plugin-os';const archName = arch();
```

#### [Since](https://v2.tauri.app/reference/javascript/os/#since)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L138](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L138)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [eol()](https://v2.tauri.app/reference/javascript/os/#eol)

```ts
function eol(): string
```

Returns the operating system-specific end-of-line marker.

* `\n`on POSIX
* `\r\n`on Windows

#### [Returns](https://v2.tauri.app/reference/javascript/os/#returns-1)

`string`

#### [Since](https://v2.tauri.app/reference/javascript/os/#since-1)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L62](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L62)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [exeExtension()](https://v2.tauri.app/reference/javascript/os/#exeextension)

```ts
function exeExtension(): string
```

Returns the file extension, if any, used for executable binaries on this platform. Possible values are`'exe'`and`''`(empty string).

#### [Returns](https://v2.tauri.app/reference/javascript/os/#returns-2)

`string`

#### [Example](https://v2.tauri.app/reference/javascript/os/#example-1)

```typescript
import { exeExtension } from '@tauri-apps/plugin-os';const exeExt = exeExtension();
```

#### [Since](https://v2.tauri.app/reference/javascript/os/#since-2)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L152](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L152)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [family()](https://v2.tauri.app/reference/javascript/os/#family-1)

```ts
function family(): Family
```

Returns the current operating system family. Possible values are`'unix'`,`'windows'`.

#### [Returns](https://v2.tauri.app/reference/javascript/os/#returns-3)

[`Family`](https://v2.tauri.app/reference/javascript/os/#family)

#### [Example](https://v2.tauri.app/reference/javascript/os/#example-2)

```typescript
import { family } from '@tauri-apps/plugin-os';const family = family();
```

#### [Since](https://v2.tauri.app/reference/javascript/os/#since-3)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L109](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L109)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [hostname()](https://v2.tauri.app/reference/javascript/os/#hostname)

```ts
function hostname(): Promise<string | null>
```

Returns the host name of the operating system.

#### [Returns](https://v2.tauri.app/reference/javascript/os/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`|`null`>

#### [Example](https://v2.tauri.app/reference/javascript/os/#example-3)

```typescript
import { hostname } from '@tauri-apps/plugin-os';const hostname = await hostname();
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L181](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L181)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [locale()](https://v2.tauri.app/reference/javascript/os/#locale)

```ts
function locale(): Promise<string | null>
```

Returns a String with a`BCP-47`language tag inside. If the locale couldn’t be obtained,`null`is returned instead.

#### [Returns](https://v2.tauri.app/reference/javascript/os/#returns-5)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`|`null`>

#### [Example](https://v2.tauri.app/reference/javascript/os/#example-4)

```typescript
import { locale } from '@tauri-apps/plugin-os';const locale = await locale();if (locale) {   // use the locale string here}
```

#### [Since](https://v2.tauri.app/reference/javascript/os/#since-4)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L169](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L169)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [platform()](https://v2.tauri.app/reference/javascript/os/#platform-1)

```ts
function platform(): Platform
```

Returns a string describing the specific operating system in use.
The value is set at compile time. Possible values are`'linux'`,`'macos'`,`'ios'`,`'freebsd'`,`'dragonfly'`,`'netbsd'`,`'openbsd'`,`'solaris'`,`'android'`,`'windows'`

#### [Returns](https://v2.tauri.app/reference/javascript/os/#returns-6)

[`Platform`](https://v2.tauri.app/reference/javascript/os/#platform)

#### [Example](https://v2.tauri.app/reference/javascript/os/#example-5)

```typescript
import { platform } from '@tauri-apps/plugin-os';const platformName = platform();
```

#### [Since](https://v2.tauri.app/reference/javascript/os/#since-5)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L79](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L79)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [type()](https://v2.tauri.app/reference/javascript/os/#type)

```ts
function type(): OsType
```

Returns the current operating system type. Returns`'linux'`on Linux,`'macos'`on macOS,`'windows'`on Windows,`'ios'`on iOS and`'android'`on Android.

#### [Returns](https://v2.tauri.app/reference/javascript/os/#returns-7)

[`OsType`](https://v2.tauri.app/reference/javascript/os/#ostype)

#### [Example](https://v2.tauri.app/reference/javascript/os/#example-6)

```typescript
import { type } from '@tauri-apps/plugin-os';const osType = type();
```

#### [Since](https://v2.tauri.app/reference/javascript/os/#since-6)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L123](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L123)

---

[](https://v2.tauri.app/reference/javascript/os/)

### [version()](https://v2.tauri.app/reference/javascript/os/#version)

```ts
function version(): string
```

Returns the current operating system version.

#### [Returns](https://v2.tauri.app/reference/javascript/os/#returns-8)

`string`

#### [Example](https://v2.tauri.app/reference/javascript/os/#example-7)

```typescript
import { version } from '@tauri-apps/plugin-os';const osVersion = version();
```

#### [Since](https://v2.tauri.app/reference/javascript/os/#since-7)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L93](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/os/guest-js/index.ts#L93)