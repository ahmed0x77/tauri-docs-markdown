# https://v2.tauri.app/reference/javascript/api/namespacewindow/

# window

Provides APIs to create windows, communicate with other windows and manipulate the current window.

#### [Window events](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window-events)

Events can be listened to using[Window.listen](https://v2.tauri.app/reference/javascript/api/namespacewindow/#listen):

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";getCurrentWindow().listen("my-window-event", ({ event, payload }) => { });
```

## [References](https://v2.tauri.app/reference/javascript/api/namespacewindow/#references)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [Color](https://v2.tauri.app/reference/javascript/api/namespacewindow/#color)

Re-exports[Color](https://v2.tauri.app/reference/javascript/api/namespacewebview/#color)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [DragDropEvent](https://v2.tauri.app/reference/javascript/api/namespacewindow/#dragdropevent)

Re-exports[DragDropEvent](https://v2.tauri.app/reference/javascript/api/namespacewebview/#dragdropevent)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [LogicalPosition](https://v2.tauri.app/reference/javascript/api/namespacewindow/#logicalposition)

Re-exports[LogicalPosition](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [LogicalSize](https://v2.tauri.app/reference/javascript/api/namespacewindow/#logicalsize)

Re-exports[LogicalSize](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [PhysicalPosition](https://v2.tauri.app/reference/javascript/api/namespacewindow/#physicalposition)

Re-exports[PhysicalPosition](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [PhysicalSize](https://v2.tauri.app/reference/javascript/api/namespacewindow/#physicalsize)

Re-exports[PhysicalSize](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)

## [Enumerations](https://v2.tauri.app/reference/javascript/api/namespacewindow/#enumerations)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [BackgroundThrottlingPolicy](https://v2.tauri.app/reference/javascript/api/namespacewindow/#backgroundthrottlingpolicy)

Background throttling policy

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since)

2.0.0

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/api/namespacewindow/#enumeration-members)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Disabled](https://v2.tauri.app/reference/javascript/api/namespacewindow/#disabled)

```ts
Disabled: "disabled";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2091](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2091)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Suspend](https://v2.tauri.app/reference/javascript/api/namespacewindow/#suspend)

```ts
Suspend: "suspend";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2093](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2093)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Throttle](https://v2.tauri.app/reference/javascript/api/namespacewindow/#throttle)

```ts
Throttle: "throttle";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2092](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2092)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [Effect](https://v2.tauri.app/reference/javascript/api/namespacewindow/#effect)

Platform-specific window effects

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-1)

2.0.0

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/api/namespacewindow/#enumeration-members-1)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Acrylic](https://v2.tauri.app/reference/javascript/api/namespacewindow/#acrylic)

```ts
Acrylic: "acrylic";
```

Windows 10/11

#### [Notes](https://v2.tauri.app/reference/javascript/api/namespacewindow/#notes)

This effect has bad performance when resizing/dragging the window on Windows 10 v1903+ and Windows 11 build 22000.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2207](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2207)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [AppearanceBased](https://v2.tauri.app/reference/javascript/api/namespacewindow/#appearancebased)

```ts
AppearanceBased: "appearanceBased";
```

A default material appropriate for the view’s effectiveAppearance.macOS 10.14-

since macOS 10.14. You should instead choose an appropriate semantic material.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2107](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2107)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Blur](https://v2.tauri.app/reference/javascript/api/namespacewindow/#blur)

```ts
Blur: "blur";
```

Windows 7/10/11(22H1) Only

#### [Notes](https://v2.tauri.app/reference/javascript/api/namespacewindow/#notes-1)

This effect has bad performance when resizing/dragging the window on Windows 11 build 22621.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2199](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2199)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [ContentBackground](https://v2.tauri.app/reference/javascript/api/namespacewindow/#contentbackground)

```ts
ContentBackground: "contentBackground";
```

macOS 10.14+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2179](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2179)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Dark](https://v2.tauri.app/reference/javascript/api/namespacewindow/#dark)

```ts
Dark: "dark";
```

macOS 10.14-

since macOS 10.14. Use a semantic material instead.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2119](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2119)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [FullScreenUI](https://v2.tauri.app/reference/javascript/api/namespacewindow/#fullscreenui)

```ts
FullScreenUI: "fullScreenUI";
```

macOS 10.14+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2171](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2171)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [HeaderView](https://v2.tauri.app/reference/javascript/api/namespacewindow/#headerview)

```ts
HeaderView: "headerView";
```

macOS 10.14+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2155](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2155)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [HudWindow](https://v2.tauri.app/reference/javascript/api/namespacewindow/#hudwindow)

```ts
HudWindow: "hudWindow";
```

macOS 10.14+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2167](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2167)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Light](https://v2.tauri.app/reference/javascript/api/namespacewindow/#light)

```ts
Light: "light";
```

macOS 10.14-

since macOS 10.14. Use a semantic material instead.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2113](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2113)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [MediumLight](https://v2.tauri.app/reference/javascript/api/namespacewindow/#mediumlight)

```ts
MediumLight: "mediumLight";
```

macOS 10.14-

since macOS 10.14. Use a semantic material instead.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2125](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2125)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Menu](https://v2.tauri.app/reference/javascript/api/namespacewindow/#menu)

```ts
Menu: "menu";
```

macOS 10.11+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2143](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2143)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Mica](https://v2.tauri.app/reference/javascript/api/namespacewindow/#mica)

```ts
Mica: "mica";
```

Windows 11 Only

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2191](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2191)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Popover](https://v2.tauri.app/reference/javascript/api/namespacewindow/#popover)

```ts
Popover: "popover";
```

macOS 10.11+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2147](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2147)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Selection](https://v2.tauri.app/reference/javascript/api/namespacewindow/#selection)

```ts
Selection: "selection";
```

macOS 10.10+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2139](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2139)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Sheet](https://v2.tauri.app/reference/javascript/api/namespacewindow/#sheet)

```ts
Sheet: "sheet";
```

macOS 10.14+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2159](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2159)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Sidebar](https://v2.tauri.app/reference/javascript/api/namespacewindow/#sidebar)

```ts
Sidebar: "sidebar";
```

macOS 10.11+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2151](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2151)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Tabbed](https://v2.tauri.app/reference/javascript/api/namespacewindow/#tabbed)

```ts
Tabbed: "tabbed";
```

Tabbed effect that matches the system dark perefenceWindows 11 Only

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2211](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2211)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [TabbedDark](https://v2.tauri.app/reference/javascript/api/namespacewindow/#tabbeddark)

```ts
TabbedDark: "tabbedDark";
```

Tabbed effect with dark mode but only if dark mode is enabled on the systemWindows 11 Only

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2215](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2215)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [TabbedLight](https://v2.tauri.app/reference/javascript/api/namespacewindow/#tabbedlight)

```ts
TabbedLight: "tabbedLight";
```

Tabbed effect with light modeWindows 11 Only

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2219](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2219)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Titlebar](https://v2.tauri.app/reference/javascript/api/namespacewindow/#titlebar)

```ts
Titlebar: "titlebar";
```

macOS 10.10+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2135](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2135)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Tooltip](https://v2.tauri.app/reference/javascript/api/namespacewindow/#tooltip)

```ts
Tooltip: "tooltip";
```

macOS 10.14+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2175](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2175)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [UltraDark](https://v2.tauri.app/reference/javascript/api/namespacewindow/#ultradark)

```ts
UltraDark: "ultraDark";
```

macOS 10.14-

since macOS 10.14. Use a semantic material instead.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2131](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2131)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [UnderPageBackground](https://v2.tauri.app/reference/javascript/api/namespacewindow/#underpagebackground)

```ts
UnderPageBackground: "underPageBackground";
```

macOS 10.14+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2187](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2187)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [UnderWindowBackground](https://v2.tauri.app/reference/javascript/api/namespacewindow/#underwindowbackground)

```ts
UnderWindowBackground: "underWindowBackground";
```

macOS 10.14+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2183](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2183)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [WindowBackground](https://v2.tauri.app/reference/javascript/api/namespacewindow/#windowbackground)

```ts
WindowBackground: "windowBackground";
```

macOS 10.14+

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2163](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2163)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [EffectState](https://v2.tauri.app/reference/javascript/api/namespacewindow/#effectstate)

Window effect statemacOS only

#### [See](https://v2.tauri.app/reference/javascript/api/namespacewindow/#see)

[https://developer.apple.com/documentation/appkit/nsvisualeffectview/state](https://developer.apple.com/documentation/appkit/nsvisualeffectview/state)

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-2)

2.0.0

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/api/namespacewindow/#enumeration-members-2)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Active](https://v2.tauri.app/reference/javascript/api/namespacewindow/#active)

```ts
Active: "active";
```

Make window effect state always activemacOS only

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2237](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2237)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [FollowsWindowActiveState](https://v2.tauri.app/reference/javascript/api/namespacewindow/#followswindowactivestate)

```ts
FollowsWindowActiveState: "followsWindowActiveState";
```

Make window effect state follow the window’s active statemacOS only

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2233](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2233)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Inactive](https://v2.tauri.app/reference/javascript/api/namespacewindow/#inactive)

```ts
Inactive: "inactive";
```

Make window effect state always inactivemacOS only

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2241](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2241)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [ProgressBarStatus](https://v2.tauri.app/reference/javascript/api/namespacewindow/#progressbarstatus)

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/api/namespacewindow/#enumeration-members-3)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Error](https://v2.tauri.app/reference/javascript/api/namespacewindow/#error)

```ts
Error: "error";
```

Error state.Treated as Normal on linux

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L190](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L190)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Indeterminate](https://v2.tauri.app/reference/javascript/api/namespacewindow/#indeterminate)

```ts
Indeterminate: "indeterminate";
```

Indeterminate state.Treated as Normal on Linux and macOS

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L182](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L182)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [None](https://v2.tauri.app/reference/javascript/api/namespacewindow/#none)

```ts
None: "none";
```

Hide progress bar.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L174](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L174)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Normal](https://v2.tauri.app/reference/javascript/api/namespacewindow/#normal)

```ts
Normal: "normal";
```

Normal state.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L178](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L178)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Paused](https://v2.tauri.app/reference/javascript/api/namespacewindow/#paused)

```ts
Paused: "paused";
```

Paused state.Treated as Normal on Linux

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L186](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L186)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [UserAttentionType](https://v2.tauri.app/reference/javascript/api/namespacewindow/#userattentiontype)

Attention type to request on a window.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-3)

1.0.0

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/api/namespacewindow/#enumeration-members-4)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Critical](https://v2.tauri.app/reference/javascript/api/namespacewindow/#critical)

```ts
Critical: 1;
```

Platform-specific

* macOS:Bounces the dock icon until the application is in focus.
* Windows:Flashes both the window and the taskbar button until the application is in focus.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L99](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L99)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [Informational](https://v2.tauri.app/reference/javascript/api/namespacewindow/#informational)

```ts
Informational: 2;
```

Platform-specific

* macOS:Bounces the dock icon once.
* Windows:Flashes the taskbar button until the application is in focus.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L105](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L105)

## [Classes](https://v2.tauri.app/reference/javascript/api/namespacewindow/#classes)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [CloseRequestedEvent](https://v2.tauri.app/reference/javascript/api/namespacewindow/#closerequestedevent)

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacewindow/#constructors)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [new CloseRequestedEvent()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#new-closerequestedevent)

```ts
new CloseRequestedEvent(event): CloseRequestedEvent
```

| Parameter | Type |
| --- | --- |
| `event` | [`Event`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventt)<`unknown`> |

[`CloseRequestedEvent`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#closerequestedevent)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L115](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L115)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewindow/#properties)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`event` | [`EventName`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventname) | Event name | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L110](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L110) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`id` | `number` | Event identifier used to unlisten | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L112](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L112) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacewindow/#methods)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isPreventDefault()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#ispreventdefault)

```ts
isPreventDefault(): boolean
```

`boolean`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L124](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L124)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [preventDefault()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#preventdefault)

```ts
preventDefault(): void
```

`void`

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L120](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L120)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [Window](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)

Create new window or get a handle to an existing one.

Windows are identified by alabela unique identifier that can be used to reference it later.
It may only contain alphanumeric characters`a-zA-Z`plus the following special characters`-`,`/`,`:`and`_`.

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacewindow/#example)

```typescript
import { Window } from "@tauri-apps/api/window"
const appWindow = new Window('theUniqueLabel');
appWindow.once('tauri://created', function () { // window successfully created});appWindow.once('tauri://error', function (e) { // an error happened creating the window});
// emit an event to the backendawait appWindow.emit("some-event", "data");// listen to an event from the backendconst unlisten = await appWindow.listen("event-name", e => {});unlisten();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-4)

2.0.0

#### [Extended by](https://v2.tauri.app/reference/javascript/api/namespacewindow/#extended-by)

* [`WebviewWindow`](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow)

#### [Constructors](https://v2.tauri.app/reference/javascript/api/namespacewindow/#constructors-1)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [new Window()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#new-window)

```ts
new Window(label, options): Window
```

Creates a new Window.

| Parameter | Type | Description |
| --- | --- | --- |
| `label` | `string` | The unique window label. Must be alphanumeric:`a-zA-Z-/:_`. |
| `options` | [`WindowOptions`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#windowoptions) | - |

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)

The[Window](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)instance to communicate with the window.

```typescript
import { Window } from '@tauri-apps/api/window';const appWindow = new Window('my-label');appWindow.once('tauri://created', function () { // window successfully created});appWindow.once('tauri://error', function (e) { // an error happened creating the window});
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L298](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L298)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewindow/#properties-1)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`label` | `string` | The window label. It is a unique identifier for the window, can be used to reference it later. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L276](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L276) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`listeners` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,[`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`any`>[]> | Local event listeners. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L279](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L279) |

#### [Methods](https://v2.tauri.app/reference/javascript/api/namespacewindow/#methods-1)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [center()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#center)

```ts
center(): Promise<void>
```

Centers the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().center();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L835](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L835)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [clearEffects()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#cleareffects)

```ts
clearEffects(): Promise<void>
```

Clear any applied effects if possible.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1223](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1223)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [close()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#close)

```ts
close(): Promise<void>
```

Closes the window.

Note this emits a closeRequested event so you can intercept it. To force window close, use[Window.destroy](https://v2.tauri.app/reference/javascript/api/namespacewindow/#destroy).

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().close();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1144](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1144)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [destroy()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#destroy)

```ts
destroy(): Promise<void>
```

Destroys the window. Behaves like[Window.close](https://v2.tauri.app/reference/javascript/api/namespacewindow/#close)but forces the window close instead of emitting a closeRequested event.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().destroy();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1160](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1160)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [emit()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#emit)

```ts
emit<T>(event, payload?): Promise<void>
```

Emits an event to all[targets](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget).

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `event` | `string` | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `payload`? | `T` | Event payload. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().emit('window-loaded', { loggedIn: true, token: 'authToken' });
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L449](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L449)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [emitTo()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#emitto)

```ts
emitTo<T>(   target,   event,payload?): Promise<void>
```

Emits an event to all[targets](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget)matching the given target.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `target` | `string`|[`EventTarget`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget) | Label of the target Window/Webview/WebviewWindow or raw[EventTarget](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventtarget)object. |
| `event` | `string` | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `payload`? | `T` | Event payload. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().emit('main', 'window-loaded', { loggedIn: true, token: 'authToken' });
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L476](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L476)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [hide()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#hide)

```ts
hide(): Promise<void>
```

Sets the window visibility to false.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().hide();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1126](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1126)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [innerPosition()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#innerposition)

```ts
innerPosition(): Promise<PhysicalPosition>
```

The position of the top-left hand corner of the window’s client area relative to the top-left hand corner of the desktop.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)>

The window’s inner position.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const position = await getCurrentWindow().innerPosition();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L537](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L537)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [innerSize()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#innersize)

```ts
innerSize(): Promise<PhysicalSize>
```

The physical size of the window’s client area.
The client area is the content of the window, excluding the title bar and borders.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)>

The window’s inner size.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const size = await getCurrentWindow().innerSize();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L570](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L570)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isAlwaysOnTop()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isalwaysontop)

```ts
isAlwaysOnTop(): Promise<boolean>
```

Whether the window is configured to be always on top of other windows or not.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is visible or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const alwaysOnTop = await getCurrentWindow().isAlwaysOnTop();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L817](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L817)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isClosable()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isclosable)

```ts
isClosable(): Promise<boolean>
```

Gets the window’s native close button state.

Platform-specific

* iOS / Android:Unsupported.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window’s native close button is enabled or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const closable = await getCurrentWindow().isClosable();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L750](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L750)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isDecorated()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isdecorated)

```ts
isDecorated(): Promise<boolean>
```

Gets the window’s current decorated state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is decorated or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const decorated = await getCurrentWindow().isDecorated();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L671](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L671)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isEnabled()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isenabled)

```ts
isEnabled(): Promise<boolean>
```

Whether the window is enabled or disabled.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setEnabled(false);
```

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L927](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L927)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isFocused()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isfocused)

```ts
isFocused(): Promise<boolean>
```

Gets the window’s current focus state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is focused or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const focused = await getCurrentWindow().isFocused();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L655](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L655)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isFullscreen()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isfullscreen)

```ts
isFullscreen(): Promise<boolean>
```

Gets the window’s current fullscreen state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is in fullscreen mode or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const fullscreen = await getCurrentWindow().isFullscreen();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L609](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L609)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isMaximizable()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#ismaximizable)

```ts
isMaximizable(): Promise<boolean>
```

Gets the window’s native maximize button state.

Platform-specific

* Linux / iOS / Android:Unsupported.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window’s native maximize button is enabled or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const maximizable = await getCurrentWindow().isMaximizable();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L708](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L708)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isMaximized()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#ismaximized)

```ts
isMaximized(): Promise<boolean>
```

Gets the window’s current maximized state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is maximized or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const maximized = await getCurrentWindow().isMaximized();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L639](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L639)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isMinimizable()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isminimizable)

```ts
isMinimizable(): Promise<boolean>
```

Gets the window’s native minimize button state.

Platform-specific

* Linux / iOS / Android:Unsupported.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window’s native minimize button is enabled or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const minimizable = await getCurrentWindow().isMinimizable();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L729](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L729)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isMinimized()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isminimized)

```ts
isMinimized(): Promise<boolean>
```

Gets the window’s current minimized state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const minimized = await getCurrentWindow().isMinimized();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L623](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L623)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isResizable()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isresizable)

```ts
isResizable(): Promise<boolean>
```

Gets the window’s current resizable state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is resizable or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const resizable = await getCurrentWindow().isResizable();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L687](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L687)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [isVisible()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#isvisible)

```ts
isVisible(): Promise<boolean>
```

Gets the window’s current visible state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

Whether the window is visible or not.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const visible = await getCurrentWindow().isVisible();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L766](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L766)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [listen()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#listen)

```ts
listen<T>(event, handler): Promise<UnlistenFn>
```

Listen to an emitted event on this window.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `event` | [`EventName`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventname) | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`T`> | Event handler. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const unlisten = await getCurrentWindow().listen<string>('state-changed', (event) => {  console.log(`Got error: ${payload}`);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L387](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L387)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [maximize()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#maximize)

```ts
maximize(): Promise<void>
```

Maximizes the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().maximize();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1030](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1030)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [minimize()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#minimize)

```ts
minimize(): Promise<void>
```

Minimizes the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().minimize();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1078](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1078)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [onCloseRequested()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#oncloserequested)

```ts
onCloseRequested(handler): Promise<UnlistenFn>
```

Listen to window close requested. Emitted when the user requests to closes the window.

| Parameter | Type |
| --- | --- |
| `handler` | (`event`) =>`void`|[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";import { confirm } from '@tauri-apps/api/dialog';const unlisten = await getCurrentWindow().onCloseRequested(async (event) => {  const confirmed = await confirm('Are you sure?');  if (!confirmed) {    // user did not confirm closing the window; let's prevent it    event.preventDefault();  }});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1885](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1885)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [onDragDropEvent()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#ondragdropevent)

```ts
onDragDropEvent(handler): Promise<UnlistenFn>
```

Listen to a file drop event.
The listener is triggered when the user hovers the selected files on the webview,
drops the files or cancels the operation.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<[`DragDropEvent`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#dragdropevent)> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/webview";const unlisten = await getCurrentWindow().onDragDropEvent((event) => { if (event.payload.type === 'over') {   console.log('User hovering', event.payload.position); } else if (event.payload.type === 'drop') {   console.log('User dropped', event.payload.paths); } else {   console.log('File drop cancelled'); }});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1923](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1923)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [onFocusChanged()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#onfocuschanged)

```ts
onFocusChanged(handler): Promise<UnlistenFn>
```

Listen to window focus change.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`boolean`> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";const unlisten = await getCurrentWindow().onFocusChanged(({ payload: focused }) => { console.log('Focus changed, window is focused? ' + focused);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2001](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2001)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [onMoved()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#onmoved)

```ts
onMoved(handler): Promise<UnlistenFn>
```

Listen to window move.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";const unlisten = await getCurrentWindow().onMoved(({ payload: position }) => { console.log('Window moved', position);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1856](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1856)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [onResized()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#onresized)

```ts
onResized(handler): Promise<UnlistenFn>
```

Listen to window resize.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";const unlisten = await getCurrentWindow().onResized(({ payload: size }) => { console.log('Window resized', size);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1832](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1832)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [onScaleChanged()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#onscalechanged)

```ts
onScaleChanged(handler): Promise<UnlistenFn>
```

Listen to window scale change. Emitted when the window’s scale factor has changed.
The following user actions can cause DPI changes:

* Changing the display’s resolution.
* Changing the display’s scale factor (e.g. in Control Panel on Windows).
* Moving the window to a display with a different scale factor.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<[`ScaleFactorChanged`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#scalefactorchanged)> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";const unlisten = await getCurrentWindow().onScaleChanged(({ payload }) => { console.log('Scale changed', payload.scaleFactor, payload.size);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2041](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2041)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [onThemeChanged()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#onthemechanged)

```ts
onThemeChanged(handler): Promise<UnlistenFn>
```

Listen to the system theme change.

| Parameter | Type |
| --- | --- |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<[`Theme`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme-2)> |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from "@tauri-apps/api/window";const unlisten = await getCurrentWindow().onThemeChanged(({ payload: theme }) => { console.log('New theme: ' + theme);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2067](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2067)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [once()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#once)

```ts
once<T>(event, handler): Promise<UnlistenFn>
```

Listen to an emitted event on this window only once.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `event` | [`EventName`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventname) | Event name. Must include only alphanumeric characters,`-`,`/`,`:`and`_`. |
| `handler` | [`EventCallback`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#eventcallbackt)<`T`> | Event handler. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`UnlistenFn`](https://v2.tauri.app/reference/javascript/api/namespaceevent/#unlistenfn)>

A promise resolving to a function to unlisten to the event.
Note that removing the listener is required if your listener goes out of scope e.g. the component is unmounted.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const unlisten = await getCurrentWindow().once<null>('initialized', (event) => {  console.log(`Window initialized!`);});
// you need to call unlisten if your handler goes out of scope e.g. the component is unmountedunlisten();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L422](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L422)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [outerPosition()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#outerposition)

```ts
outerPosition(): Promise<PhysicalPosition>
```

The position of the top-left hand corner of the window relative to the top-left hand corner of the desktop.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)>

The window’s outer position.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const position = await getCurrentWindow().outerPosition();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L553](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L553)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [outerSize()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#outersize)

```ts
outerSize(): Promise<PhysicalSize>
```

The physical size of the entire window.
These dimensions include the title bar and borders. If you don’t want that (and you usually don’t), use inner_size instead.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)>

The window’s outer size.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const size = await getCurrentWindow().outerSize();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L590](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L590)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [requestUserAttention()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#requestuserattention)

```ts
requestUserAttention(requestType): Promise<void>
```

Requests user attention to the window, this has no effect if the application
is already focused. How requesting for user attention manifests is platform dependent,
see`UserAttentionType`for details.

Providing`null`will unset the request for user attention. Unsetting the request for
user attention might not be done automatically by the WM when the window receives input.

Platform-specific

* macOS:`null`has no effect.
* Linux:Urgency levels have the same effect.

| Parameter | Type |
| --- | --- |
| `requestType` | `null`|[`UserAttentionType`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#userattentiontype) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().requestUserAttention();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L861](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L861)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [scaleFactor()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#scalefactor)

```ts
scaleFactor(): Promise<number>
```

The scale factor that can be used to map physical pixels to logical pixels.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`number`>

The window’s monitor scale factor.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const factor = await getCurrentWindow().scaleFactor();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L521](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L521)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setAlwaysOnBottom()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setalwaysonbottom)

```ts
setAlwaysOnBottom(alwaysOnBottom): Promise<void>
```

Whether the window should always be below other windows.

| Parameter | Type | Description |
| --- | --- | --- |
| `alwaysOnBottom` | `boolean` | Whether the window should always be below other windows or not. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setAlwaysOnBottom(true);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1259](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1259)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setAlwaysOnTop()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setalwaysontop)

```ts
setAlwaysOnTop(alwaysOnTop): Promise<void>
```

Whether the window should always be on top of other windows.

| Parameter | Type | Description |
| --- | --- | --- |
| `alwaysOnTop` | `boolean` | Whether the window should always be on top of other windows or not. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setAlwaysOnTop(true);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1241](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1241)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setBackgroundColor()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setbackgroundcolor)

```ts
setBackgroundColor(color): Promise<void>
```

Sets the window background color.

Platform-specific:

* Windows:alpha channel is ignored.
* iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `color` | [`Color`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#color) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

2.1.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1593](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1593)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setBadgeCount()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setbadgecount)

```ts
setBadgeCount(count?): Promise<void>
```

Sets the badge count. It is app wide and not specific to this window.

Platform-specific

* Windows: Unsupported. Use @{linkcode Window.setOverlayIcon} instead.

| Parameter | Type | Description |
| --- | --- | --- |
| `count`? | `number` | The badge count. Use`undefined`to remove the badge. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setBadgeCount(5);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1685](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1685)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setBadgeLabel()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setbadgelabel)

```ts
setBadgeLabel(label?): Promise<void>
```

Sets the badge contmacOS only.

| Parameter | Type | Description |
| --- | --- | --- |
| `label`? | `string` | The badge label. Use`undefined`to remove the badge. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setBadgeLabel("Hello");
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1704](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1704)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setClosable()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setclosable)

```ts
setClosable(closable): Promise<void>
```

Sets whether the window’s native close button is enabled or not.

Platform-specific

* Linux:GTK+ will do its best to convince the window manager not to show a close button. Depending on the system, this function may not have any effect when called on a window that is already visible
* iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `closable` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setClosable(false);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L995](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L995)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setContentProtected()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setcontentprotected)

```ts
setContentProtected(protected_): Promise<void>
```

Prevents the window contents from being captured by other apps.

| Parameter | Type |
| --- | --- |
| `protected_` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setContentProtected(true);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1276](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1276)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setCursorGrab()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setcursorgrab)

```ts
setCursorGrab(grab): Promise<void>
```

Grabs the cursor, preventing it from leaving the window.

There’s no guarantee that the cursor will be hidden. You should
hide it by yourself if you want so.

Platform-specific

* Linux:Unsupported.
* macOS:This locks the cursor in a fixed location, which looks visually awkward.

| Parameter | Type | Description |
| --- | --- | --- |
| `grab` | `boolean` | `true`to grab the cursor icon,`false`to release it. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setCursorGrab(true);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1532](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1532)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setCursorIcon()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setcursoricon)

```ts
setCursorIcon(icon): Promise<void>
```

Modifies the cursor icon of the window.

| Parameter | Type | Description |
| --- | --- | --- |
| `icon` | [`CursorIcon`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#cursoricon) | The new cursor icon. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setCursorIcon('help');
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1574](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1574)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setCursorPosition()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setcursorposition)

```ts
setCursorPosition(position): Promise<void>
```

Changes the position of the cursor in window coordinates.

| Parameter | Type | Description |
| --- | --- | --- |
| `position` | [`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)|[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)|[`Position`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#position) | The new cursor position. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow, LogicalPosition } from '@tauri-apps/api/window';await getCurrentWindow().setCursorPosition(new LogicalPosition(600, 300));
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1608](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1608)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setCursorVisible()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setcursorvisible)

```ts
setCursorVisible(visible): Promise<void>
```

Modifies the cursor’s visibility.

Platform-specific

* Windows:The cursor is only hidden within the confines of the window.
* macOS:The cursor is hidden as long as the window has input focus, even if the cursor is
outside of the window.

| Parameter | Type | Description |
| --- | --- | --- |
| `visible` | `boolean` | If`false`, this will hide the cursor. If`true`, this will show the cursor. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setCursorVisible(false);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1556](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1556)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setDecorations()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setdecorations)

```ts
setDecorations(decorations): Promise<void>
```

Whether the window should have borders and bars.

| Parameter | Type | Description |
| --- | --- | --- |
| `decorations` | `boolean` | Whether the window should have borders and bars. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setDecorations(false);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1177](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1177)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setEffects()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#seteffects)

```ts
setEffects(effects): Promise<void>
```

Set window effects.

| Parameter | Type |
| --- | --- |
| `effects` | [`Effects`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#effects) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1213](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1213)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setEnabled()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setenabled)

```ts
setEnabled(enabled): Promise<void>
```

Enable or disable the window.

| Parameter | Type |
| --- | --- |
| `enabled` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setEnabled(false);
```

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L908](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L908)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setFocus()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setfocus)

```ts
setFocus(): Promise<void>
```

Bring the window to front and focus.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setFocus();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1434](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1434)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setFocusable()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setfocusable)

```ts
setFocusable(focusable): Promise<void>
```

Sets whether the window can be focused.

Platform-specific

* macOS: If the window is already focused, it is not possible to unfocus it after calling`set_focusable(false)`.
In this case, you might consider calling[Window.setFocus](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setfocus)but it will move the window to the back i.e. at the bottom in terms of z-order.

| Parameter | Type | Description |
| --- | --- | --- |
| `focusable` | `boolean` | Whether the window can be focused. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setFocusable(true);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1457](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1457)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setFullscreen()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setfullscreen)

```ts
setFullscreen(fullscreen): Promise<void>
```

Sets the window fullscreen state.

| Parameter | Type | Description |
| --- | --- | --- |
| `fullscreen` | `boolean` | Whether the window should go to fullscreen or not. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setFullscreen(true);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1401](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1401)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setIcon()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#seticon)

```ts
setIcon(icon): Promise<void>
```

Sets the window icon.

| Parameter | Type | Description |
| --- | --- | --- |
| `icon` | |`string`|[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|`number`[] |[`ArrayBuffer`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)|[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image) | Icon bytes or path to the icon file. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setIcon('/tauri/awesome.png');
```

Note that you may need the`image-ico`or`image-png`Cargo features to use this API.
To enable it, change your Cargo.toml file:

```toml
[dependencies]tauri = { version = "...", features = ["...", "image-png"] }
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1482](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1482)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setIgnoreCursorEvents()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setignorecursorevents)

```ts
setIgnoreCursorEvents(ignore): Promise<void>
```

Changes the cursor events behavior.

| Parameter | Type | Description |
| --- | --- | --- |
| `ignore` | `boolean` | `true`to ignore the cursor events;`false`to process them as usual. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setIgnoreCursorEvents(true);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1629](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1629)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setMaxSize()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setmaxsize)

```ts
setMaxSize(size): Promise<void>
```

Sets the window maximum inner size. If the`size`argument is undefined, the constraint is unset.

| Parameter | Type | Description |
| --- | --- | --- |
| `size` | |`undefined`|`null`|[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)|[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)|[`Size`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#size) | The logical or physical inner size, or`null`to unset the constraint. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow, LogicalSize } from '@tauri-apps/api/window';await getCurrentWindow().setMaxSize(new LogicalSize(600, 500));
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1332](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1332)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setMaximizable()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setmaximizable)

```ts
setMaximizable(maximizable): Promise<void>
```

Sets whether the window’s native maximize button is enabled or not.
If resizable is set to false, this setting is ignored.

Platform-specific

* macOS:Disables the “zoom” button in the window titlebar, which is also used to enter fullscreen mode.
* Linux / iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `maximizable` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setMaximizable(false);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L950](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L950)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setMinSize()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setminsize)

```ts
setMinSize(size): Promise<void>
```

Sets the window minimum inner size. If the`size`argument is not provided, the constraint is unset.

| Parameter | Type | Description |
| --- | --- | --- |
| `size` | |`undefined`|`null`|[`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)|[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)|[`Size`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#size) | The logical or physical inner size, or`null`to unset the constraint. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow, PhysicalSize } from '@tauri-apps/api/window';await getCurrentWindow().setMinSize(new PhysicalSize(600, 500));
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1312](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1312)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setMinimizable()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setminimizable)

```ts
setMinimizable(minimizable): Promise<void>
```

Sets whether the window’s native minimize button is enabled or not.

Platform-specific

* Linux / iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `minimizable` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setMinimizable(false);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L972](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L972)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setOverlayIcon()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setoverlayicon)

```ts
setOverlayIcon(icon?): Promise<void>
```

Sets the overlay icon.Windows onlyThe overlay icon can be set for every window.

Note that you may need the`image-ico`or`image-png`Cargo features to use this API.
To enable it, change your Cargo.toml file:

```toml
[dependencies]tauri = { version = "...", features = ["...", "image-png"] }
```

| Parameter | Type | Description |
| --- | --- | --- |
| `icon`? | |`string`|[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)|`number`[] |[`ArrayBuffer`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)|[`Image`](https://v2.tauri.app/reference/javascript/api/namespaceimage/#image) | Icon bytes or path to the icon file. Use`undefined`to remove the overlay icon. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setOverlayIcon("/tauri/awesome.png");
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1733](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1733)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setPosition()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setposition)

```ts
setPosition(position): Promise<void>
```

Sets the window outer position.

| Parameter | Type | Description |
| --- | --- | --- |
| `position` | [`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition)|[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)|[`Position`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#position) | The new position, in logical or physical pixels. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow, LogicalPosition } from '@tauri-apps/api/window';await getCurrentWindow().setPosition(new LogicalPosition(600, 500));
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1381](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1381)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setProgressBar()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setprogressbar)

```ts
setProgressBar(state): Promise<void>
```

Sets the taskbar progress state.

Platform-specific

* Linux / macOS: Progress bar is app-wide and not specific to this window.
* Linux: Only supported desktop environments with`libunity`(e.g. GNOME).

| Parameter | Type |
| --- | --- |
| `state` | [`ProgressBarState`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#progressbarstate) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow, ProgressBarStatus } from '@tauri-apps/api/window';await getCurrentWindow().setProgressBar({  status: ProgressBarStatus.Normal,  progress: 50,});
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1761](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1761)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setResizable()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setresizable)

```ts
setResizable(resizable): Promise<void>
```

Updates the window resizable flag.

| Parameter | Type |
| --- | --- |
| `resizable` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setResizable(false);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L889](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L889)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setShadow()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setshadow)

```ts
setShadow(enable): Promise<void>
```

Whether or not the window should have shadow.

Platform-specific

* Windows:`false`has no effect on decorated window, shadows are always ON.`true`will make undecorated window have a 1px white border,
and on Windows 11, it will have a rounded corners.
* Linux:Unsupported.

| Parameter | Type |
| --- | --- |
| `enable` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setShadow(false);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1203](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1203)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setSimpleFullscreen()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setsimplefullscreen)

```ts
setSimpleFullscreen(fullscreen): Promise<void>
```

On macOS, Toggles a fullscreen mode that doesn’t require a new macOS space. Returns a boolean indicating whether the transition was successful (this won’t work if the window was already in the native fullscreen).
This is how fullscreen used to work on macOS in versions before Lion. And allows the user to have a fullscreen window without using another space or taking control over the entire monitor.

On other platforms, this is the same as[Window.setFullscreen](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setfullscreen).

| Parameter | Type | Description |
| --- | --- | --- |
| `fullscreen` | `boolean` | Whether the window should go to simple fullscreen or not. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1417](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1417)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setSize()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setsize)

```ts
setSize(size): Promise<void>
```

Resizes the window with a new inner size.

| Parameter | Type | Description |
| --- | --- | --- |
| `size` | [`LogicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalsize)|[`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize)|[`Size`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#size) | The logical or physical inner size. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow, LogicalSize } from '@tauri-apps/api/window';await getCurrentWindow().setSize(new LogicalSize(600, 500));
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1294](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1294)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setSizeConstraints()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setsizeconstraints)

```ts
setSizeConstraints(constraints): Promise<void>
```

Sets the window inner size constraints.

| Parameter | Type | Description |
| --- | --- | --- |
| `constraints` | `undefined`|`null`|[`WindowSizeConstraints`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#windowsizeconstraints) | The logical or physical inner size, or`null`to unset the constraint. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setSizeConstraints({ minWidth: 300 });
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1352](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1352)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setSkipTaskbar()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setskiptaskbar)

```ts
setSkipTaskbar(skip): Promise<void>
```

Whether the window icon should be hidden from the taskbar or not.

Platform-specific

* macOS:Unsupported.

| Parameter | Type | Description |
| --- | --- | --- |
| `skip` | `boolean` | true to hide window icon, false to show it. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setSkipTaskbar(true);
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1506](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1506)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setTheme()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#settheme)

```ts
setTheme(theme?): Promise<void>
```

Set window theme, pass in`null`or`undefined`to follow system theme

Platform-specific

* Linux / macOS: Theme is app-wide and not specific to this window.
* iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `theme`? | `null`|[`Theme`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme-2) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1806](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1806)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setTitle()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#settitle)

```ts
setTitle(title): Promise<void>
```

Sets the window title.

| Parameter | Type | Description |
| --- | --- | --- |
| `title` | `string` | The new title |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().setTitle('Tauri');
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1013](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1013)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setTitleBarStyle()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#settitlebarstyle)

```ts
setTitleBarStyle(style): Promise<void>
```

Sets the title bar style.macOS only.

| Parameter | Type |
| --- | --- |
| `style` | [`TitleBarStyle`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#titlebarstyle-1) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1789](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1789)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [setVisibleOnAllWorkspaces()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#setvisibleonallworkspaces)

```ts
setVisibleOnAllWorkspaces(visible): Promise<void>
```

Sets whether the window should be visible on all workspaces or virtual desktops.

Platform-specific

* Windows / iOS / Android:Unsupported.

| Parameter | Type |
| --- | --- |
| `visible` | `boolean` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

2.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1777](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1777)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [show()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#show)

```ts
show(): Promise<void>
```

Sets the window visibility to true.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().show();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1110](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1110)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [startDragging()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#startdragging)

```ts
startDragging(): Promise<void>
```

Starts dragging the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().startDragging();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1646](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1646)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [startResizeDragging()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#startresizedragging)

```ts
startResizeDragging(direction): Promise<void>
```

Starts resize-dragging the window.

| Parameter | Type |
| --- | --- |
| `direction` | `ResizeDirection` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().startResizeDragging();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1662](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1662)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [theme()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme)

```ts
theme(): Promise<null | Theme>
```

Gets the window’s current theme.

Platform-specific

* macOS:Theme was introduced on macOS 10.14. Returns`light`on macOS 10.13 and below.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|[`Theme`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme-2)>

The window theme.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const theme = await getCurrentWindow().theme();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L801](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L801)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [title()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#title)

```ts
title(): Promise<string>
```

Gets the window’s current title.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`>

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';const title = await getCurrentWindow().title();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L780](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L780)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [toggleMaximize()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#togglemaximize)

```ts
toggleMaximize(): Promise<void>
```

Toggles the window maximized state.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().toggleMaximize();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1062](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1062)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [unmaximize()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#unmaximize)

```ts
unmaximize(): Promise<void>
```

Unmaximizes the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().unmaximize();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1046](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1046)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [unminimize()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#unminimize)

```ts
unminimize(): Promise<void>
```

Unminimizes the window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { getCurrentWindow } from '@tauri-apps/api/window';await getCurrentWindow().unminimize();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1094](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L1094)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [getAll()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#getall)

```ts
static getAll(): Promise<Window[]>
```

Gets a list of instances of`Window`for all available windows.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)[]>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L345](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L345)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [getByLabel()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#getbylabel)

```ts
static getByLabel(label): Promise<null | Window>
```

Gets the Window associated with the given label.

| Parameter | Type | Description |
| --- | --- | --- |
| `label` | `string` | The window label. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)>

The Window instance to communicate with the window or null if the window doesn’t exist.

```typescript
import { Window } from '@tauri-apps/api/window';const mainWindow = Window.getByLabel('main');
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L331](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L331)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [getCurrent()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#getcurrent)

```ts
static getCurrent(): Window
```

Get an instance of`Window`for the current window.

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L338](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L338)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

##### [getFocusedWindow()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#getfocusedwindow)

```ts
static getFocusedWindow(): Promise<null | Window>
```

Gets the focused window.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)>

The Window instance or`undefined`if there is not any focused window.

```typescript
import { Window } from '@tauri-apps/api/window';const focusedWindow = Window.getFocusedWindow();
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L359](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L359)

## [Interfaces](https://v2.tauri.app/reference/javascript/api/namespacewindow/#interfaces)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [Effects](https://v2.tauri.app/reference/javascript/api/namespacewindow/#effects)

The window effects configuration object

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-11)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewindow/#properties-2)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`color?` | [`Color`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#color) | Window effect color. Affects[Effect.Blur](https://v2.tauri.app/reference/javascript/api/namespacewindow/#blur)and[Effect.Acrylic](https://v2.tauri.app/reference/javascript/api/namespacewindow/#acrylic)only on Windows 10 v1903+. Doesn’t have any effect on Windows 7 or Windows 11. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2266](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2266) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`effects` | [`Effect`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#effect)[] | List of Window effects to apply to the Window. Conflicting effects will apply the first one and ignore the rest. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2253](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2253) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`radius?` | `number` | Window effect corner radiusmacOS Only | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2261](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2261) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`state?` | [`EffectState`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#effectstate) | Window effect statemacOS Only | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2257](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2257) |

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [Monitor](https://v2.tauri.app/reference/javascript/api/namespacewindow/#monitor)

Allows you to retrieve information about a given monitor.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-12)

1.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewindow/#properties-3)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`name` | `null`|`string` | Human-readable name of the monitor | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L49](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L49) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`position` | [`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition) | the Top-left corner position of the monitor relative to the larger full screen area. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L53](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L53) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`scaleFactor` | `number` | The scale factor that can be used to map physical pixels to logical pixels. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L60](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L60) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`size` | [`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize) | The monitor’s resolution. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L51](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L51) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`workArea` | `object` | The monitor’s work area. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L55](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L55) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`workArea.position` | [`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition) | - | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L56](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L56) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`workArea.size` | [`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize) | - | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L57](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L57) |

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [ProgressBarState](https://v2.tauri.app/reference/javascript/api/namespacewindow/#progressbarstate)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewindow/#properties-4)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`progress?` | `number` | The progress bar progress. This can be a value ranging from`0`to`100` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L208](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L208) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`status?` | [`ProgressBarStatus`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#progressbarstatus) | The progress bar status. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L204](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L204) |

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [ScaleFactorChanged](https://v2.tauri.app/reference/javascript/api/namespacewindow/#scalefactorchanged)

The payload for the`scaleChange`event.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-13)

1.0.2

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewindow/#properties-5)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`scaleFactor` | `number` | The new window scale factor. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L83](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L83) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`size` | [`PhysicalSize`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalsize) | The new window size | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L85](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L85) |

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [WindowOptions](https://v2.tauri.app/reference/javascript/api/namespacewindow/#windowoptions)

Configuration for the window to create.

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-14)

1.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewindow/#properties-6)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`allowLinkPreview?` | `boolean` | on macOS and iOS there is a link preview on long pressing links, this is enabled by default. see[https://docs.rs/objc2-web-kit/latest/objc2_web_kit/struct.WKWebView.html#method.allowsLinkPreview](https://docs.rs/objc2-web-kit/latest/objc2_web_kit/struct.WKWebView.html#method.allowsLinkPreview) | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2468](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2468) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`alwaysOnBottom?` | `boolean` | Whether the window should always be below other windows. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2341](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2341) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`alwaysOnTop?` | `boolean` | Whether the window should always be on top of other windows or not. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2339](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2339) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`backgroundColor?` | [`Color`](https://v2.tauri.app/reference/javascript/api/namespacewebview/#color) | Set the window background color. Platform-specific: -Android / iOS:Unsupported. -Windows: alpha channel is ignored.Since2.1.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2445](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2445) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`backgroundThrottling?` | [`BackgroundThrottlingPolicy`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#backgroundthrottlingpolicy) | Change the default background throttling behaviour. ## Platform-specific -Linux / Windows / Android: Unsupported. Workarounds like a pending WebLock transaction might suffice. -iOS: Supported since version 17.0+. -macOS: Supported since version 14.0+. see[https://github.com/tauri-apps/tauri/issues/5250#issuecomment-2569380578](https://github.com/tauri-apps/tauri/issues/5250#issuecomment-2569380578)Since2.3.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2459](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2459) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`center?` | `boolean` | Show window in the center of the screen.. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2284](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2284) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`closable?` | `boolean` | Whether the window’s native close button is enabled or not. Defaults to`true`. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2400](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2400) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`contentProtected?` | `boolean` | Prevents the window contents from being captured by other apps. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2343](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2343) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`decorations?` | `boolean` | Whether the window should have borders and bars or not. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2337](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2337) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`disableInputAccessoryView?` | `boolean` | Allows disabling the input accessory view on iOS. The accessory view is the view that appears above the keyboard when a text input element is focused. It usually displays a view with “Done”, “Next” buttons. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2475](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2475) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`focus?` | `boolean` | Whether the window will be initially focused or not. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2323](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2323) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`focusable?` | `boolean` | Whether the window can be focused or not. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2325](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2325) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`fullscreen?` | `boolean` | Whether the window is in fullscreen mode or not. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2321](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2321) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`height?` | `number` | The initial height. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2292](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2292) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`hiddenTitle?` | `boolean` | If`true`, sets the window title to be hidden on macOS. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2381](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2381) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`javascriptDisabled?` | `boolean` | Whether we should disable JavaScript code execution on the webview or not. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2463](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2463) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`maxHeight?` | `number` | The maximum height. Only applies if`maxWidth`is also set. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2300](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2300) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`maxWidth?` | `number` | The maximum width. Only applies if`maxHeight`is also set. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2298](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2298) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`maximizable?` | `boolean` | Whether the window’s native maximize button is enabled or not. Defaults to`true`. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2392](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2392) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`maximized?` | `boolean` | Whether the window should be maximized upon creation or not. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2333](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2333) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`minHeight?` | `number` | The minimum height. Only applies if`minWidth`is also set. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2296](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2296) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`minWidth?` | `number` | The minimum width. Only applies if`minHeight`is also set. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2294](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2294) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`minimizable?` | `boolean` | Whether the window’s native minimize button is enabled or not. Defaults to`true`. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2396](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2396) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`parent?` | `string`|[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)|[`WebviewWindow`](https://v2.tauri.app/reference/javascript/api/namespacewebviewwindow/#webviewwindow) | Sets a parent to the window to be created. Can be either a[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)or a label of the window. Platform-specific -Windows: This sets the passed parent as an owner window to the window to be created. From[MSDN owned windows docs](https://docs.microsoft.com/en-us/windows/win32/winmsg/window-features#owned-windows): - An owned window is always above its owner in the z-order. - The system automatically destroys an owned window when its owner is destroyed. - An owned window is hidden when its owner is minimized. -Linux: This makes the new window transient for parent, see[https://docs.gtk.org/gtk3/method.Window.set_transient_for.html](https://docs.gtk.org/gtk3/method.Window.set_transient_for.html)-macOS: This adds the window as a child of parent, see[https://developer.apple.com/documentation/appkit/nswindow/1419152-addchildwindow?language=objc](https://developer.apple.com/documentation/appkit/nswindow/1419152-addchildwindow?language=objc) | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2414](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2414) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`preventOverflow?` | `boolean`|`PreventOverflowMargin` | Prevent the window from overflowing the working area (e.g. monitor size - taskbar size) on creation, which means the window size will be limited to`monitor size - taskbar size`Can either be set to`true`or to a PreventOverflowMargin object to set an additional margin that should be considered to determine the working area (in this case the window size will be limited to`monitor size - taskbar size - margin`)NOTE: The overflow check is only performed on window creation, resizes can still overflow Platform-specific -iOS / Android:Unsupported. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2315](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2315) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`resizable?` | `boolean` | Whether the window is resizable or not. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2317](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2317) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`shadow?` | `boolean` | Whether or not the window has shadow. Platform-specific -Windows:-`false`has no effect on decorated window, shadows are always ON. -`true`will make undecorated window have a 1px white border, and on Windows 11, it will have a rounded corners. -Linux:Unsupported.Since2.0.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2359](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2359) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`skipTaskbar?` | `boolean` | Whether or not the window icon should be added to the taskbar. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2345](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2345) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`tabbingIdentifier?` | `string` | Defines the window[tabbing identifier](https://developer.apple.com/documentation/appkit/nswindow/1644704-tabbingidentifier)on macOS. Windows with the same tabbing identifier will be grouped together. If the tabbing identifier is not set, automatic tabbing will be disabled. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2388](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2388) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`theme?` | [`Theme`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme-2) | The initial window theme. Defaults to the system theme. Only implemented on Windows and macOS 10.14+. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2365](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2365) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`title?` | `string` | Window title. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2319](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2319) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`titleBarStyle?` | [`TitleBarStyle`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#titlebarstyle-1) | The style of the macOS title bar. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2369](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2369) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`trafficLightPosition?` | [`LogicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#logicalposition) | The position of the window controls on macOS. Requires`titleBarStyle: 'overlay'`and`decorations: true`.Since2.4.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2377](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2377) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`transparent?` | `boolean` | Whether the window is transparent or not. Note that on`macOS`this requires the`macos-private-api`feature flag, enabled under`tauri.conf.json > app > macOSPrivateApi`. WARNING: Using private APIs on`macOS`prevents your application from being accepted to the`App Store`. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2331](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2331) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`visible?` | `boolean` | Whether the window should be immediately visible upon creation or not. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2335](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2335) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`visibleOnAllWorkspaces?` | `boolean` | Whether the window should be visible on all workspaces or virtual desktops. Platform-specific -Windows / iOS / Android:Unsupported.Since2.0.0 | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2423](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2423) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`width?` | `number` | The initial width. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2290](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2290) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`windowEffects?` | [`Effects`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#effects) | Window effects. Requires the window to be transparent. Platform-specific: -Windows: If using decorations or shadows, you may want to try this workaround[https://github.com/tauri-apps/tao/issues/72#issuecomment-975607891](https://github.com/tauri-apps/tao/issues/72#issuecomment-975607891)-Linux: Unsupported | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2434](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2434) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`x?` | `number` | The initial vertical position. Only applies if`y`is also set. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2286](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2286) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`y?` | `number` | The initial horizontal position. Only applies if`x`is also set. | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2288](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2288) |

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [WindowSizeConstraints](https://v2.tauri.app/reference/javascript/api/namespacewindow/#windowsizeconstraints)

#### [Properties](https://v2.tauri.app/reference/javascript/api/namespacewindow/#properties-7)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`maxHeight?` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L197](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L197) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`maxWidth?` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L196](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L196) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`minHeight?` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L195](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L195) |
| [](https://v2.tauri.app/reference/javascript/api/namespacewindow/)`minWidth?` | `number` | Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L194](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L194) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/api/namespacewindow/#type-aliases)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [CursorIcon](https://v2.tauri.app/reference/javascript/api/namespacewindow/#cursoricon)

```ts
type CursorIcon:  | "default"  | "crosshair"  | "hand"  | "arrow"  | "move"  | "text"  | "wait"  | "help"  | "progress"  | "notAllowed"  | "contextMenu"  | "cell"  | "verticalText"  | "alias"  | "copy"  | "noDrop"  | "grab"  | "grabbing"  | "allScroll"  | "zoomIn"  | "zoomOut"  | "eResize"  | "nResize"  | "neResize"  | "nwResize"  | "sResize"  | "seResize"  | "swResize"  | "wResize"  | "ewResize"  | "nsResize"  | "neswResize"  | "nwseResize"  | "colResize"  | "rowResize";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L129](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L129)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [Theme](https://v2.tauri.app/reference/javascript/api/namespacewindow/#theme-1)

```ts
type Theme: "light" | "dark";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L63](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L63)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [TitleBarStyle](https://v2.tauri.app/reference/javascript/api/namespacewindow/#titlebarstyle)

```ts
type TitleBarStyle: "visible" | "transparent" | "overlay";
```

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L64](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L64)

## [Functions](https://v2.tauri.app/reference/javascript/api/namespacewindow/#functions)

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [availableMonitors()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#availablemonitors)

```ts
function availableMonitors(): Promise<Monitor[]>
```

Returns the list of all the monitors available on the system.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewindow/#returns-88)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Monitor`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#monitor)[]>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacewindow/#example-77)

```typescript
import { availableMonitors } from '@tauri-apps/api/window';const monitors = await availableMonitors();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-15)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2554](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2554)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [currentMonitor()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#currentmonitor)

```ts
function currentMonitor(): Promise<Monitor | null>
```

Returns the monitor on which the window currently resides.
Returns`null`if current monitor can’t be detected.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewindow/#returns-89)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Monitor`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#monitor)|`null`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacewindow/#example-78)

```typescript
import { currentMonitor } from '@tauri-apps/api/window';const monitor = await currentMonitor();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-16)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2504](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2504)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [cursorPosition()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#cursorposition)

```ts
function cursorPosition(): Promise<PhysicalPosition>
```

Get the cursor position relative to the top-left hand corner of the desktop.

Note that the top-left hand corner of the desktop is not necessarily the same as the screen.
If the user uses a desktop with multiple monitors,
the top-left hand corner of the desktop is the top-left hand corner of the main monitor on Windows and macOS
or the top-left of the leftmost monitor on X11.

The coordinates can be negative if the top-left hand corner of the window is outside of the visible screen region.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewindow/#returns-90)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PhysicalPosition`](https://v2.tauri.app/reference/javascript/api/namespacedpi/#physicalposition)>

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2570](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2570)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [getAllWindows()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#getallwindows)

```ts
function getAllWindows(): Promise<Window[]>
```

Gets a list of instances of`Window`for all available windows.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewindow/#returns-91)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)[]>

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-17)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L228](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L228)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [getCurrentWindow()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#getcurrentwindow)

```ts
function getCurrentWindow(): Window
```

Get an instance of`Window`for the current window.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewindow/#returns-92)

[`Window`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#window)

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-18)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L216](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L216)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [monitorFromPoint()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#monitorfrompoint)

```ts
function monitorFromPoint(x, y): Promise<Monitor | null>
```

Returns the monitor that contains the given point. Returns`null`if can’t find any.

#### [Parameters](https://v2.tauri.app/reference/javascript/api/namespacewindow/#parameters-51)

| Parameter | Type |
| --- | --- |
| `x` | `number` |
| `y` | `number` |

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewindow/#returns-93)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Monitor`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#monitor)|`null`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacewindow/#example-79)

```typescript
import { monitorFromPoint } from '@tauri-apps/api/window';const monitor = await monitorFromPoint(100.0, 200.0);
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-19)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2537](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2537)

---

[](https://v2.tauri.app/reference/javascript/api/namespacewindow/)

### [primaryMonitor()](https://v2.tauri.app/reference/javascript/api/namespacewindow/#primarymonitor)

```ts
function primaryMonitor(): Promise<Monitor | null>
```

Returns the primary monitor of the system.
Returns`null`if it can’t identify any monitor as a primary one.

#### [Returns](https://v2.tauri.app/reference/javascript/api/namespacewindow/#returns-94)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Monitor`](https://v2.tauri.app/reference/javascript/api/namespacewindow/#monitor)|`null`>

#### [Example](https://v2.tauri.app/reference/javascript/api/namespacewindow/#example-80)

```typescript
import { primaryMonitor } from '@tauri-apps/api/window';const monitor = await primaryMonitor();
```

#### [Since](https://v2.tauri.app/reference/javascript/api/namespacewindow/#since-20)

1.0.0

Source:[https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2521](https://github.com/tauri-apps/tauri/blob/dev/packages/api/src/window.ts#L2521)