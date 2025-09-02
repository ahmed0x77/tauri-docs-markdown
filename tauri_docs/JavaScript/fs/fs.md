# https://v2.tauri.app/reference/javascript/fs/

# @tauri-apps/plugin-fs

Access the file system.

## [Security](https://v2.tauri.app/reference/javascript/fs/#security)

This module prevents path traversal, not allowing parent directory accessors to be used
(i.e. “/usr/path/to/../file” or ”../path/to/file” paths are not allowed).
Paths accessed with this API must be either relative to one of the[base directories](https://v2.tauri.app/reference/javascript/fs/#basedirectory)or created with the[path API](https://v2.tauri.app/reference/javascript/api/namespacepath/).

The API has a scope configuration that forces you to restrict the paths that can be accessed using glob patterns.

The scope configuration is an array of glob patterns describing file/directory paths that are allowed.
For instance, this scope configuration allowsallenabled`fs`APIs to (only) access files in thedatabasesdirectory of the[`$APPDATA`directory](https://v2.tauri.app/reference/javascript/api/namespacepath/#appdatadir):

```json
{  "permissions": [    {      "identifier": "fs:scope",      "allow": [{ "path": "$APPDATA/databases/*" }]    }  ]}
```

Scopes can also be applied to specific`fs`APIs by using the API’s identifier instead of`fs:scope`:

```json
{  "permissions": [    {      "identifier": "fs:allow-exists",      "allow": [{ "path": "$APPDATA/databases/*" }]    }  ]}
```

Notice the use of the`$APPDATA`variable. The value is injected at runtime, resolving to the[app data directory](https://v2.tauri.app/reference/javascript/api/namespacepath/#appdatadir).

The available variables are:[`$APPCONFIG`](https://v2.tauri.app/reference/javascript/api/namespacepath/#appconfigdir),[`$APPDATA`](https://v2.tauri.app/reference/javascript/api/namespacepath/#appdatadir),[`$APPLOCALDATA`](https://v2.tauri.app/reference/javascript/api/namespacepath/#applocaldatadir),[`$APPCACHE`](https://v2.tauri.app/reference/javascript/api/namespacepath/#appcachedir),[`$APPLOG`](https://v2.tauri.app/reference/javascript/api/namespacepath/#applogdir),[`$AUDIO`](https://v2.tauri.app/reference/javascript/api/namespacepath/#audiodir),[`$CACHE`](https://v2.tauri.app/reference/javascript/api/namespacepath/#cachedir),[`$CONFIG`](https://v2.tauri.app/reference/javascript/api/namespacepath/#configdir),[`$DATA`](https://v2.tauri.app/reference/javascript/api/namespacepath/#datadir),[`$LOCALDATA`](https://v2.tauri.app/reference/javascript/api/namespacepath/#localdatadir),[`$DESKTOP`](https://v2.tauri.app/reference/javascript/api/namespacepath/#desktopdir),[`$DOCUMENT`](https://v2.tauri.app/reference/javascript/api/namespacepath/#documentdir),[`$DOWNLOAD`](https://v2.tauri.app/reference/javascript/api/namespacepath/#downloaddir),[`$EXE`](https://v2.tauri.app/reference/javascript/api/namespacepath/#executabledir),[`$FONT`](https://v2.tauri.app/reference/javascript/api/namespacepath/#fontdir),[`$HOME`](https://v2.tauri.app/reference/javascript/api/namespacepath/#homedir),[`$PICTURE`](https://v2.tauri.app/reference/javascript/api/namespacepath/#picturedir),[`$PUBLIC`](https://v2.tauri.app/reference/javascript/api/namespacepath/#publicdir),[`$RUNTIME`](https://v2.tauri.app/reference/javascript/api/namespacepath/#runtimedir),[`$TEMPLATE`](https://v2.tauri.app/reference/javascript/api/namespacepath/#templatedir),[`$VIDEO`](https://v2.tauri.app/reference/javascript/api/namespacepath/#videodir),[`$RESOURCE`](https://v2.tauri.app/reference/javascript/api/namespacepath/#resourcedir),[`$TEMP`](https://v2.tauri.app/reference/javascript/api/namespacepath/#tempdir).

Trying to execute any API with a URL not configured on the scope results in a promise rejection due to denied access.

## [Enumerations](https://v2.tauri.app/reference/javascript/fs/#enumerations)

[](https://v2.tauri.app/reference/javascript/fs/)

### [BaseDirectory](https://v2.tauri.app/reference/javascript/fs/#basedirectory)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since)

2.0.0

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/fs/#enumeration-members)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [AppCache](https://v2.tauri.app/reference/javascript/fs/#appcache)

```ts
AppCache: 16;
```

appCacheDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [AppConfig](https://v2.tauri.app/reference/javascript/fs/#appconfig)

```ts
AppConfig: 13;
```

appConfigDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [AppData](https://v2.tauri.app/reference/javascript/fs/#appdata)

```ts
AppData: 14;
```

appDataDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [AppLocalData](https://v2.tauri.app/reference/javascript/fs/#applocaldata)

```ts
AppLocalData: 15;
```

appLocalDataDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [AppLog](https://v2.tauri.app/reference/javascript/fs/#applog)

```ts
AppLog: 17;
```

appLogDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Audio](https://v2.tauri.app/reference/javascript/fs/#audio)

```ts
Audio: 1;
```

audioDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Cache](https://v2.tauri.app/reference/javascript/fs/#cache)

```ts
Cache: 2;
```

cacheDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Config](https://v2.tauri.app/reference/javascript/fs/#config)

```ts
Config: 3;
```

configDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Data](https://v2.tauri.app/reference/javascript/fs/#data)

```ts
Data: 4;
```

dataDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Desktop](https://v2.tauri.app/reference/javascript/fs/#desktop)

```ts
Desktop: 18;
```

desktopDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Document](https://v2.tauri.app/reference/javascript/fs/#document)

```ts
Document: 6;
```

documentDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Download](https://v2.tauri.app/reference/javascript/fs/#download)

```ts
Download: 7;
```

downloadDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Executable](https://v2.tauri.app/reference/javascript/fs/#executable)

```ts
Executable: 19;
```

executableDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Font](https://v2.tauri.app/reference/javascript/fs/#font)

```ts
Font: 20;
```

fontDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Home](https://v2.tauri.app/reference/javascript/fs/#home)

```ts
Home: 21;
```

homeDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [LocalData](https://v2.tauri.app/reference/javascript/fs/#localdata)

```ts
LocalData: 5;
```

localDataDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Picture](https://v2.tauri.app/reference/javascript/fs/#picture)

```ts
Picture: 8;
```

pictureDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Public](https://v2.tauri.app/reference/javascript/fs/#public)

```ts
Public: 9;
```

publicDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Resource](https://v2.tauri.app/reference/javascript/fs/#resource)

```ts
Resource: 11;
```

resourceDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Runtime](https://v2.tauri.app/reference/javascript/fs/#runtime)

```ts
Runtime: 22;
```

runtimeDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Temp](https://v2.tauri.app/reference/javascript/fs/#temp)

```ts
Temp: 12;
```

tempDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Template](https://v2.tauri.app/reference/javascript/fs/#template)

```ts
Template: 23;
```

templateDir for more information.

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Video](https://v2.tauri.app/reference/javascript/fs/#video)

```ts
Video: 10;
```

videoDir for more information.

Source: undefined

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [SeekMode](https://v2.tauri.app/reference/javascript/fs/#seekmode)

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/fs/#enumeration-members-1)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Current](https://v2.tauri.app/reference/javascript/fs/#current)

```ts
Current: 1;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L80](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L80)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [End](https://v2.tauri.app/reference/javascript/fs/#end)

```ts
End: 2;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L81](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L81)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [Start](https://v2.tauri.app/reference/javascript/fs/#start)

```ts
Start: 0;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L79](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L79)

## [Classes](https://v2.tauri.app/reference/javascript/fs/#classes)

[](https://v2.tauri.app/reference/javascript/fs/)

### [FileHandle](https://v2.tauri.app/reference/javascript/fs/#filehandle)

The Tauri abstraction for reading and writing files.

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-1)

2.0.0

#### [Extends](https://v2.tauri.app/reference/javascript/fs/#extends)

* `Resource`

#### [Constructors](https://v2.tauri.app/reference/javascript/fs/#constructors)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [new FileHandle()](https://v2.tauri.app/reference/javascript/fs/#new-filehandle)

```ts
new FileHandle(rid): FileHandle
```

| Parameter | Type |
| --- | --- |
| `rid` | `number` |

[`FileHandle`](https://v2.tauri.app/reference/javascript/fs/#filehandle)

`Resource.constructor`

Source: undefined

#### [Accessors](https://v2.tauri.app/reference/javascript/fs/#accessors)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [rid](https://v2.tauri.app/reference/javascript/fs/#rid)

```ts
get rid(): number
```

`number`

`Resource.rid`

Source: undefined

#### [Methods](https://v2.tauri.app/reference/javascript/fs/#methods)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [close()](https://v2.tauri.app/reference/javascript/fs/#close)

```ts
close(): Promise<void>
```

Destroys and cleans up this resource from memory.You should not call any method on this object anymore and should drop any reference to it.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`Resource.close`

Source: undefined

[](https://v2.tauri.app/reference/javascript/fs/)

##### [read()](https://v2.tauri.app/reference/javascript/fs/#read)

```ts
read(buffer): Promise<null | number>
```

Reads up to`p.byteLength`bytes into`p`. It resolves to the number of
bytes read (`0`<`n`<=`p.byteLength`) and rejects if any error
encountered. Even if`read()`resolves to`n`<`p.byteLength`, it may
use all of`p`as scratch space during the call. If some data is
available but not`p.byteLength`bytes,`read()`conventionally resolves
to what is available instead of waiting for more.

When`read()`encounters end-of-file condition, it resolves to EOF
(`null`).

When`read()`encounters an error, it rejects with an error.

Callers should always process the`n`>`0`bytes returned before
considering the EOF (`null`). Doing so correctly handles I/O errors that
happen after reading some bytes and also both of the allowed EOF
behaviors.

| Parameter | Type |
| --- | --- |
| `buffer` | [`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|`number`>

```typescript
import { open, BaseDirectory } from "@tauri-apps/plugin-fs"// if "$APPCONFIG/foo/bar.txt" contains the text "hello world":const file = await open("foo/bar.txt", { baseDir: BaseDirectory.AppConfig });const buf = new Uint8Array(100);const numberOfBytesRead = await file.read(buf); // 11 bytesconst text = new TextDecoder().decode(buf);  // "hello world"await file.close();
```

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L314](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L314)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [seek()](https://v2.tauri.app/reference/javascript/fs/#seek)

```ts
seek(offset, whence): Promise<number>
```

Seek sets the offset for the next`read()`or`write()`to offset,
interpreted according to`whence`:`Start`means relative to the
start of the file,`Current`means relative to the current offset,
and`End`means relative to the end. Seek resolves to the new offset
relative to the start of the file.

Seeking to an offset before the start of the file is an error. Seeking to
any positive offset is legal, but the behavior of subsequent I/O
operations on the underlying object is implementation-dependent.
It returns the number of cursor position.

| Parameter | Type |
| --- | --- |
| `offset` | `number` |
| `whence` | [`SeekMode`](https://v2.tauri.app/reference/javascript/fs/#seekmode) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`number`>

```typescript
import { open, SeekMode, BaseDirectory } from '@tauri-apps/plugin-fs';
// Given hello.txt pointing to file with "Hello world", which is 11 bytes long:const file = await open('hello.txt', { read: true, write: true, truncate: true, create: true, baseDir: BaseDirectory.AppLocalData });await file.write(new TextEncoder().encode("Hello world"));
// Seek 6 bytes from the start of the fileconsole.log(await file.seek(6, SeekMode.Start)); // "6"// Seek 2 more bytes from the current positionconsole.log(await file.seek(2, SeekMode.Current)); // "8"// Seek backwards 2 bytes from the end of the fileconsole.log(await file.seek(-2, SeekMode.End)); // "9" (e.g. 11-2)
await file.close();
```

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L369](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L369)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [stat()](https://v2.tauri.app/reference/javascript/fs/#stat)

```ts
stat(): Promise<FileInfo>
```

Returns a[`FileInfo`](https://v2.tauri.app/reference/javascript/fs/#fileinfo)for this file.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`FileInfo`](https://v2.tauri.app/reference/javascript/fs/#fileinfo)>

```typescript
import { open, BaseDirectory } from '@tauri-apps/plugin-fs';const file = await open("file.txt", { read: true, baseDir: BaseDirectory.AppLocalData });const fileInfo = await file.stat();console.log(fileInfo.isFile); // trueawait file.close();
```

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L391](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L391)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [truncate()](https://v2.tauri.app/reference/javascript/fs/#truncate)

```ts
truncate(len?): Promise<void>
```

Truncates or extends this file, to reach the specified`len`.
If`len`is not specified then the entire file contents are truncated.

| Parameter | Type |
| --- | --- |
| `len`? | `number` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

```typescript
import { open, BaseDirectory } from '@tauri-apps/plugin-fs';
// truncate the entire fileconst file = await open("my_file.txt", { read: true, write: true, create: true, baseDir: BaseDirectory.AppLocalData });await file.truncate();
// truncate part of the fileconst file = await open("my_file.txt", { read: true, write: true, create: true, baseDir: BaseDirectory.AppLocalData });await file.write(new TextEncoder().encode("Hello World"));await file.truncate(7);const data = new Uint8Array(32);await file.read(data);console.log(new TextDecoder().decode(data)); // Hello Wawait file.close();
```

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L423](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L423)

[](https://v2.tauri.app/reference/javascript/fs/)

##### [write()](https://v2.tauri.app/reference/javascript/fs/#write)

```ts
write(data): Promise<number>
```

Writes`data.byteLength`bytes from`data`to the underlying data stream. It
resolves to the number of bytes written from`data`(`0`<=`n`<=`data.byteLength`) or reject with the error encountered that caused the
write to stop early.`write()`must reject with a non-null error if
would resolve to`n`<`data.byteLength`.`write()`must not modify the
slice data, even temporarily.

| Parameter | Type |
| --- | --- |
| `data` | [`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`number`>

```typescript
import { open, write, BaseDirectory } from '@tauri-apps/plugin-fs';const encoder = new TextEncoder();const data = encoder.encode("Hello world");const file = await open("bar.txt", { write: true, baseDir: BaseDirectory.AppLocalData });const bytesWritten = await file.write(data); // 11await file.close();
```

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L450](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L450)

## [Interfaces](https://v2.tauri.app/reference/javascript/fs/#interfaces)

[](https://v2.tauri.app/reference/javascript/fs/)

### [CopyFileOptions](https://v2.tauri.app/reference/javascript/fs/#copyfileoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-7)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`fromPathBaseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`fromPath`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L586](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L586) |
| [](https://v2.tauri.app/reference/javascript/fs/)`toPathBaseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`toPath`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L588](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L588) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [CreateOptions](https://v2.tauri.app/reference/javascript/fs/#createoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-8)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-1)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L463](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L463) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [DebouncedWatchOptions](https://v2.tauri.app/reference/javascript/fs/#debouncedwatchoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-9)

2.0.0

#### [Extends](https://v2.tauri.app/reference/javascript/fs/#extends-1)

* [`WatchOptions`](https://v2.tauri.app/reference/javascript/fs/#watchoptions)

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-2)

| Property | Type | Description | Inherited from | Defined in |
| --- | --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path` | [`WatchOptions`](https://v2.tauri.app/reference/javascript/fs/#watchoptions).[`baseDir`](https://v2.tauri.app/reference/javascript/fs/#basedir-10) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1175](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1175) |
| [](https://v2.tauri.app/reference/javascript/fs/)`delayMs?` | `number` | Debounce delay | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1183](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1183) |
| [](https://v2.tauri.app/reference/javascript/fs/)`recursive?` | `boolean` | Watch a directory recursively | [`WatchOptions`](https://v2.tauri.app/reference/javascript/fs/#watchoptions).[`recursive`](https://v2.tauri.app/reference/javascript/fs/#recursive-3) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1173](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1173) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [DirEntry](https://v2.tauri.app/reference/javascript/fs/#direntry)

A disk entry which is either a file, a directory or a symlink.

This is the result of the[`readDir`](https://v2.tauri.app/reference/javascript/fs/#readdir).

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-10)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-3)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`isDirectory` | `boolean` | Specifies whether this entry is a directory or not. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L677](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L677) |
| [](https://v2.tauri.app/reference/javascript/fs/)`isFile` | `boolean` | Specifies whether this entry is a file or not. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L679](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L679) |
| [](https://v2.tauri.app/reference/javascript/fs/)`isSymlink` | `boolean` | Specifies whether this entry is a symlink or not. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L681](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L681) |
| [](https://v2.tauri.app/reference/javascript/fs/)`name` | `string` | The name of the entry (file name with extension or directory name). | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L675](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L675) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [ExistsOptions](https://v2.tauri.app/reference/javascript/fs/#existsoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-11)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-4)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1140](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1140) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [FileInfo](https://v2.tauri.app/reference/javascript/fs/#fileinfo)

A FileInfo describes a file and is returned by`stat`,`lstat`or`fstat`.

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-12)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-5)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`atime` | `null`|[`Date`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Date) | The last access time of the file. This corresponds to the`atime`field from`stat`on Unix and`ftLastAccessTime`on Windows. This may not be available on all platforms. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L120](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L120) |
| [](https://v2.tauri.app/reference/javascript/fs/)`birthtime` | `null`|[`Date`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Date) | The creation time of the file. This corresponds to the`birthtime`field from`stat`on Mac/BSD and`ftCreationTime`on Windows. This may not be available on all platforms. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L126](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L126) |
| [](https://v2.tauri.app/reference/javascript/fs/)`blksize` | `null`|`number` | Blocksize for filesystem I/O. Platform-specific -Windows:Unsupported. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L203](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L203) |
| [](https://v2.tauri.app/reference/javascript/fs/)`blocks` | `null`|`number` | Number of blocks allocated to the file, in 512-byte units. Platform-specific -Windows:Unsupported. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L211](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L211) |
| [](https://v2.tauri.app/reference/javascript/fs/)`dev` | `null`|`number` | ID of the device containing the file. Platform-specific -Windows:Unsupported. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L146](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L146) |
| [](https://v2.tauri.app/reference/javascript/fs/)`fileAttributes` | `null`|`number` | This field contains the file system attribute information for a file or directory. For possible values and their descriptions, see[File Attribute Constants](https://docs.microsoft.com/en-us/windows/win32/fileio/file-attribute-constants)in the Windows Dev Center Platform-specific -macOS / Linux / Android / iOS:Unsupported. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L138](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L138) |
| [](https://v2.tauri.app/reference/javascript/fs/)`gid` | `null`|`number` | Group ID of the owner of this file. Platform-specific -Windows:Unsupported. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L187](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L187) |
| [](https://v2.tauri.app/reference/javascript/fs/)`ino` | `null`|`number` | Inode number. Platform-specific -Windows:Unsupported. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L154](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L154) |
| [](https://v2.tauri.app/reference/javascript/fs/)`isDirectory` | `boolean` | True if this is info for a regular directory. Mutually exclusive to`FileInfo.isFile`and`FileInfo.isSymlink`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L99](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L99) |
| [](https://v2.tauri.app/reference/javascript/fs/)`isFile` | `boolean` | True if this is info for a regular file. Mutually exclusive to`FileInfo.isDirectory`and`FileInfo.isSymlink`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L94](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L94) |
| [](https://v2.tauri.app/reference/javascript/fs/)`isSymlink` | `boolean` | True if this is info for a symlink. Mutually exclusive to`FileInfo.isFile`and`FileInfo.isDirectory`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L104](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L104) |
| [](https://v2.tauri.app/reference/javascript/fs/)`mode` | `null`|`number` | The underlying raw`st_mode`bits that contain the standard Unix permissions for this file/directory. Platform-specific -Windows:Unsupported. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L163](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L163) |
| [](https://v2.tauri.app/reference/javascript/fs/)`mtime` | `null`|[`Date`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Date) | The last modification time of the file. This corresponds to the`mtime`field from`stat`on Linux/Mac OS and`ftLastWriteTime`on Windows. This may not be available on all platforms. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L114](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L114) |
| [](https://v2.tauri.app/reference/javascript/fs/)`nlink` | `null`|`number` | Number of hard links pointing to this file. Platform-specific -Windows:Unsupported. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L171](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L171) |
| [](https://v2.tauri.app/reference/javascript/fs/)`rdev` | `null`|`number` | Device ID of this file. Platform-specific -Windows:Unsupported. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L195](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L195) |
| [](https://v2.tauri.app/reference/javascript/fs/)`readonly` | `boolean` | Whether this is a readonly (unwritable) file. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L128](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L128) |
| [](https://v2.tauri.app/reference/javascript/fs/)`size` | `number` | The size of the file, in bytes. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L108](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L108) |
| [](https://v2.tauri.app/reference/javascript/fs/)`uid` | `null`|`number` | User ID of the owner of this file. Platform-specific -Windows:Unsupported. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L179](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L179) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [MkdirOptions](https://v2.tauri.app/reference/javascript/fs/#mkdiroptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-13)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-6)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L631](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L631) |
| [](https://v2.tauri.app/reference/javascript/fs/)`mode?` | `number` | Permissions to use when creating the directory (defaults to`0o777`, before the process’s umask). Ignored on Windows. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L625](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L625) |
| [](https://v2.tauri.app/reference/javascript/fs/)`recursive?` | `boolean` | Defaults to`false`. If set to`true`, means that any intermediate directories will also be created (as with the shell command`mkdir -p`). | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L629](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L629) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [OpenOptions](https://v2.tauri.app/reference/javascript/fs/#openoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-14)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-7)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`append?` | `boolean` | Sets the option for the append mode. This option, when`true`, means that writes will append to a file instead of overwriting previous contents. Note that setting`{ write: true, append: true }`has the same effect as setting only`{ append: true }`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L518](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L518) |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L546](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L546) |
| [](https://v2.tauri.app/reference/javascript/fs/)`create?` | `boolean` | Sets the option to allow creating a new file, if one doesn’t already exist at the specified path. Requires write or append access to be used. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L531](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L531) |
| [](https://v2.tauri.app/reference/javascript/fs/)`createNew?` | `boolean` | Defaults to`false`. If set to`true`, no file, directory, or symlink is allowed to exist at the target location. Requires write or append access to be used. When createNew is set to`true`, create and truncate are ignored. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L538](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L538) |
| [](https://v2.tauri.app/reference/javascript/fs/)`mode?` | `number` | Permissions to use if creating the file (defaults to`0o666`, before the process’s umask). Ignored on Windows. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L544](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L544) |
| [](https://v2.tauri.app/reference/javascript/fs/)`read?` | `boolean` | Sets the option for read access. This option, when`true`, means that the file should be read-able if opened. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L504](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L504) |
| [](https://v2.tauri.app/reference/javascript/fs/)`truncate?` | `boolean` | Sets the option for truncating a previous file. If a file is successfully opened with this option set it will truncate the file to`0`size if it already exists. The file must be opened with write access for truncate to work. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L525](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L525) |
| [](https://v2.tauri.app/reference/javascript/fs/)`write?` | `boolean` | Sets the option for write access. This option, when`true`, means that the file should be write-able if opened. If the file already exists, any write calls on it will overwrite its contents, by default without truncating it. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L511](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L511) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [ReadDirOptions](https://v2.tauri.app/reference/javascript/fs/#readdiroptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-15)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-8)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L663](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L663) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [ReadFileOptions](https://v2.tauri.app/reference/javascript/fs/#readfileoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-16)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-9)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L725](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L725) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [RemoveOptions](https://v2.tauri.app/reference/javascript/fs/#removeoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-17)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-10)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L862](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L862) |
| [](https://v2.tauri.app/reference/javascript/fs/)`recursive?` | `boolean` | Defaults to`false`. If set to`true`, path will be removed even if it’s a non-empty directory. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L860](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L860) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [RenameOptions](https://v2.tauri.app/reference/javascript/fs/#renameoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-18)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-11)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`newPathBaseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`newPath`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L898](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L898) |
| [](https://v2.tauri.app/reference/javascript/fs/)`oldPathBaseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`oldPath`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L896](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L896) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [StatOptions](https://v2.tauri.app/reference/javascript/fs/#statoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-19)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-12)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L940](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L940) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [TruncateOptions](https://v2.tauri.app/reference/javascript/fs/#truncateoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-20)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-13)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L999](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L999) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [WatchEvent](https://v2.tauri.app/reference/javascript/fs/#watchevent)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-21)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-14)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`attrs` | `unknown` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1192](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1192) |
| [](https://v2.tauri.app/reference/javascript/fs/)`paths` | `string`[] | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1191](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1191) |
| [](https://v2.tauri.app/reference/javascript/fs/)`type` | [`WatchEventKind`](https://v2.tauri.app/reference/javascript/fs/#watcheventkind) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1190](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1190) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [WatchOptions](https://v2.tauri.app/reference/javascript/fs/#watchoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-22)

2.0.0

#### [Extended by](https://v2.tauri.app/reference/javascript/fs/#extended-by)

* [`DebouncedWatchOptions`](https://v2.tauri.app/reference/javascript/fs/#debouncedwatchoptions)

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-15)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1175](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1175) |
| [](https://v2.tauri.app/reference/javascript/fs/)`recursive?` | `boolean` | Watch a directory recursively | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1173](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1173) |

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [WriteFileOptions](https://v2.tauri.app/reference/javascript/fs/#writefileoptions)

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-23)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/fs/#properties-16)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/fs/)`append?` | `boolean` | Defaults to`false`. If set to`true`, will append to a file instead of overwriting previous contents. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1043](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1043) |
| [](https://v2.tauri.app/reference/javascript/fs/)`baseDir?` | [`BaseDirectory`](https://v2.tauri.app/reference/javascript/fs/#basedirectory) | Base directory for`path` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1051](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1051) |
| [](https://v2.tauri.app/reference/javascript/fs/)`create?` | `boolean` | Sets the option to allow creating a new file, if one doesn’t already exist at the specified path (defaults to`true`). | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1045](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1045) |
| [](https://v2.tauri.app/reference/javascript/fs/)`createNew?` | `boolean` | Sets the option to create a new file, failing if it already exists. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1047](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1047) |
| [](https://v2.tauri.app/reference/javascript/fs/)`mode?` | `number` | File permissions. Ignored on Windows. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1049](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1049) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/fs/#type-aliases)

[](https://v2.tauri.app/reference/javascript/fs/)

### [UnwatchFn()](https://v2.tauri.app/reference/javascript/fs/#unwatchfn)

```ts
type UnwatchFn: () => void;
```

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-8)

`void`

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-24)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1257](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1257)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [WatchEventKind](https://v2.tauri.app/reference/javascript/fs/#watcheventkind)

```ts
type WatchEventKind:  | "any"  | object  | object  | object  | object  | "other";
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-25)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1198](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1198)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [WatchEventKindAccess](https://v2.tauri.app/reference/javascript/fs/#watcheventkindaccess)

```ts
type WatchEventKindAccess: object | object | object | object;
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-26)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1209](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1209)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [WatchEventKindCreate](https://v2.tauri.app/reference/javascript/fs/#watcheventkindcreate)

```ts
type WatchEventKindCreate: object | object | object | object;
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-27)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1218](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1218)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [WatchEventKindModify](https://v2.tauri.app/reference/javascript/fs/#watcheventkindmodify)

```ts
type WatchEventKindModify:  | object  | object  | object  | object  | object;
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-28)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1227](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1227)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [WatchEventKindRemove](https://v2.tauri.app/reference/javascript/fs/#watcheventkindremove)

```ts
type WatchEventKindRemove: object | object | object | object;
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-29)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1247](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1247)

## [Functions](https://v2.tauri.app/reference/javascript/fs/#functions)

[](https://v2.tauri.app/reference/javascript/fs/)

### [copyFile()](https://v2.tauri.app/reference/javascript/fs/#copyfile)

```ts
function copyFile(   fromPath,   toPath,options?): Promise<void>
```

Copies the contents and permissions of one file to another specified path, by default creating a new file if needed, else overwriting.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-5)

| Parameter | Type |
| --- | --- |
| `fromPath` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `toPath` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`CopyFileOptions`](https://v2.tauri.app/reference/javascript/fs/#copyfileoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-9)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-5)

```typescript
import { copyFile, BaseDirectory } from '@tauri-apps/plugin-fs';await copyFile('app.conf', 'app.conf.bk', { fromPathBaseDir: BaseDirectory.AppConfig, toPathBaseDir: BaseDirectory.AppConfig });
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-30)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L601](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L601)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [create()](https://v2.tauri.app/reference/javascript/fs/#create)

```ts
function create(path, options?): Promise<FileHandle>
```

Creates a file if none exists or truncates an existing file and resolves to
an instance of[`FileHandle`](https://v2.tauri.app/reference/javascript/fs/#filehandle).

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-6)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`CreateOptions`](https://v2.tauri.app/reference/javascript/fs/#createoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-10)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`FileHandle`](https://v2.tauri.app/reference/javascript/fs/#filehandle)>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-6)

```typescript
import { create, BaseDirectory } from "@tauri-apps/plugin-fs"const file = await create("foo/bar.txt", { baseDir: BaseDirectory.AppConfig });await file.write(new TextEncoder().encode("Hello world"));await file.close();
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-31)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L480](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L480)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [exists()](https://v2.tauri.app/reference/javascript/fs/#exists)

```ts
function exists(path, options?): Promise<boolean>
```

Check if a path exists.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-7)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`ExistsOptions`](https://v2.tauri.app/reference/javascript/fs/#existsoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-11)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-7)

```typescript
import { exists, BaseDirectory } from '@tauri-apps/plugin-fs';// Check if the `$APPDATA/avatar.png` file existsawait exists('avatar.png', { baseDir: BaseDirectory.AppData });
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-32)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1154](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1154)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [lstat()](https://v2.tauri.app/reference/javascript/fs/#lstat)

```ts
function lstat(path, options?): Promise<FileInfo>
```

Resolves to a[`FileInfo`](https://v2.tauri.app/reference/javascript/fs/#fileinfo)for the specified`path`. If`path`is a
symlink, information for the symlink will be returned instead of what it
points to.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-8)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`StatOptions`](https://v2.tauri.app/reference/javascript/fs/#statoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-12)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`FileInfo`](https://v2.tauri.app/reference/javascript/fs/#fileinfo)>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-8)

```typescript
import { lstat, BaseDirectory } from '@tauri-apps/plugin-fs';const fileInfo = await lstat("hello.txt", { baseDir: BaseDirectory.AppLocalData });console.log(fileInfo.isFile); // true
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-33)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L982](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L982)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [mkdir()](https://v2.tauri.app/reference/javascript/fs/#mkdir)

```ts
function mkdir(path, options?): Promise<void>
```

Creates a new directory with the specified path.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-9)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`MkdirOptions`](https://v2.tauri.app/reference/javascript/fs/#mkdiroptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-13)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-9)

```typescript
import { mkdir, BaseDirectory } from '@tauri-apps/plugin-fs';await mkdir('users', { baseDir: BaseDirectory.AppLocalData });
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-34)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L644](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L644)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [open()](https://v2.tauri.app/reference/javascript/fs/#open)

```ts
function open(path, options?): Promise<FileHandle>
```

Open a file and resolve to an instance of[`FileHandle`](https://v2.tauri.app/reference/javascript/fs/#filehandle). The
file does not need to previously exist if using the`create`or`createNew`open options. It is the callers responsibility to close the file when finished
with it.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-10)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`OpenOptions`](https://v2.tauri.app/reference/javascript/fs/#openoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-14)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`FileHandle`](https://v2.tauri.app/reference/javascript/fs/#filehandle)>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-10)

```typescript
import { open, BaseDirectory } from "@tauri-apps/plugin-fs"const file = await open("foo/bar.txt", { read: true, write: true, baseDir: BaseDirectory.AppLocalData });// Do work with fileawait file.close();
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-35)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L565](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L565)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [readDir()](https://v2.tauri.app/reference/javascript/fs/#readdir)

```ts
function readDir(path, options?): Promise<DirEntry[]>
```

Reads the directory given by path and returns an array of`DirEntry`.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-11)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`ReadDirOptions`](https://v2.tauri.app/reference/javascript/fs/#readdiroptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-15)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`DirEntry`](https://v2.tauri.app/reference/javascript/fs/#direntry)[]>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-11)

```typescript
import { readDir, BaseDirectory } from '@tauri-apps/plugin-fs';import { join } from '@tauri-apps/api/path';const dir = "users"const entries = await readDir('users', { baseDir: BaseDirectory.AppLocalData });processEntriesRecursively(dir, entries);async function processEntriesRecursively(parent, entries) {  for (const entry of entries) {    console.log(`Entry: ${entry.name}`);    if (entry.isDirectory) {       const dir = await join(parent, entry.name);      processEntriesRecursively(dir, await readDir(dir, { baseDir: BaseDirectory.AppLocalData }))    }  }}
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-36)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L706](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L706)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [readFile()](https://v2.tauri.app/reference/javascript/fs/#readfile)

```ts
function readFile(path, options?): Promise<Uint8Array>
```

Reads and resolves to the entire contents of a file as an array of bytes.
TextDecoder can be used to transform the bytes to string if required.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-12)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`ReadFileOptions`](https://v2.tauri.app/reference/javascript/fs/#readfileoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-16)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-12)

```typescript
import { readFile, BaseDirectory } from '@tauri-apps/plugin-fs';const contents = await readFile('avatar.png', { baseDir: BaseDirectory.Resource });
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-37)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L739](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L739)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [readTextFile()](https://v2.tauri.app/reference/javascript/fs/#readtextfile)

```ts
function readTextFile(path, options?): Promise<string>
```

Reads and returns the entire contents of a file as UTF-8 string.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-13)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`ReadFileOptions`](https://v2.tauri.app/reference/javascript/fs/#readfileoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-17)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-13)

```typescript
import { readTextFile, BaseDirectory } from '@tauri-apps/plugin-fs';const contents = await readTextFile('app.conf', { baseDir: BaseDirectory.AppConfig });
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-38)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L765](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L765)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [readTextFileLines()](https://v2.tauri.app/reference/javascript/fs/#readtextfilelines)

```ts
function readTextFileLines(path, options?): Promise<AsyncIterableIterator<string>>
```

Returns an async AsyncIterableIterator over the lines of a file as UTF-8 string.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-14)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`ReadFileOptions`](https://v2.tauri.app/reference/javascript/fs/#readfileoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-18)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`AsyncIterableIterator`<`string`>>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-14)

```typescript
import { readTextFileLines, BaseDirectory } from '@tauri-apps/plugin-fs';const lines = await readTextFileLines('app.conf', { baseDir: BaseDirectory.AppConfig });for await (const line of lines) {  console.log(line);}
```

You could also call AsyncIterableIterator.next to advance the
iterator so you can lazily read the next line whenever you want.

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-39)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L798](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L798)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [remove()](https://v2.tauri.app/reference/javascript/fs/#remove)

```ts
function remove(path, options?): Promise<void>
```

Removes the named file or directory.
If the directory is not empty and the`recursive`option isn’t set to true, the promise will be rejected.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-15)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`RemoveOptions`](https://v2.tauri.app/reference/javascript/fs/#removeoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-19)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-15)

```typescript
import { remove, BaseDirectory } from '@tauri-apps/plugin-fs';await remove('users/file.txt', { baseDir: BaseDirectory.AppLocalData });await remove('users', { baseDir: BaseDirectory.AppLocalData });
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-40)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L877](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L877)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [rename()](https://v2.tauri.app/reference/javascript/fs/#rename)

```ts
function rename(   oldPath,   newPath,options?): Promise<void>
```

Renames (moves) oldpath to newpath. Paths may be files or directories.
If newpath already exists and is not a directory, rename() replaces it.
OS-specific restrictions may apply when oldpath and newpath are in different directories.

On Unix, this operation does not follow symlinks at either path.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-16)

| Parameter | Type |
| --- | --- |
| `oldPath` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `newPath` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`RenameOptions`](https://v2.tauri.app/reference/javascript/fs/#renameoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-20)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-16)

```typescript
import { rename, BaseDirectory } from '@tauri-apps/plugin-fs';await rename('avatar.png', 'deleted.png', { oldPathBaseDir: BaseDirectory.App, newPathBaseDir: BaseDirectory.AppLocalData });
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-41)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L916](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L916)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [size()](https://v2.tauri.app/reference/javascript/fs/#size)

```ts
function size(path): Promise<number>
```

Get the size of a file or directory. For files, the`stat`functions can be used as well.

If`path`is a directory, this function will recursively iterate over every file and every directory inside of`path`and therefore will be very time consuming if used on larger directories.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-17)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-21)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`number`>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-17)

```typescript
import { size, BaseDirectory } from '@tauri-apps/plugin-fs';// Get the size of the `$APPDATA/tauri` directory.const dirSize = await size('tauri', { baseDir: BaseDirectory.AppData });console.log(dirSize); // 1024
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-42)

2.1.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1339](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1339)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [stat()](https://v2.tauri.app/reference/javascript/fs/#stat-1)

```ts
function stat(path, options?): Promise<FileInfo>
```

Resolves to a[`FileInfo`](https://v2.tauri.app/reference/javascript/fs/#fileinfo)for the specified`path`. Will always
follow symlinks but will reject if the symlink points to a path outside of the scope.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-18)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `options`? | [`StatOptions`](https://v2.tauri.app/reference/javascript/fs/#statoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-22)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`FileInfo`](https://v2.tauri.app/reference/javascript/fs/#fileinfo)>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-18)

```typescript
import { stat, BaseDirectory } from '@tauri-apps/plugin-fs';const fileInfo = await stat("hello.txt", { baseDir: BaseDirectory.AppLocalData });console.log(fileInfo.isFile); // true
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-43)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L956](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L956)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [truncate()](https://v2.tauri.app/reference/javascript/fs/#truncate-1)

```ts
function truncate(   path,   len?,options?): Promise<void>
```

Truncates or extends the specified file, to reach the specified`len`.
If`len`is`0`or not specified, then the entire file contents are truncated.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-19)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `len`? | `number` |
| `options`? | [`TruncateOptions`](https://v2.tauri.app/reference/javascript/fs/#truncateoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-23)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-19)

```typescript
import { truncate, readTextFile, writeTextFile, BaseDirectory } from '@tauri-apps/plugin-fs';// truncate the entire fileawait truncate("my_file.txt", 0, { baseDir: BaseDirectory.AppLocalData });
// truncate part of the fileconst filePath = "file.txt";await writeTextFile(filePath, "Hello World", { baseDir: BaseDirectory.AppLocalData });await truncate(filePath, 7, { baseDir: BaseDirectory.AppLocalData });const data = await readTextFile(filePath, { baseDir: BaseDirectory.AppLocalData });console.log(data);  // "Hello W"
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-44)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1022](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1022)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [watch()](https://v2.tauri.app/reference/javascript/fs/#watch)

```ts
function watch(   paths,   cb,options?): Promise<UnwatchFn>
```

Watch changes (after a delay) on files or directories.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-20)

| Parameter | Type |
| --- | --- |
| `paths` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL)|`string`[] |[`URL`](https://developer.mozilla.org/docs/Web/API/URL)[] |
| `cb` | (`event`) =>`void` |
| `options`? | [`DebouncedWatchOptions`](https://v2.tauri.app/reference/javascript/fs/#debouncedwatchoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-24)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnwatchFn`](https://v2.tauri.app/reference/javascript/fs/#unwatchfn)>

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-45)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1296](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1296)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [watchImmediate()](https://v2.tauri.app/reference/javascript/fs/#watchimmediate)

```ts
function watchImmediate(   paths,   cb,options?): Promise<UnwatchFn>
```

Watch changes on files or directories.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-21)

| Parameter | Type |
| --- | --- |
| `paths` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL)|`string`[] |[`URL`](https://developer.mozilla.org/docs/Web/API/URL)[] |
| `cb` | (`event`) =>`void` |
| `options`? | [`WatchOptions`](https://v2.tauri.app/reference/javascript/fs/#watchoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-25)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnwatchFn`](https://v2.tauri.app/reference/javascript/fs/#unwatchfn)>

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-46)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1313](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1313)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [writeFile()](https://v2.tauri.app/reference/javascript/fs/#writefile)

```ts
function writeFile(   path,   data,options?): Promise<void>
```

Write`data`to the given`path`, by default creating a new file if needed, else overwriting.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-22)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `data` | [`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|[`ReadableStream`](https://developer.mozilla.org/docs/Web/API/ReadableStream)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)> |
| `options`? | [`WriteFileOptions`](https://v2.tauri.app/reference/javascript/fs/#writefileoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-26)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-20)

```typescript
import { writeFile, BaseDirectory } from '@tauri-apps/plugin-fs';
let encoder = new TextEncoder();let data = encoder.encode("Hello World");await writeFile('file.txt', data, { baseDir: BaseDirectory.AppLocalData });
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-47)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1067](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1067)

---

[](https://v2.tauri.app/reference/javascript/fs/)

### [writeTextFile()](https://v2.tauri.app/reference/javascript/fs/#writetextfile)

```ts
function writeTextFile(   path,   data,options?): Promise<void>
```

Writes UTF-8 string`data`to the given`path`, by default creating a new file if needed, else overwriting.

#### [Parameters](https://v2.tauri.app/reference/javascript/fs/#parameters-23)

| Parameter | Type |
| --- | --- |
| `path` | `string`|[`URL`](https://developer.mozilla.org/docs/Web/API/URL) |
| `data` | `string` |
| `options`? | [`WriteFileOptions`](https://v2.tauri.app/reference/javascript/fs/#writefileoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/fs/#returns-27)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/fs/#example-21)

```typescript
import { writeTextFile, BaseDirectory } from '@tauri-apps/plugin-fs';
await writeTextFile('file.txt', "Hello world", { baseDir: BaseDirectory.AppLocalData });
```

#### [Since](https://v2.tauri.app/reference/javascript/fs/#since-48)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1116](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/guest-js/index.ts#L1116)