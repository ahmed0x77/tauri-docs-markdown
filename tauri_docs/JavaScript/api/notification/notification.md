# https://v2.tauri.app/reference/javascript/notification/

# @tauri-apps/plugin-notification

Send toast notifications (brief auto-expiring OS window element) to your user.
Can also be used with the Notification Web API.

## [Enumerations](https://v2.tauri.app/reference/javascript/notification/#enumerations)

[](https://v2.tauri.app/reference/javascript/notification/)

### [Importance](https://v2.tauri.app/reference/javascript/notification/#importance)

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/notification/#enumeration-members)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Default](https://v2.tauri.app/reference/javascript/notification/#default)

```ts
Default: 3;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L293](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L293)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [High](https://v2.tauri.app/reference/javascript/notification/#high)

```ts
High: 4;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L294](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L294)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Low](https://v2.tauri.app/reference/javascript/notification/#low)

```ts
Low: 2;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L292](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L292)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Min](https://v2.tauri.app/reference/javascript/notification/#min)

```ts
Min: 1;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L291](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L291)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [None](https://v2.tauri.app/reference/javascript/notification/#none)

```ts
None: 0;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L290](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L290)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [ScheduleEvery](https://v2.tauri.app/reference/javascript/notification/#scheduleevery)

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/notification/#enumeration-members-1)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Day](https://v2.tauri.app/reference/javascript/notification/#day)

```ts
Day: "day";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L165](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L165)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Hour](https://v2.tauri.app/reference/javascript/notification/#hour)

```ts
Hour: "hour";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L166](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L166)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Minute](https://v2.tauri.app/reference/javascript/notification/#minute)

```ts
Minute: "minute";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L167](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L167)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Month](https://v2.tauri.app/reference/javascript/notification/#month)

```ts
Month: "month";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L162](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L162)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Second](https://v2.tauri.app/reference/javascript/notification/#second)

```ts
Second: "second";
```

Not supported on iOS.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L171](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L171)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [TwoWeeks](https://v2.tauri.app/reference/javascript/notification/#twoweeks)

```ts
TwoWeeks: "twoWeeks";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L163](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L163)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Week](https://v2.tauri.app/reference/javascript/notification/#week)

```ts
Week: "week";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L164](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L164)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Year](https://v2.tauri.app/reference/javascript/notification/#year)

```ts
Year: "year";
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L161](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L161)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [Visibility](https://v2.tauri.app/reference/javascript/notification/#visibility)

#### [Enumeration Members](https://v2.tauri.app/reference/javascript/notification/#enumeration-members-2)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Private](https://v2.tauri.app/reference/javascript/notification/#private)

```ts
Private: 0;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L299](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L299)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Public](https://v2.tauri.app/reference/javascript/notification/#public)

```ts
Public: 1;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L300](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L300)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [Secret](https://v2.tauri.app/reference/javascript/notification/#secret)

```ts
Secret: -1;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L298](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L298)

## [Classes](https://v2.tauri.app/reference/javascript/notification/#classes)

[](https://v2.tauri.app/reference/javascript/notification/)

### [Schedule](https://v2.tauri.app/reference/javascript/notification/#schedule)

#### [Constructors](https://v2.tauri.app/reference/javascript/notification/#constructors)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [new Schedule()](https://v2.tauri.app/reference/javascript/notification/#new-schedule)

```ts
new Schedule(): Schedule
```

[`Schedule`](https://v2.tauri.app/reference/javascript/notification/#schedule)

#### [Properties](https://v2.tauri.app/reference/javascript/notification/#properties)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/notification/)`at` | `undefined`|`object` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L175](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L175) |
| [](https://v2.tauri.app/reference/javascript/notification/)`every` | `undefined`|`object` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L190](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L190) |
| [](https://v2.tauri.app/reference/javascript/notification/)`interval` | `undefined`|`object` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L183](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L183) |

#### [Methods](https://v2.tauri.app/reference/javascript/notification/#methods)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [at()](https://v2.tauri.app/reference/javascript/notification/#at)

```ts
static at(   date,   repeating,   allowWhileIdle): Schedule
```

| Parameter | Type | Default value |
| --- | --- | --- |
| `date` | [`Date`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Date) | `undefined` |
| `repeating` | `boolean` | `false` |
| `allowWhileIdle` | `boolean` | `false` |

[`Schedule`](https://v2.tauri.app/reference/javascript/notification/#schedule)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L198](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L198)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [every()](https://v2.tauri.app/reference/javascript/notification/#every)

```ts
static every(   kind,   count,   allowWhileIdle): Schedule
```

| Parameter | Type | Default value |
| --- | --- | --- |
| `kind` | [`ScheduleEvery`](https://v2.tauri.app/reference/javascript/notification/#scheduleevery) | `undefined` |
| `count` | `number` | `undefined` |
| `allowWhileIdle` | `boolean` | `false` |

[`Schedule`](https://v2.tauri.app/reference/javascript/notification/#schedule)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L217](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L217)

[](https://v2.tauri.app/reference/javascript/notification/)

##### [interval()](https://v2.tauri.app/reference/javascript/notification/#interval)

```ts
static interval(interval, allowWhileIdle): Schedule
```

| Parameter | Type | Default value |
| --- | --- | --- |
| `interval` | [`ScheduleInterval`](https://v2.tauri.app/reference/javascript/notification/#scheduleinterval) | `undefined` |
| `allowWhileIdle` | `boolean` | `false` |

[`Schedule`](https://v2.tauri.app/reference/javascript/notification/#schedule)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L206](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L206)

## [Interfaces](https://v2.tauri.app/reference/javascript/notification/#interfaces)

[](https://v2.tauri.app/reference/javascript/notification/)

### [Action](https://v2.tauri.app/reference/javascript/notification/#action)

#### [Properties](https://v2.tauri.app/reference/javascript/notification/#properties-1)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/notification/)`destructive?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L245](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L245) |
| [](https://v2.tauri.app/reference/javascript/notification/)`foreground?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L244](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L244) |
| [](https://v2.tauri.app/reference/javascript/notification/)`id` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L241](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L241) |
| [](https://v2.tauri.app/reference/javascript/notification/)`input?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L246](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L246) |
| [](https://v2.tauri.app/reference/javascript/notification/)`inputButtonTitle?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L247](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L247) |
| [](https://v2.tauri.app/reference/javascript/notification/)`inputPlaceholder?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L248](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L248) |
| [](https://v2.tauri.app/reference/javascript/notification/)`requiresAuthentication?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L243](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L243) |
| [](https://v2.tauri.app/reference/javascript/notification/)`title` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L242](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L242) |

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [ActionType](https://v2.tauri.app/reference/javascript/notification/#actiontype)

#### [Properties](https://v2.tauri.app/reference/javascript/notification/#properties-2)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/notification/)`actions` | [`Action`](https://v2.tauri.app/reference/javascript/notification/#action)[] | The list of associated actions | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L259](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L259) |
| [](https://v2.tauri.app/reference/javascript/notification/)`allowInCarPlay?` | `boolean` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L262](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L262) |
| [](https://v2.tauri.app/reference/javascript/notification/)`customDismissAction?` | `boolean` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L261](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L261) |
| [](https://v2.tauri.app/reference/javascript/notification/)`hiddenPreviewsBodyPlaceholder?` | `string` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L260](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L260) |
| [](https://v2.tauri.app/reference/javascript/notification/)`hiddenPreviewsShowSubtitle?` | `boolean` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L264](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L264) |
| [](https://v2.tauri.app/reference/javascript/notification/)`hiddenPreviewsShowTitle?` | `boolean` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L263](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L263) |
| [](https://v2.tauri.app/reference/javascript/notification/)`id` | `string` | The identifier of this action type | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L255](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L255) |

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [ActiveNotification](https://v2.tauri.app/reference/javascript/notification/#activenotification)

#### [Properties](https://v2.tauri.app/reference/javascript/notification/#properties-3)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/notification/)`actionTypeId?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L284](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L284) |
| [](https://v2.tauri.app/reference/javascript/notification/)`attachments` | [`Attachment`](https://v2.tauri.app/reference/javascript/notification/#attachment)[] | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L283](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L283) |
| [](https://v2.tauri.app/reference/javascript/notification/)`body?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L278](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L278) |
| [](https://v2.tauri.app/reference/javascript/notification/)`data` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,`string`> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L281](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L281) |
| [](https://v2.tauri.app/reference/javascript/notification/)`extra` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,`unknown`> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L282](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L282) |
| [](https://v2.tauri.app/reference/javascript/notification/)`group?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L279](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L279) |
| [](https://v2.tauri.app/reference/javascript/notification/)`groupSummary` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L280](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L280) |
| [](https://v2.tauri.app/reference/javascript/notification/)`id` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L275](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L275) |
| [](https://v2.tauri.app/reference/javascript/notification/)`schedule?` | [`Schedule`](https://v2.tauri.app/reference/javascript/notification/#schedule) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L285](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L285) |
| [](https://v2.tauri.app/reference/javascript/notification/)`sound?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L286](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L286) |
| [](https://v2.tauri.app/reference/javascript/notification/)`tag?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L276](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L276) |
| [](https://v2.tauri.app/reference/javascript/notification/)`title?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L277](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L277) |

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [Attachment](https://v2.tauri.app/reference/javascript/notification/#attachment)

Attachment of a notification.

#### [Properties](https://v2.tauri.app/reference/javascript/notification/#properties-4)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/notification/)`id` | `string` | Attachment identifier. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L235](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L235) |
| [](https://v2.tauri.app/reference/javascript/notification/)`url` | `string` | Attachment URL. Accepts the`asset`and`file`protocols. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L237](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L237) |

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [Channel](https://v2.tauri.app/reference/javascript/notification/#channel)

#### [Properties](https://v2.tauri.app/reference/javascript/notification/#properties-5)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/notification/)`description?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L306](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L306) |
| [](https://v2.tauri.app/reference/javascript/notification/)`id` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L304](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L304) |
| [](https://v2.tauri.app/reference/javascript/notification/)`importance?` | [`Importance`](https://v2.tauri.app/reference/javascript/notification/#importance) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L311](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L311) |
| [](https://v2.tauri.app/reference/javascript/notification/)`lightColor?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L309](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L309) |
| [](https://v2.tauri.app/reference/javascript/notification/)`lights?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L308](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L308) |
| [](https://v2.tauri.app/reference/javascript/notification/)`name` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L305](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L305) |
| [](https://v2.tauri.app/reference/javascript/notification/)`sound?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L307](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L307) |
| [](https://v2.tauri.app/reference/javascript/notification/)`vibration?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L310](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L310) |
| [](https://v2.tauri.app/reference/javascript/notification/)`visibility?` | [`Visibility`](https://v2.tauri.app/reference/javascript/notification/#visibility) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L312](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L312) |

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [Options](https://v2.tauri.app/reference/javascript/notification/#options)

Options to send a notification.

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/notification/#properties-6)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/notification/)`actionTypeId?` | `string` | Defines an action type for this notification. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L62](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L62) |
| [](https://v2.tauri.app/reference/javascript/notification/)`attachments?` | [`Attachment`](https://v2.tauri.app/reference/javascript/notification/#attachment)[] | Notification attachments. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L110](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L110) |
| [](https://v2.tauri.app/reference/javascript/notification/)`autoCancel?` | `boolean` | Automatically cancel the notification when the user clicks on it. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L126](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L126) |
| [](https://v2.tauri.app/reference/javascript/notification/)`body?` | `string` | Optional notification body. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L44](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L44) |
| [](https://v2.tauri.app/reference/javascript/notification/)`channelId?` | `string` | Identifier of the[Channel](https://v2.tauri.app/reference/javascript/notification/#channel)that deliveres this notification. If the channel does not exist, the notification won’t fire. Make sure the channel exists with listChannels and[createChannel](https://v2.tauri.app/reference/javascript/notification/#createchannel). | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L36](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L36) |
| [](https://v2.tauri.app/reference/javascript/notification/)`extra?` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,`unknown`> | Extra payload to store in the notification. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L114](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L114) |
| [](https://v2.tauri.app/reference/javascript/notification/)`group?` | `string` | Identifier used to group multiple notifications.[https://developer.apple.com/documentation/usernotifications/unmutablenotificationcontent/1649872-threadidentifier](https://developer.apple.com/documentation/usernotifications/unmutablenotificationcontent/1649872-threadidentifier) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L68](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L68) |
| [](https://v2.tauri.app/reference/javascript/notification/)`groupSummary?` | `boolean` | Instructs the system that this notification is the summary of a group on Android. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L72](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L72) |
| [](https://v2.tauri.app/reference/javascript/notification/)`icon?` | `string` | Notification icon. On Android the icon must be placed in the app’s`res/drawable`folder. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L96](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L96) |
| [](https://v2.tauri.app/reference/javascript/notification/)`iconColor?` | `string` | Icon color on Android. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L106](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L106) |
| [](https://v2.tauri.app/reference/javascript/notification/)`id?` | `number` | The notification identifier to reference this object later. Must be a 32-bit integer. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L29](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L29) |
| [](https://v2.tauri.app/reference/javascript/notification/)`inboxLines?` | `string`[] | List of lines to add to the notification. Changes the notification style to inbox. Cannot be used with`largeBody`. Only supports up to 5 lines. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L90](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L90) |
| [](https://v2.tauri.app/reference/javascript/notification/)`largeBody?` | `string` | Multiline text. Changes the notification style to big text. Cannot be used with`inboxLines`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L54](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L54) |
| [](https://v2.tauri.app/reference/javascript/notification/)`largeIcon?` | `string` | Notification large icon (Android). The icon must be placed in the app’s`res/drawable`folder. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L102](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L102) |
| [](https://v2.tauri.app/reference/javascript/notification/)`number?` | `number` | Sets the number of items this notification represents on Android. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L138](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L138) |
| [](https://v2.tauri.app/reference/javascript/notification/)`ongoing?` | `boolean` | If true, the notification cannot be dismissed by the user on Android. An application service must manage the dismissal of the notification. It is typically used to indicate a background task that is pending (e.g. a file download) or the user is engaged with (e.g. playing music). | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L122](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L122) |
| [](https://v2.tauri.app/reference/javascript/notification/)`schedule?` | [`Schedule`](https://v2.tauri.app/reference/javascript/notification/#schedule) | Schedule this notification to fire on a later time or a fixed interval. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L48](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L48) |
| [](https://v2.tauri.app/reference/javascript/notification/)`silent?` | `boolean` | Changes the notification presentation to be silent on iOS (no badge, no sound, not listed). | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L130](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L130) |
| [](https://v2.tauri.app/reference/javascript/notification/)`sound?` | `string` | The sound resource name or file path for the notification. Platform specific behavior: - On macOS: use system sounds (e.g., “Ping”, “Blow”) or sound files in the app bundle - On Linux: use XDG theme sounds (e.g., “message-new-instant”) or file paths - On Windows: use file paths to sound files (.wav format) - On Mobile: use resource names | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L82](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L82) |
| [](https://v2.tauri.app/reference/javascript/notification/)`summary?` | `string` | Detail text for the notification with`largeBody`,`inboxLines`or`groupSummary`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L58](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L58) |
| [](https://v2.tauri.app/reference/javascript/notification/)`title` | `string` | Notification title. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L40](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L40) |
| [](https://v2.tauri.app/reference/javascript/notification/)`visibility?` | [`Visibility`](https://v2.tauri.app/reference/javascript/notification/#visibility) | Notification visibility. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L134](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L134) |

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [PendingNotification](https://v2.tauri.app/reference/javascript/notification/#pendingnotification)

#### [Properties](https://v2.tauri.app/reference/javascript/notification/#properties-7)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/notification/)`body?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L270](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L270) |
| [](https://v2.tauri.app/reference/javascript/notification/)`id` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L268](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L268) |
| [](https://v2.tauri.app/reference/javascript/notification/)`schedule` | [`Schedule`](https://v2.tauri.app/reference/javascript/notification/#schedule) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L271](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L271) |
| [](https://v2.tauri.app/reference/javascript/notification/)`title?` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L269](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L269) |

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [ScheduleInterval](https://v2.tauri.app/reference/javascript/notification/#scheduleinterval)

#### [Properties](https://v2.tauri.app/reference/javascript/notification/#properties-8)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/notification/)`day?` | `number` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L144](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L144) |
| [](https://v2.tauri.app/reference/javascript/notification/)`hour?` | `number` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L155](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L155) |
| [](https://v2.tauri.app/reference/javascript/notification/)`minute?` | `number` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L156](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L156) |
| [](https://v2.tauri.app/reference/javascript/notification/)`month?` | `number` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L143](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L143) |
| [](https://v2.tauri.app/reference/javascript/notification/)`second?` | `number` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L157](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L157) |
| [](https://v2.tauri.app/reference/javascript/notification/)`weekday?` | `number` | 1 - Sunday 2 - Monday 3 - Tuesday 4 - Wednesday 5 - Thursday 6 - Friday 7 - Saturday | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L154](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L154) |
| [](https://v2.tauri.app/reference/javascript/notification/)`year?` | `number` | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L142](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L142) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/notification/#type-aliases)

[](https://v2.tauri.app/reference/javascript/notification/)

### [PermissionState](https://v2.tauri.app/reference/javascript/notification/#permissionstate)

```ts
type PermissionState: "granted" | "denied" | "prompt" | "prompt-with-rationale";
```

Source: undefined

## [Functions](https://v2.tauri.app/reference/javascript/notification/#functions)

[](https://v2.tauri.app/reference/javascript/notification/)

### [active()](https://v2.tauri.app/reference/javascript/notification/#active)

```ts
function active(): Promise<ActiveNotification[]>
```

Retrieves the list of active notifications.

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-4)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`ActiveNotification`](https://v2.tauri.app/reference/javascript/notification/#activenotification)[]>

A promise resolving to the list of active notifications.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example)

```typescript
import { active } from '@tauri-apps/plugin-notification';const activeNotifications = await active();
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-1)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L465](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L465)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [cancel()](https://v2.tauri.app/reference/javascript/notification/#cancel)

```ts
function cancel(notifications): Promise<void>
```

Cancels the pending notifications with the given list of identifiers.

#### [Parameters](https://v2.tauri.app/reference/javascript/notification/#parameters-3)

| Parameter | Type |
| --- | --- |
| `notifications` | `number`[] |

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-5)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-1)

```typescript
import { cancel } from '@tauri-apps/plugin-notification';await cancel([-34234, 23432, 4311]);
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-2)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L431](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L431)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [cancelAll()](https://v2.tauri.app/reference/javascript/notification/#cancelall)

```ts
function cancelAll(): Promise<void>
```

Cancels all pending notifications.

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-6)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-2)

```typescript
import { cancelAll } from '@tauri-apps/plugin-notification';await cancelAll();
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-3)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L448](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L448)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [channels()](https://v2.tauri.app/reference/javascript/notification/#channels)

```ts
function channels(): Promise<Channel[]>
```

Retrieves the list of notification channels.

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-7)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Channel`](https://v2.tauri.app/reference/javascript/notification/#channel)[]>

A promise resolving to the list of notification channels.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-3)

```typescript
import { channels } from '@tauri-apps/plugin-notification';const notificationChannels = await channels();
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-4)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L559](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L559)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [createChannel()](https://v2.tauri.app/reference/javascript/notification/#createchannel)

```ts
function createChannel(channel): Promise<void>
```

Creates a notification channel.

#### [Parameters](https://v2.tauri.app/reference/javascript/notification/#parameters-4)

| Parameter | Type |
| --- | --- |
| `channel` | [`Channel`](https://v2.tauri.app/reference/javascript/notification/#channel) |

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-8)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-4)

```typescript
import { createChannel, Importance, Visibility } from '@tauri-apps/plugin-notification';await createChannel({  id: 'new-messages',  name: 'New Messages',  lights: true,  vibration: true,  importance: Importance.Default,  visibility: Visibility.Private});
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-5)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L525](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L525)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [isPermissionGranted()](https://v2.tauri.app/reference/javascript/notification/#ispermissiongranted)

```ts
function isPermissionGranted(): Promise<boolean>
```

Checks if the permission to send notifications is granted.

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-9)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-5)

```typescript
import { isPermissionGranted } from '@tauri-apps/plugin-notification';const permissionGranted = await isPermissionGranted();
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-6)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L325](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L325)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [onAction()](https://v2.tauri.app/reference/javascript/notification/#onaction)

```ts
function onAction(cb): Promise<PluginListener>
```

#### [Parameters](https://v2.tauri.app/reference/javascript/notification/#parameters-5)

| Parameter | Type |
| --- | --- |
| `cb` | (`notification`) =>`void` |

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-10)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`PluginListener`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L569](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L569)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [onNotificationReceived()](https://v2.tauri.app/reference/javascript/notification/#onnotificationreceived)

```ts
function onNotificationReceived(cb): Promise<PluginListener>
```

#### [Parameters](https://v2.tauri.app/reference/javascript/notification/#parameters-6)

| Parameter | Type |
| --- | --- |
| `cb` | (`notification`) =>`void` |

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-11)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`PluginListener`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L563](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L563)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [pending()](https://v2.tauri.app/reference/javascript/notification/#pending)

```ts
function pending(): Promise<PendingNotification[]>
```

Retrieves the list of pending notifications.

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-12)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`PendingNotification`](https://v2.tauri.app/reference/javascript/notification/#pendingnotification)[]>

A promise resolving to the list of pending notifications.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-6)

```typescript
import { pending } from '@tauri-apps/plugin-notification';const pendingNotifications = await pending();
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-7)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L414](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L414)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [registerActionTypes()](https://v2.tauri.app/reference/javascript/notification/#registeractiontypes)

```ts
function registerActionTypes(types): Promise<void>
```

Register actions that are performed when the user clicks on the notification.

#### [Parameters](https://v2.tauri.app/reference/javascript/notification/#parameters-7)

| Parameter | Type |
| --- | --- |
| `types` | [`ActionType`](https://v2.tauri.app/reference/javascript/notification/#actiontype)[] |

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-13)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-7)

```typescript
import { registerActionTypes } from '@tauri-apps/plugin-notification';await registerActionTypes([{  id: 'tauri',  actions: [{    id: 'my-action',    title: 'Settings'  }]}])
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-8)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L397](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L397)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [removeActive()](https://v2.tauri.app/reference/javascript/notification/#removeactive)

```ts
function removeActive(notifications): Promise<void>
```

Removes the active notifications with the given list of identifiers.

#### [Parameters](https://v2.tauri.app/reference/javascript/notification/#parameters-8)

| Parameter | Type |
| --- | --- |
| `notifications` | `object`[] |

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-14)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-8)

```typescript
import { cancel } from '@tauri-apps/plugin-notification';await cancel([-34234, 23432, 4311])
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-9)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L482](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L482)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [removeAllActive()](https://v2.tauri.app/reference/javascript/notification/#removeallactive)

```ts
function removeAllActive(): Promise<void>
```

Removes all active notifications.

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-15)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-9)

```typescript
import { removeAllActive } from '@tauri-apps/plugin-notification';await removeAllActive()
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-10)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L501](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L501)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [removeChannel()](https://v2.tauri.app/reference/javascript/notification/#removechannel)

```ts
function removeChannel(id): Promise<void>
```

Removes the channel with the given identifier.

#### [Parameters](https://v2.tauri.app/reference/javascript/notification/#parameters-9)

| Parameter | Type |
| --- | --- |
| `id` | `string` |

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-16)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-10)

```typescript
import { removeChannel } from '@tauri-apps/plugin-notification';await removeChannel();
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-11)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L542](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L542)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [requestPermission()](https://v2.tauri.app/reference/javascript/notification/#requestpermission)

```ts
function requestPermission(): Promise<NotificationPermission>
```

Requests the permission to send notifications.

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-17)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`NotificationPermission`>

A promise resolving to whether the user granted the permission or not.

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-11)

```typescript
import { isPermissionGranted, requestPermission } from '@tauri-apps/plugin-notification';let permissionGranted = await isPermissionGranted();if (!permissionGranted) {  const permission = await requestPermission();  permissionGranted = permission === 'granted';}
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-12)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L348](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L348)

---

[](https://v2.tauri.app/reference/javascript/notification/)

### [sendNotification()](https://v2.tauri.app/reference/javascript/notification/#sendnotification)

```ts
function sendNotification(options): void
```

Sends a notification to the user.

#### [Parameters](https://v2.tauri.app/reference/javascript/notification/#parameters-10)

| Parameter | Type |
| --- | --- |
| `options` | `string`|[`Options`](https://v2.tauri.app/reference/javascript/notification/#options) |

#### [Returns](https://v2.tauri.app/reference/javascript/notification/#returns-18)

`void`

#### [Example](https://v2.tauri.app/reference/javascript/notification/#example-12)

```typescript
import { isPermissionGranted, requestPermission, sendNotification } from '@tauri-apps/plugin-notification';let permissionGranted = await isPermissionGranted();if (!permissionGranted) {  const permission = await requestPermission();  permissionGranted = permission === 'granted';}if (permissionGranted) {  sendNotification('Tauri is awesome!');  sendNotification({ title: 'TAURI', body: 'Tauri is awesome!' });}
```

#### [Since](https://v2.tauri.app/reference/javascript/notification/#since-13)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L370](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/guest-js/index.ts#L370)