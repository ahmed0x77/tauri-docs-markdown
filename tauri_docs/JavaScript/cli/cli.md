# https://v2.tauri.app/reference/javascript/cli/

# @tauri-apps/plugin-cli

Parse arguments from your Command Line Interface.

## [Interfaces](https://v2.tauri.app/reference/javascript/cli/#interfaces)

[](https://v2.tauri.app/reference/javascript/cli/)

### [ArgMatch](https://v2.tauri.app/reference/javascript/cli/#argmatch)

#### [Since](https://v2.tauri.app/reference/javascript/cli/#since)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/cli/#properties)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/cli/)`occurrences` | `number` | Number of occurrences | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L26](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L26) |
| [](https://v2.tauri.app/reference/javascript/cli/)`value` | `null`|`string`|`boolean`|`string`[] | string if takes value boolean if flag string[] or null if takes multiple values | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L22](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L22) |

---

[](https://v2.tauri.app/reference/javascript/cli/)

### [CliMatches](https://v2.tauri.app/reference/javascript/cli/#climatches)

#### [Since](https://v2.tauri.app/reference/javascript/cli/#since-1)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/cli/#properties-1)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/cli/)`args` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,[`ArgMatch`](https://v2.tauri.app/reference/javascript/cli/#argmatch)> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L41](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L41) |
| [](https://v2.tauri.app/reference/javascript/cli/)`subcommand` | `null`|[`SubcommandMatch`](https://v2.tauri.app/reference/javascript/cli/#subcommandmatch) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L42](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L42) |

---

[](https://v2.tauri.app/reference/javascript/cli/)

### [SubcommandMatch](https://v2.tauri.app/reference/javascript/cli/#subcommandmatch)

#### [Since](https://v2.tauri.app/reference/javascript/cli/#since-2)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/cli/#properties-2)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/cli/)`matches` | [`CliMatches`](https://v2.tauri.app/reference/javascript/cli/#climatches) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L34](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L34) |
| [](https://v2.tauri.app/reference/javascript/cli/)`name` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L33](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L33) |

## [Functions](https://v2.tauri.app/reference/javascript/cli/#functions)

[](https://v2.tauri.app/reference/javascript/cli/)

### [getMatches()](https://v2.tauri.app/reference/javascript/cli/#getmatches)

```ts
function getMatches(): Promise<CliMatches>
```

Parse the arguments provided to the current process and get the matches using the configuration defined[`tauri.cli`](https://tauri.app/v1/api/config/#tauriconfig.cli)in`tauri.conf.json`

#### [Returns](https://v2.tauri.app/reference/javascript/cli/#returns)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`CliMatches`](https://v2.tauri.app/reference/javascript/cli/#climatches)>

#### [Example](https://v2.tauri.app/reference/javascript/cli/#example)

```typescript
import { getMatches } from '@tauri-apps/plugin-cli';const matches = await getMatches();if (matches.subcommand?.name === 'run') {  // `./your-app run $ARGS` was executed  const args = matches.subcommand?.matches.args  if ('debug' in args) {    // `./your-app run --debug` was executed  }} else {  const args = matches.args  // `./your-app $ARGS` was executed}
```

#### [Since](https://v2.tauri.app/reference/javascript/cli/#since-3)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L66](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/cli/guest-js/index.ts#L66)