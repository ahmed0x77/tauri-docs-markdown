# https://v2.tauri.app/reference/javascript/api/namespacepath/

# path

The path module provides utilities for working with file and directory paths.

This package is also accessible with`window.__TAURI__.path`when[`app.withGlobalTauri`](https://v2.tauri.app/reference/config/#withglobaltauri)in`tauri.conf.json`is set to`true`.

It is recommended to allowlist only the APIs you use for optimal bundle size and security.

## [Enumerations](https://v2.tauri.app/reference/javascript/api/namespacepath/#enumerations)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [BaseDirectory](https://v2.tauri.app/reference/javascript/api/namespacepath/#basedirectory)

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since)

2.0.0

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/api/namespacepath/#enumeration-members)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [AppCache](https://v2.tauri.app/reference/javascript/api/namespacepath/#appcache)

```ts
AppCache: 16;
```

[appCacheDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#appcachedir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L83](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L83)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [AppConfig](https://v2.tauri.app/reference/javascript/api/namespacepath/#appconfig)

```ts
AppConfig: 13;
```

[appConfigDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#appconfigdir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L71](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L71)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [AppData](https://v2.tauri.app/reference/javascript/api/namespacepath/#appdata)

```ts
AppData: 14;
```

[appDataDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#appdatadir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L75](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L75)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [AppLocalData](https://v2.tauri.app/reference/javascript/api/namespacepath/#applocaldata)

```ts
AppLocalData: 15;
```

[appLocalDataDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#applocaldatadir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L79](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L79)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [AppLog](https://v2.tauri.app/reference/javascript/api/namespacepath/#applog)

```ts
AppLog: 17;
```

[appLogDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#applogdir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L87](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L87)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Audio](https://v2.tauri.app/reference/javascript/api/namespacepath/#audio)

```ts
Audio: 1;
```

[audioDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#audiodir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L23](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L23)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Cache](https://v2.tauri.app/reference/javascript/api/namespacepath/#cache)

```ts
Cache: 2;
```

[cacheDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#cachedir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L27](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L27)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Config](https://v2.tauri.app/reference/javascript/api/namespacepath/#config)

```ts
Config: 3;
```

[configDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#configdir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L31](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L31)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Data](https://v2.tauri.app/reference/javascript/api/namespacepath/#data)

```ts
Data: 4;
```

[dataDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#datadir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L35](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L35)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Desktop](https://v2.tauri.app/reference/javascript/api/namespacepath/#desktop)

```ts
Desktop: 18;
```

[desktopDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#desktopdir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L91](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L91)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Document](https://v2.tauri.app/reference/javascript/api/namespacepath/#document)

```ts
Document: 6;
```

[documentDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#documentdir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L43](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L43)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Download](https://v2.tauri.app/reference/javascript/api/namespacepath/#download)

```ts
Download: 7;
```

[downloadDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#downloaddir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L47](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L47)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Executable](https://v2.tauri.app/reference/javascript/api/namespacepath/#executable)

```ts
Executable: 19;
```

[executableDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#executabledir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L95](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L95)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Font](https://v2.tauri.app/reference/javascript/api/namespacepath/#font)

```ts
Font: 20;
```

[fontDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#fontdir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L99](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L99)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Home](https://v2.tauri.app/reference/javascript/api/namespacepath/#home)

```ts
Home: 21;
```

[homeDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#homedir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L103](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L103)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [LocalData](https://v2.tauri.app/reference/javascript/api/namespacepath/#localdata)

```ts
LocalData: 5;
```

[localDataDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#localdatadir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L39](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L39)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Picture](https://v2.tauri.app/reference/javascript/api/namespacepath/#picture)

```ts
Picture: 8;
```

[pictureDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#picturedir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L51](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L51)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Public](https://v2.tauri.app/reference/javascript/api/namespacepath/#public)

```ts
Public: 9;
```

[publicDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#publicdir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L55](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L55)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Resource](https://v2.tauri.app/reference/javascript/api/namespacepath/#resource)

```ts
Resource: 11;
```

[resourceDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#resourcedir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L63](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L63)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Runtime](https://v2.tauri.app/reference/javascript/api/namespacepath/#runtime)

```ts
Runtime: 22;
```

[runtimeDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#runtimedir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L107](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L107)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Temp](https://v2.tauri.app/reference/javascript/api/namespacepath/#temp)

```ts
Temp: 12;
```

[tempDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#tempdir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L67](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L67)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Template](https://v2.tauri.app/reference/javascript/api/namespacepath/#template)

```ts
Template: 23;
```

[templateDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#templatedir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L111](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L111)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

##### [Video](https://v2.tauri.app/reference/javascript/api/namespacepath/#video)

```ts
Video: 10;
```

[videoDir](https://v2.tauri.app/reference/javascript/api/namespacepath/#videodir)for more information.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L59](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L59)

## [Functions](https://v2.tauri.app/reference/javascript/api/namespacepath/#functions)

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [appCacheDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#appcachedir)

```ts
function appCacheDir(): Promise<string>
```

Returns the path to the suggested directory for your app’s cache files.
Resolves to`${cacheDir}/${bundleIdentifier}`, where`bundleIdentifier`is the[`identifier`](https://v2.tauri.app/reference/config/#identifier)value configured in`tauri.conf.json`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example)

```typescript
import { appCacheDir } from '@tauri-apps/api/path';const appCacheDirPath = await appCacheDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-1)

1.2.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L176](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L176)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [appConfigDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#appconfigdir)

```ts
function appConfigDir(): Promise<string>
```

Returns the path to the suggested directory for your app’s config files.
Resolves to`${configDir}/${bundleIdentifier}`, where`bundleIdentifier`is the[`identifier`](https://v2.tauri.app/reference/config/#identifier)value configured in`tauri.conf.json`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-1)

```typescript
import { appConfigDir } from '@tauri-apps/api/path';const appConfigDirPath = await appConfigDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-2)

1.2.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L125](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L125)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [appDataDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#appdatadir)

```ts
function appDataDir(): Promise<string>
```

Returns the path to the suggested directory for your app’s data files.
Resolves to`${dataDir}/${bundleIdentifier}`, where`bundleIdentifier`is the[`identifier`](https://v2.tauri.app/reference/config/#identifier)value configured in`tauri.conf.json`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-2)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-2)

```typescript
import { appDataDir } from '@tauri-apps/api/path';const appDataDirPath = await appDataDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-3)

1.2.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L142](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L142)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [appLocalDataDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#applocaldatadir)

```ts
function appLocalDataDir(): Promise<string>
```

Returns the path to the suggested directory for your app’s local data files.
Resolves to`${localDataDir}/${bundleIdentifier}`, where`bundleIdentifier`is the[`identifier`](https://v2.tauri.app/reference/config/#identifier)value configured in`tauri.conf.json`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-3)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-3)

```typescript
import { appLocalDataDir } from '@tauri-apps/api/path';const appLocalDataDirPath = await appLocalDataDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-4)

1.2.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L159](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L159)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [appLogDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#applogdir)

```ts
function appLogDir(): Promise<string>
```

Returns the path to the suggested directory for your app’s log files.

Platform-specific

* Linux:Resolves to`${configDir}/${bundleIdentifier}/logs`.
* macOS:Resolves to`${homeDir}/Library/Logs/{bundleIdentifier}`
* Windows:Resolves to`${configDir}/${bundleIdentifier}/logs`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-4)

```typescript
import { appLogDir } from '@tauri-apps/api/path';const appLogDirPath = await appLogDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-5)

1.2.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L604](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L604)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [audioDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#audiodir)

```ts
function audioDir(): Promise<string>
```

Returns the path to the user’s audio directory.

Platform-specific

* Linux:Resolves to[`xdg-user-dirs`](https://www.freedesktop.org/wiki/Software/xdg-user-dirs/)’`XDG_MUSIC_DIR`.
* macOS:Resolves to`$HOME/Music`.
* Windows:Resolves to`{FOLDERID_Music}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-5)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-5)

```typescript
import { audioDir } from '@tauri-apps/api/path';const audioDirPath = await audioDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-6)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L198](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L198)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [basename()](https://v2.tauri.app/reference/javascript/api/namespacepath/#basename)

```ts
function basename(path, ext?): Promise<string>
```

Returns the last portion of a`path`. Trailing directory separators are ignored.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacepath/#parameters)

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | `string` | - |
| `ext`? | `string` | An optional file extension to be removed from the returned path. |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-6)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-6)

```typescript
import { basename } from '@tauri-apps/api/path';const base = await basename('path/to/app.conf');assert(base === 'app.conf');
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-7)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L734](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L734)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [cacheDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#cachedir)

```ts
function cacheDir(): Promise<string>
```

Returns the path to the user’s cache directory.

Platform-specific

* Linux:Resolves to`$XDG_CACHE_HOME`or`$HOME/.cache`.
* macOS:Resolves to`$HOME/Library/Caches`.
* Windows:Resolves to`{FOLDERID_LocalAppData}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-7)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-7)

```typescript
import { cacheDir } from '@tauri-apps/api/path';const cacheDirPath = await cacheDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-8)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L220](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L220)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [configDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#configdir)

```ts
function configDir(): Promise<string>
```

Returns the path to the user’s config directory.

Platform-specific

* Linux:Resolves to`$XDG_CONFIG_HOME`or`$HOME/.config`.
* macOS:Resolves to`$HOME/Library/Application Support`.
* Windows:Resolves to`{FOLDERID_RoamingAppData}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-8)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-8)

```typescript
import { configDir } from '@tauri-apps/api/path';const configDirPath = await configDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-9)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L242](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L242)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [dataDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#datadir)

```ts
function dataDir(): Promise<string>
```

Returns the path to the user’s data directory.

Platform-specific

* Linux:Resolves to`$XDG_DATA_HOME`or`$HOME/.local/share`.
* macOS:Resolves to`$HOME/Library/Application Support`.
* Windows:Resolves to`{FOLDERID_RoamingAppData}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-9)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-9)

```typescript
import { dataDir } from '@tauri-apps/api/path';const dataDirPath = await dataDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-10)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L264](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L264)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [delimiter()](https://v2.tauri.app/reference/javascript/api/namespacepath/#delimiter)

```ts
function delimiter(): string
```

Returns the platform-specific path segment delimiter:

* `;`on Windows
* `:`on POSIX

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-10)

`string`

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-11)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L644](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L644)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [desktopDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#desktopdir)

```ts
function desktopDir(): Promise<string>
```

Returns the path to the user’s desktop directory.

Platform-specific

* Linux:Resolves to[`xdg-user-dirs`](https://www.freedesktop.org/wiki/Software/xdg-user-dirs/)’`XDG_DESKTOP_DIR`.
* macOS:Resolves to`$HOME/Desktop`.
* Windows:Resolves to`{FOLDERID_Desktop}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-11)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-10)

```typescript
import { desktopDir } from '@tauri-apps/api/path';const desktopPath = await desktopDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-12)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L286](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L286)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [dirname()](https://v2.tauri.app/reference/javascript/api/namespacepath/#dirname)

```ts
function dirname(path): Promise<string>
```

Returns the parent directory of a given`path`. Trailing directory separators are ignored.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacepath/#parameters-1)

| Parameter | Type |
| --- | --- |
| `path` | `string` |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-12)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-11)

```typescript
import { dirname } from '@tauri-apps/api/path';const dir = await dirname('/path/to/somedir/');assert(dir === '/path/to');
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-13)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L703](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L703)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [documentDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#documentdir)

```ts
function documentDir(): Promise<string>
```

Returns the path to the user’s document directory.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-13)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-12)

```typescript
import { documentDir } from '@tauri-apps/api/path';const documentDirPath = await documentDir();
```

Platform-specific

* Linux:Resolves to[`xdg-user-dirs`](https://www.freedesktop.org/wiki/Software/xdg-user-dirs/)’`XDG_DOCUMENTS_DIR`.
* macOS:Resolves to`$HOME/Documents`.
* Windows:Resolves to`{FOLDERID_Documents}`.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-14)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L308](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L308)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [downloadDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#downloaddir)

```ts
function downloadDir(): Promise<string>
```

Returns the path to the user’s download directory.

Platform-specific

* Linux: Resolves to[`xdg-user-dirs`](https://www.freedesktop.org/wiki/Software/xdg-user-dirs/)’`XDG_DOWNLOAD_DIR`.
* macOS: Resolves to`$HOME/Downloads`.
* Windows: Resolves to`{FOLDERID_Downloads}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-14)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-13)

```typescript
import { downloadDir } from '@tauri-apps/api/path';const downloadDirPath = await downloadDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-15)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L330](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L330)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [executableDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#executabledir)

```ts
function executableDir(): Promise<string>
```

Returns the path to the user’s executable directory.

Platform-specific

* Linux:Resolves to`$XDG_BIN_HOME/../bin`or`$XDG_DATA_HOME/../bin`or`$HOME/.local/bin`.
* macOS:Not supported.
* Windows:Not supported.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-15)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-14)

```typescript
import { executableDir } from '@tauri-apps/api/path';const executableDirPath = await executableDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-16)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L352](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L352)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [extname()](https://v2.tauri.app/reference/javascript/api/namespacepath/#extname)

```ts
function extname(path): Promise<string>
```

Returns the extension of the`path`.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacepath/#parameters-2)

| Parameter | Type |
| --- | --- |
| `path` | `string` |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-16)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-15)

```typescript
import { extname } from '@tauri-apps/api/path';const ext = await extname('/path/to/file.html');assert(ext === 'html');
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-17)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L718](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L718)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [fontDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#fontdir)

```ts
function fontDir(): Promise<string>
```

Returns the path to the user’s font directory.

Platform-specific

* Linux:Resolves to`$XDG_DATA_HOME/fonts`or`$HOME/.local/share/fonts`.
* macOS:Resolves to`$HOME/Library/Fonts`.
* Windows:Not supported.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-17)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-16)

```typescript
import { fontDir } from '@tauri-apps/api/path';const fontDirPath = await fontDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-18)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L374](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L374)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [homeDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#homedir)

```ts
function homeDir(): Promise<string>
```

Returns the path to the user’s home directory.

Platform-specific

* Linux:Resolves to`$HOME`.
* macOS:Resolves to`$HOME`.
* Windows:Resolves to`{FOLDERID_Profile}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-18)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-17)

```typescript
import { homeDir } from '@tauri-apps/api/path';const homeDirPath = await homeDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-19)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L396](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L396)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [isAbsolute()](https://v2.tauri.app/reference/javascript/api/namespacepath/#isabsolute)

```ts
function isAbsolute(path): Promise<boolean>
```

Returns whether the path is absolute or not.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacepath/#parameters-3)

| Parameter | Type |
| --- | --- |
| `path` | `string` |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-19)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-18)

```typescript
import { isAbsolute } from '@tauri-apps/api/path';assert(await isAbsolute('/home/tauri'));
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-20)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L748](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L748)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [join()](https://v2.tauri.app/reference/javascript/api/namespacepath/#join)

```ts
function join(...paths): Promise<string>
```

Joins all given`path`segments together using the platform-specific separator as a delimiter, then normalizes the resulting path.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacepath/#parameters-4)

| Parameter | Type |
| --- | --- |
| …`paths` | `string`[] |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-20)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-19)

```typescript
import { join, appDataDir } from '@tauri-apps/api/path';const appDataDirPath = await appDataDir();const path = await join(appDataDirPath, 'users', 'tauri', 'avatar.png');
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-21)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L688](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L688)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [localDataDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#localdatadir)

```ts
function localDataDir(): Promise<string>
```

Returns the path to the user’s local data directory.

Platform-specific

* Linux:Resolves to`$XDG_DATA_HOME`or`$HOME/.local/share`.
* macOS:Resolves to`$HOME/Library/Application Support`.
* Windows:Resolves to`{FOLDERID_LocalAppData}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-21)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-20)

```typescript
import { localDataDir } from '@tauri-apps/api/path';const localDataDirPath = await localDataDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-22)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L418](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L418)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [normalize()](https://v2.tauri.app/reference/javascript/api/namespacepath/#normalize)

```ts
function normalize(path): Promise<string>
```

Normalizes the given`path`, resolving`'..'`and`'.'`segments and resolve symbolic links.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacepath/#parameters-5)

| Parameter | Type |
| --- | --- |
| `path` | `string` |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-22)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-21)

```typescript
import { normalize, appDataDir } from '@tauri-apps/api/path';const appDataDirPath = await appDataDir();const path = await normalize(`${appDataDirPath}/../users/tauri/avatar.png`);
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-23)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L673](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L673)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [pictureDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#picturedir)

```ts
function pictureDir(): Promise<string>
```

Returns the path to the user’s picture directory.

Platform-specific

* Linux:Resolves to[`xdg-user-dirs`](https://www.freedesktop.org/wiki/Software/xdg-user-dirs/)’`XDG_PICTURES_DIR`.
* macOS:Resolves to`$HOME/Pictures`.
* Windows:Resolves to`{FOLDERID_Pictures}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-23)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-22)

```typescript
import { pictureDir } from '@tauri-apps/api/path';const pictureDirPath = await pictureDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-24)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L440](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L440)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [publicDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#publicdir)

```ts
function publicDir(): Promise<string>
```

Returns the path to the user’s public directory.

Platform-specific

* Linux:Resolves to[`xdg-user-dirs`](https://www.freedesktop.org/wiki/Software/xdg-user-dirs/)’`XDG_PUBLICSHARE_DIR`.
* macOS:Resolves to`$HOME/Public`.
* Windows:Resolves to`{FOLDERID_Public}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-24)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-23)

```typescript
import { publicDir } from '@tauri-apps/api/path';const publicDirPath = await publicDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-25)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L462](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L462)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [resolve()](https://v2.tauri.app/reference/javascript/api/namespacepath/#resolve)

```ts
function resolve(...paths): Promise<string>
```

Resolves a sequence of`paths`or`path`segments into an absolute path.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacepath/#parameters-6)

| Parameter | Type |
| --- | --- |
| …`paths` | `string`[] |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-25)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-24)

```typescript
import { resolve, appDataDir } from '@tauri-apps/api/path';const appDataDirPath = await appDataDir();const path = await resolve(appDataDirPath, '..', 'users', 'tauri', 'avatar.png');
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-26)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L658](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L658)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [resolveResource()](https://v2.tauri.app/reference/javascript/api/namespacepath/#resolveresource)

```ts
function resolveResource(resourcePath): Promise<string>
```

Resolve the path to a resource file.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacepath/#parameters-7)

| Parameter | Type | Description |
| --- | --- | --- |
| `resourcePath` | `string` | The path to the resource. Must follow the same syntax as defined in`tauri.conf.json > bundle > resources`, i.e. keeping subfolders and parent dir components (`../`). |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-26)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

The full path to the resource.

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-25)

```typescript
import { resolveResource } from '@tauri-apps/api/path';const resourcePath = await resolveResource('script.sh');
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-27)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L515](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L515)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [resourceDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#resourcedir)

```ts
function resourceDir(): Promise<string>
```

Returns the path to the application’s resource directory.
To resolve a resource path, see[`resolveResource`](https://v2.tauri.app/reference/javascript/api/namespacepath/#resolveresource).

## [Platform-specific](https://v2.tauri.app/reference/javascript/api/namespacepath/#platform-specific)

Although we provide the exact path where this function resolves to,
this is not a contract and things might change in the future

* Windows:Resolves to the directory that contains the main executable.
* Linux:When running in an AppImage, the`APPDIR`variable will be set to
the mounted location of the app, and the resource dir will be`${APPDIR}/usr/lib/${exe_name}`.
If not running in an AppImage, the path is`/usr/lib/${exe_name}`.
When running the app from`src-tauri/target/(debug|release)/`, the path is`${exe_dir}/../lib/${exe_name}`.
* macOS:Resolves to`${exe_dir}/../Resources`(inside .app).
* iOS:Resolves to`${exe_dir}/assets`.
* Android:Currently the resources are stored in the APK as assets so it’s not a normal file system path,
we return a special URI prefix`asset://localhost/`here that can be used with the[file system plugin](https://tauri.app/plugin/file-system/),

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-27)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-26)

```typescript
import { resourceDir } from '@tauri-apps/api/path';const resourceDirPath = await resourceDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-28)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L495](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L495)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [runtimeDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#runtimedir)

```ts
function runtimeDir(): Promise<string>
```

Returns the path to the user’s runtime directory.

Platform-specific

* Linux:Resolves to`$XDG_RUNTIME_DIR`.
* macOS:Not supported.
* Windows:Not supported.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-28)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-27)

```typescript
import { runtimeDir } from '@tauri-apps/api/path';const runtimeDirPath = await runtimeDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-29)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L538](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L538)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [sep()](https://v2.tauri.app/reference/javascript/api/namespacepath/#sep)

```ts
function sep(): string
```

Returns the platform-specific path segment separator:

* `\`on Windows
* `/`on POSIX

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-29)

`string`

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-30)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L633](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L633)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [tempDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#tempdir)

```ts
function tempDir(): Promise<string>
```

Returns a temporary directory.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-30)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-28)

```typescript
import { tempDir } from '@tauri-apps/api/path';const temp = await tempDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-31)

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L620](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L620)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [templateDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#templatedir)

```ts
function templateDir(): Promise<string>
```

Returns the path to the user’s template directory.

Platform-specific

* Linux:Resolves to[`xdg-user-dirs`](https://www.freedesktop.org/wiki/Software/xdg-user-dirs/)’`XDG_TEMPLATES_DIR`.
* macOS:Not supported.
* Windows:Resolves to`{FOLDERID_Templates}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-31)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-29)

```typescript
import { templateDir } from '@tauri-apps/api/path';const templateDirPath = await templateDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-32)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L560](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L560)

---

[](https://v2.tauri.app/reference/javascript/api/namespacepath/)

### [videoDir()](https://v2.tauri.app/reference/javascript/api/namespacepath/#videodir)

```ts
function videoDir(): Promise<string>
```

Returns the path to the user’s video directory.

Platform-specific

* Linux:Resolves to[`xdg-user-dirs`](https://www.freedesktop.org/wiki/Software/xdg-user-dirs/)’`XDG_VIDEOS_DIR`.
* macOS:Resolves to`$HOME/Movies`.
* Windows:Resolves to`{FOLDERID_Videos}`.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacepath/#returns-32)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacepath/#example-30)

```typescript
import { videoDir } from '@tauri-apps/api/path';const videoDirPath = await videoDir();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacepath/#since-33)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L582](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/path.ts#L582)