# https://v2.tauri.app/reference/javascript/api/namespacetray/

# tray

## [Classes](https://v2.tauri.app/reference/javascript/api/namespacetray/#classes)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

### [TrayIcon](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayicon)

Tray icon class and associated methods. This type constructor is private,
instead, you should use the static method[`TrayIcon.new`](https://v2.tauri.app/reference/javascript/api/namespacetray/#new).

#### [Warning](https://v2.tauri.app/reference/javascript/api/namespacetray/#warning)

Unlike Rust, javascript does not have any way to run cleanup code
when an object is being removed by garbage collection, but this tray icon
will be cleaned up when the tauri app exists, however if you want to cleanup
this object early, you need to call[`TrayIcon.close`](https://v2.tauri.app/reference/javascript/api/namespacecore/#close).

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacetray/#example)

```ts
import { TrayIcon } from '@tauri-apps/api/tray';const tray = await TrayIcon.new({ tooltip: 'awesome tray tooltip' });tray.set_tooltip('new tooltip');
```

#### [Extends](https://v2.tauri.app/reference/javascript/api/namespacetray/#extends)

* [`Resource`](https://v2.tauri.app/reference/javascript/api/namespacecore/#resource)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacetray/#properties)

| Property | Modifier | Type | Description | Defined in |
| --- | --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`id` | `public` | `string` | The id associated with this tray icon. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L160](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L160) |

#### [Accessors](https://v2.tauri.app/reference/javascript/api/namespacetray/#accessors)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [rid](https://v2.tauri.app/reference/javascript/api/namespacetray/#rid)

```ts
get rid(): number
```

`number`

[`Resource`](https://v2.tauri.app/reference/javascript/api/namespacecore/#resource).[`rid`](https://v2.tauri.app/reference/javascript/api/namespacecore/#rid)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L309](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L309)

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacetray/#methods)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [close()](https://v2.tauri.app/reference/javascript/api/namespacetray/#close)

```ts
close(): Promise<void>
```

Destroys and cleans up this resource from memory.You should not call any method on this object anymore and should drop any reference to it.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

[`Resource`](https://v2.tauri.app/reference/javascript/api/namespacecore/#resource).[`close`](https://v2.tauri.app/reference/javascript/api/namespacecore/#close)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L321](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/core.ts#L321)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [setIcon()](https://v2.tauri.app/reference/javascript/api/namespacetray/#seticon)

```ts
setIcon(icon): Promise<void>
```

Sets a new tray icon. If`null`is provided, it will remove the icon.

Note that you may need the`image-ico`or`image-png`Cargo features to use this API.
To enable it, change your Cargo.toml file:

```toml
[dependencies]tauri = { version = "...", features = ["...", "image-png"] }
```

| Parameter | Type |
| --- | --- |
| `icon` | |`null`|`string`|[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|`number`[] |[`ArrayBuffer`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)|[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L224](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L224)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [setIconAsTemplate()](https://v2.tauri.app/reference/javascript/api/namespacetray/#seticonastemplate)

```ts
setIconAsTemplate(asTemplate): Promise<void>
```

Sets the current icon as a[template](https://developer.apple.com/documentation/appkit/nsimage/1520017-template?language=objc).macOS only

| Parameter | Type |
| --- | --- |
| `asTemplate` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L292](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L292)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [setMenu()](https://v2.tauri.app/reference/javascript/api/namespacetray/#setmenu)

```ts
setMenu(menu): Promise<void>
```

Sets a new tray menu.

Platform-specific:

* Linux: once a menu is set it cannot be removed so`null`has no effect

| Parameter | Type |
| --- | --- |
| `menu` | `null`|[`Submenu`](https://v2.tauri.app/reference/javascript/api/namespacemenu/#submenu)|[`Menu`](https://v2.tauri.app/reference/javascript/api/namespacemenu/#menu) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L241](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L241)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [setMenuOnLeftClick()](https://v2.tauri.app/reference/javascript/api/namespacetray/#setmenuonleftclick)

```ts
setMenuOnLeftClick(onLeft): Promise<void>
```

Disable or enable showing the tray menu on left click.

Platform-specific:

* Linux: Unsupported.

| Parameter | Type |
| --- | --- |
| `onLeft` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

use[`TrayIcon.setShowMenuOnLeftClick`](https://v2.tauri.app/reference/javascript/api/namespacetray/#setshowmenuonleftclick)instead.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L308](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L308)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [setShowMenuOnLeftClick()](https://v2.tauri.app/reference/javascript/api/namespacetray/#setshowmenuonleftclick)

```ts
setShowMenuOnLeftClick(onLeft): Promise<void>
```

Disable or enable showing the tray menu on left click.

Platform-specific:

* Linux: Unsupported.

| Parameter | Type |
| --- | --- |
| `onLeft` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

2.2.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L324](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L324)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [setTempDirPath()](https://v2.tauri.app/reference/javascript/api/namespacetray/#settempdirpath)

```ts
setTempDirPath(path): Promise<void>
```

Sets the tray icon temp dir path.Linux only.

On Linux, we need to write the icon to the disk and usually it will
be`$XDG_RUNTIME_DIR/tray-icon`or`$TEMP/tray-icon`.

| Parameter | Type |
| --- | --- |
| `path` | `null`|`string` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L287](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L287)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [setTitle()](https://v2.tauri.app/reference/javascript/api/namespacetray/#settitle)

```ts
setTitle(title): Promise<void>
```

Sets the tooltip for this tray icon.

Platform-specific:

* Linux:The title will not be shown unless there is an icon
as well.  The title is useful for numerical and other frequently
updated information.  In general, it shouldn’t be shown unless a
user requests it as it can take up a significant amount of space
on the user’s panel.  This may not be shown in all visualizations.
* Windows:Unsupported

| Parameter | Type |
| --- | --- |
| `title` | `null`|`string` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L272](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L272)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [setTooltip()](https://v2.tauri.app/reference/javascript/api/namespacetray/#settooltip)

```ts
setTooltip(tooltip): Promise<void>
```

Sets the tooltip for this tray icon.

Platform-specific:

* Linux:Unsupported

| Parameter | Type |
| --- | --- |
| `tooltip` | `null`|`string` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L256](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L256)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [setVisible()](https://v2.tauri.app/reference/javascript/api/namespacetray/#setvisible)

```ts
setVisible(visible): Promise<void>
```

Show or hide this tray icon.

| Parameter | Type |
| --- | --- |
| `visible` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L277](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L277)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [getById()](https://v2.tauri.app/reference/javascript/api/namespacetray/#getbyid)

```ts
static getById(id): Promise<null | TrayIcon>
```

Gets a tray icon using the provided id.

| Parameter | Type |
| --- | --- |
| `id` | `string` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|[`TrayIcon`](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayicon)>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L168](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L168)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [new()](https://v2.tauri.app/reference/javascript/api/namespacetray/#new)

```ts
static new(options?): Promise<TrayIcon>
```

Creates a new[`TrayIcon`](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayicon)

Platform-specific:

* Linux:Sometimes the icon won’t be visible unless a menu is set.
Setting an empty[`Menu`](https://v2.tauri.app/reference/javascript/api/namespacemenu/#menu)is enough.

| Parameter | Type |
| --- | --- |
| `options`? | [`TrayIconOptions`](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayiconoptions) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`TrayIcon`](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayicon)>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L192](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L192)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

##### [removeById()](https://v2.tauri.app/reference/javascript/api/namespacetray/#removebyid)

```ts
static removeById(id): Promise<void>
```

Removes a tray icon using the provided id from tauri’s internal state.

Note that this may cause the tray icon to disappear
if it wasn’t cloned somewhere else or referenced by JS.

| Parameter | Type |
| --- | --- |
| `id` | `string` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L180](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L180)

## [Interfaces](https://v2.tauri.app/reference/javascript/api/namespacetray/#interfaces)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

### [TrayIconOptions](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayiconoptions)

[`TrayIcon`](https://v2.tauri.app/reference/javascript/api/namespacetray/#new)creation options

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacetray/#properties-1)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`action?` | (`event`:[`TrayIconEvent`](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayiconevent)) =>`void` | A handler for an event on the tray icon. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L137](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L137) |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`icon?` | |`string`|[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|`number`[] |[`ArrayBuffer`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)|[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image) | The tray icon which could be icon bytes or path to the icon file. Note that you may need the`image-ico`or`image-png`Cargo features to use this API. To enable it, change your Cargo.toml file:`[dependencies] tauri = { version = "...", features = ["...", "image-png"] }` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L89](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L89) |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`iconAsTemplate?` | `boolean` | Use the icon as a[template](https://developer.apple.com/documentation/appkit/nsimage/1520017-template?language=objc).macOS only. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L115](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L115) |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`id?` | `string` | The tray icon id. If undefined, a random one will be assigned | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L76](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L76) |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`menu?` | [`Submenu`](https://v2.tauri.app/reference/javascript/api/namespacemenu/#submenu)|[`Menu`](https://v2.tauri.app/reference/javascript/api/namespacemenu/#menu) | The tray icon menu | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L78](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L78) |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`menuOnLeftClick?` | `boolean` | Whether to show the tray menu on left click or not, default is`true`. Platform-specific: -Linux: Unsupported.Deprecateduse[`TrayIconOptions.showMenuOnLeftClick`](https://v2.tauri.app/reference/javascript/api/namespacetray/#showmenuonleftclick)instead. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L125](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L125) |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`showMenuOnLeftClick?` | `boolean` | Whether to show the tray menu on left click or not, default is`true`. Platform-specific: -Linux: Unsupported.Since2.2.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L135](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L135) |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`tempDirPath?` | `string` | The tray icon temp dir path.Linux only. On Linux, we need to write the icon to the disk and usually it will be`$XDG_RUNTIME_DIR/tray-icon`or`$TEMP/tray-icon`. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L111](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L111) |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`title?` | `string` | The tray title Platform-specific -Linux:The title will not be shown unless there is an icon as well. The title is useful for numerical and other frequently updated information. In general, it shouldn’t be shown unless a user requests it as it can take up a significant amount of space on the user’s panel. This may not be shown in all visualizations. -Windows:Unsupported. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L104](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L104) |
| [](https://v2.tauri.app/reference/javascript/api/namespacetray/)`tooltip?` | `string` | The tray icon tooltip | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L91](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L91) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/api/namespacetray/#type-aliases)

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

### [MouseButton](https://v2.tauri.app/reference/javascript/api/namespacetray/#mousebutton)

```ts
type MouseButton: "Left" | "Right" | "Middle";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L11](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L11)

---

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

### [MouseButtonState](https://v2.tauri.app/reference/javascript/api/namespacetray/#mousebuttonstate)

```ts
type MouseButtonState: "Up" | "Down";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L10](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L10)

---

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

### [TrayIconClickEvent](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayiconclickevent)

```ts
type TrayIconClickEvent: object;
```

#### [Type declaration](https://v2.tauri.app/reference/javascript/api/namespacetray/#type-declaration)

| Name | Type | Description | Defined in |
| --- | --- | --- | --- |
| `button` | [`MouseButton`](https://v2.tauri.app/reference/javascript/api/namespacetray/#mousebutton) | Mouse button that triggered this event. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L35](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L35) |
| `buttonState` | [`MouseButtonState`](https://v2.tauri.app/reference/javascript/api/namespacetray/#mousebuttonstate) | Mouse button state when this event was triggered. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L37](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L37) |

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L33](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L33)

---

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

### [TrayIconEvent](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayiconevent)

```ts
type TrayIconEvent:  | TrayIconEventBase<"Click"> & TrayIconClickEvent  | TrayIconEventBase<"DoubleClick"> & Omit<TrayIconClickEvent, "buttonState">  | TrayIconEventBase<"Enter">  | TrayIconEventBase<"Move">| TrayIconEventBase<"Leave">;
```

Describes a tray icon event.

Platform-specific:

* Linux: Unsupported. The event is not emitted even though the icon is shown,
the icon will still show a context menu on right click.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L48](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L48)

---

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

### [TrayIconEventBase<T>](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayiconeventbaset)

```ts
type TrayIconEventBase<T>: object;
```

#### [Type Parameters](https://v2.tauri.app/reference/javascript/api/namespacetray/#type-parameters)

| Type Parameter |
| --- |
| `T`extends[`TrayIconEventType`](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayiconeventtype) |

#### [Type declaration](https://v2.tauri.app/reference/javascript/api/namespacetray/#type-declaration-1)

| Name | Type | Description | Defined in |
| --- | --- | --- | --- |
| `id` | `string` | Id of the tray icon which triggered this event. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L23](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L23) |
| `position` | [`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition) | Physical position of the click the triggered this event. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L25](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L25) |
| `rect` | `object` | Position and size of the tray icon. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L27](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L27) |
| `rect.position` | [`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition) | - | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L28](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L28) |
| `rect.size` | [`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize) | - | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L29](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L29) |
| `type` | `T` | The tray icon event type | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L21](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L21) |

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L19](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L19)

---

[](https://v2.tauri.app/reference/javascript/api/namespacetray/)

### [TrayIconEventType](https://v2.tauri.app/reference/javascript/api/namespacetray/#trayiconeventtype)

```ts
type TrayIconEventType:  | "Click"  | "DoubleClick"  | "Enter"  | "Move"  | "Leave";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L12](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/tray.ts#L12)