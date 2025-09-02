# https://v2.tauri.app/reference/javascript/dialog/

# @tauri-apps/plugin-dialog

## [Interfaces](https://v2.tauri.app/reference/javascript/dialog/#interfaces)

[](https://v2.tauri.app/reference/javascript/dialog/)

### [ConfirmDialogOptions](https://v2.tauri.app/reference/javascript/dialog/#confirmdialogoptions)

#### [Properties](https://v2.tauri.app/reference/javascript/dialog/#properties)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/dialog/)`cancelLabel?` | `string` | The label of the cancel button. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L100](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L100) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`kind?` | `"info"`|`"warning"`|`"error"` | The kind of the dialog. Defaults to`info`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L96](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L96) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`okLabel?` | `string` | The label of the confirm button. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L98](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L98) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`title?` | `string` | The title of the dialog. Defaults to the app name. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L94](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L94) |

---

[](https://v2.tauri.app/reference/javascript/dialog/)

### [DialogFilter](https://v2.tauri.app/reference/javascript/dialog/#dialogfilter)

Extension filters for the file dialog.

#### [Since](https://v2.tauri.app/reference/javascript/dialog/#since)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/dialog/#properties-1)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/dialog/)`extensions` | `string`[] | Extensions to filter, without a`.`prefix.Example`extensions: ['svg', 'png']` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L22](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L22) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`name` | `string` | Filter name. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L14](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L14) |

---

[](https://v2.tauri.app/reference/javascript/dialog/)

### [MessageDialogOptions](https://v2.tauri.app/reference/javascript/dialog/#messagedialogoptions)

#### [Since](https://v2.tauri.app/reference/javascript/dialog/#since-1)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/dialog/#properties-2)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/dialog/)`kind?` | `"info"`|`"warning"`|`"error"` | The kind of the dialog. Defaults to`info`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L87](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L87) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`okLabel?` | `string` | The label of the confirm button. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L89](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L89) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`title?` | `string` | The title of the dialog. Defaults to the app name. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L85](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L85) |

---

[](https://v2.tauri.app/reference/javascript/dialog/)

### [OpenDialogOptions](https://v2.tauri.app/reference/javascript/dialog/#opendialogoptions)

Options for the open dialog.

#### [Since](https://v2.tauri.app/reference/javascript/dialog/#since-2)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/dialog/#properties-3)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/dialog/)`canCreateDirectories?` | `boolean` | Whether to allow creating directories in the dialog. Enabled by default.macOS Only | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L54](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L54) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`defaultPath?` | `string` | Initial directory or file path. If it’s a directory path, the dialog interface will change to that folder. If it’s not an existing directory, the file name will be set to the dialog’s file name input and the dialog will be set to the parent folder. On mobile the file name is always used on the dialog’s file name input. If not provided, Android uses`(invalid).txt`as default file name. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L43](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L43) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`directory?` | `boolean` | Whether the dialog is a directory selection or not. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L47](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L47) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`filters?` | [`DialogFilter`](https://v2.tauri.app/reference/javascript/dialog/#dialogfilter)[] | The filters of the dialog. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L34](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L34) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`multiple?` | `boolean` | Whether the dialog allows multiple selection or not. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L45](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L45) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`recursive?` | `boolean` | If`directory`is true, indicates that it will be read recursively later. Defines whether subdirectories will be allowed on the scope or not. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L52](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L52) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`title?` | `string` | The title of the dialog window (desktop only). | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L32](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L32) |

---

[](https://v2.tauri.app/reference/javascript/dialog/)

### [SaveDialogOptions](https://v2.tauri.app/reference/javascript/dialog/#savedialogoptions)

Options for the save dialog.

#### [Since](https://v2.tauri.app/reference/javascript/dialog/#since-3)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/dialog/#properties-4)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/dialog/)`canCreateDirectories?` | `boolean` | Whether to allow creating directories in the dialog. Enabled by default.macOS Only | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L77](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L77) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`defaultPath?` | `string` | Initial directory or file path. If it’s a directory path, the dialog interface will change to that folder. If it’s not an existing directory, the file name will be set to the dialog’s file name input and the dialog will be set to the parent folder. On mobile the file name is always used on the dialog’s file name input. If not provided, Android uses`(invalid).txt`as default file name. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L75](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L75) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`filters?` | [`DialogFilter`](https://v2.tauri.app/reference/javascript/dialog/#dialogfilter)[] | The filters of the dialog. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L66](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L66) |
| [](https://v2.tauri.app/reference/javascript/dialog/)`title?` | `string` | The title of the dialog window (desktop only). | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L64](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L64) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/dialog/#type-aliases)

[](https://v2.tauri.app/reference/javascript/dialog/)

### [OpenDialogReturn<T>](https://v2.tauri.app/reference/javascript/dialog/#opendialogreturnt)

```ts
type OpenDialogReturn<T>: T["directory"] extends true ? T["multiple"] extends true ? string[] | null : string | null : T["multiple"] extends true ? string[] | null : string | null;
```

#### [Type Parameters](https://v2.tauri.app/reference/javascript/dialog/#type-parameters)

| Type Parameter |
| --- |
| `T`extends[`OpenDialogOptions`](https://v2.tauri.app/reference/javascript/dialog/#opendialogoptions) |

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L103](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L103)

## [Functions](https://v2.tauri.app/reference/javascript/dialog/#functions)

[](https://v2.tauri.app/reference/javascript/dialog/)

### [ask()](https://v2.tauri.app/reference/javascript/dialog/#ask)

```ts
function ask(message, options?): Promise<boolean>
```

Shows a question dialog with`Yes`and`No`buttons.

#### [Parameters](https://v2.tauri.app/reference/javascript/dialog/#parameters)

| Parameter | Type | Description |
| --- | --- | --- |
| `message` | `string` | The message to show. |
| `options`? | `string`|[`ConfirmDialogOptions`](https://v2.tauri.app/reference/javascript/dialog/#confirmdialogoptions) | The dialog’s options. If a string, it represents the dialog title. |

#### [Returns](https://v2.tauri.app/reference/javascript/dialog/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

A promise resolving to a boolean indicating whether`Yes`was clicked or not.

#### [Example](https://v2.tauri.app/reference/javascript/dialog/#example)

```typescript
import { ask } from '@tauri-apps/plugin-dialog';const yes = await ask('Are you sure?', 'Tauri');const yes2 = await ask('This action cannot be reverted. Are you sure?', { title: 'Tauri', kind: 'warning' });
```

#### [Since](https://v2.tauri.app/reference/javascript/dialog/#since-4)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L251](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L251)

---

[](https://v2.tauri.app/reference/javascript/dialog/)

### [confirm()](https://v2.tauri.app/reference/javascript/dialog/#confirm)

```ts
function confirm(message, options?): Promise<boolean>
```

Shows a question dialog with`Ok`and`Cancel`buttons.

#### [Parameters](https://v2.tauri.app/reference/javascript/dialog/#parameters-1)

| Parameter | Type | Description |
| --- | --- | --- |
| `message` | `string` | The message to show. |
| `options`? | `string`|[`ConfirmDialogOptions`](https://v2.tauri.app/reference/javascript/dialog/#confirmdialogoptions) | The dialog’s options. If a string, it represents the dialog title. |

#### [Returns](https://v2.tauri.app/reference/javascript/dialog/#returns-1)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

A promise resolving to a boolean indicating whether`Ok`was clicked or not.

#### [Example](https://v2.tauri.app/reference/javascript/dialog/#example-1)

```typescript
import { confirm } from '@tauri-apps/plugin-dialog';const confirmed = await confirm('Are you sure?', 'Tauri');const confirmed2 = await confirm('This action cannot be reverted. Are you sure?', { title: 'Tauri', kind: 'warning' });
```

#### [Since](https://v2.tauri.app/reference/javascript/dialog/#since-5)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L281](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L281)

---

[](https://v2.tauri.app/reference/javascript/dialog/)

### [message()](https://v2.tauri.app/reference/javascript/dialog/#message)

```ts
function message(message, options?): Promise<void>
```

Shows a message dialog with an`Ok`button.

#### [Parameters](https://v2.tauri.app/reference/javascript/dialog/#parameters-2)

| Parameter | Type | Description |
| --- | --- | --- |
| `message` | `string` | The message to show. |
| `options`? | `string`|[`MessageDialogOptions`](https://v2.tauri.app/reference/javascript/dialog/#messagedialogoptions) | The dialog’s options. If a string, it represents the dialog title. |

#### [Returns](https://v2.tauri.app/reference/javascript/dialog/#returns-2)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/dialog/#example-2)

```typescript
import { message } from '@tauri-apps/plugin-dialog';await message('Tauri is awesome', 'Tauri');await message('File not found', { title: 'Tauri', kind: 'error' });
```

#### [Since](https://v2.tauri.app/reference/javascript/dialog/#since-6)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L222](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L222)

---

[](https://v2.tauri.app/reference/javascript/dialog/)

### [open()](https://v2.tauri.app/reference/javascript/dialog/#open)

```ts
function open<T>(options): Promise<OpenDialogReturn<T>>
```

Open a file/directory selection dialog.

The selected paths are added to the filesystem and asset protocol scopes.
When security is more important than the easy of use of this API,
prefer writing a dedicated command instead.

Note that the scope change is not persisted, so the values are cleared when the application is restarted.
You can save it to the filesystem using[tauri-plugin-persisted-scope](https://github.com/tauri-apps/tauri-plugin-persisted-scope).

#### [Type Parameters](https://v2.tauri.app/reference/javascript/dialog/#type-parameters-1)

| Type Parameter |
| --- |
| `T`extends[`OpenDialogOptions`](https://v2.tauri.app/reference/javascript/dialog/#opendialogoptions) |

#### [Parameters](https://v2.tauri.app/reference/javascript/dialog/#parameters-3)

| Parameter | Type |
| --- | --- |
| `options` | `T` |

#### [Returns](https://v2.tauri.app/reference/javascript/dialog/#returns-3)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`OpenDialogReturn`](https://v2.tauri.app/reference/javascript/dialog/#opendialogreturnt)<`T`>>

A promise resolving to the selected path(s)

#### [Examples](https://v2.tauri.app/reference/javascript/dialog/#examples)

```typescript
import { open } from '@tauri-apps/plugin-dialog';// Open a selection dialog for image filesconst selected = await open({  multiple: true,  filters: [{    name: 'Image',    extensions: ['png', 'jpeg']  }]});if (Array.isArray(selected)) {  // user selected multiple files} else if (selected === null) {  // user cancelled the selection} else {  // user selected a single file}
```

```typescript
import { open } from '@tauri-apps/plugin-dialog';import { appDir } from '@tauri-apps/api/path';// Open a selection dialog for directoriesconst selected = await open({  directory: true,  multiple: true,  defaultPath: await appDir(),});if (Array.isArray(selected)) {  // user selected multiple directories} else if (selected === null) {  // user cancelled the selection} else {  // user selected a single directory}
```

#### [Since](https://v2.tauri.app/reference/javascript/dialog/#since-7)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L163](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L163)

---

[](https://v2.tauri.app/reference/javascript/dialog/)

### [save()](https://v2.tauri.app/reference/javascript/dialog/#save)

```ts
function save(options): Promise<string | null>
```

Open a file/directory save dialog.

The selected path is added to the filesystem and asset protocol scopes.
When security is more important than the easy of use of this API,
prefer writing a dedicated command instead.

Note that the scope change is not persisted, so the values are cleared when the application is restarted.
You can save it to the filesystem using[tauri-plugin-persisted-scope](https://github.com/tauri-apps/tauri-plugin-persisted-scope).

#### [Parameters](https://v2.tauri.app/reference/javascript/dialog/#parameters-4)

| Parameter | Type |
| --- | --- |
| `options` | [`SaveDialogOptions`](https://v2.tauri.app/reference/javascript/dialog/#savedialogoptions) |

#### [Returns](https://v2.tauri.app/reference/javascript/dialog/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`|`null`>

A promise resolving to the selected path.

#### [Example](https://v2.tauri.app/reference/javascript/dialog/#example-3)

```typescript
import { save } from '@tauri-apps/plugin-dialog';const filePath = await save({  filters: [{    name: 'Image',    extensions: ['png', 'jpeg']  }]});
```

#### [Since](https://v2.tauri.app/reference/javascript/dialog/#since-8)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L197](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/dialog/guest-js/index.ts#L197)