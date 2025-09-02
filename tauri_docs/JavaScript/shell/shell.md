# https://v2.tauri.app/reference/javascript/shell/

# @tauri-apps/plugin-shell

Access the system shell.
Allows you to spawn child processes and manage files and URLs using their default application.

## [Security](https://v2.tauri.app/reference/javascript/shell/#security)

This API has a scope configuration that forces you to restrict the programs and arguments that can be used.

### [Restricting access to the](https://v2.tauri.app/reference/javascript/shell/#restricting-access-to-the-open-api)[`open`](https://v2.tauri.app/reference/javascript/shell/#open)API

On the configuration object,`open: true`means that the[open](https://v2.tauri.app/reference/javascript/shell/#open)API can be used with any URL,
as the argument is validated with the`^((mailto:\w+)|(tel:\w+)|(https?://\w+)).+`regex.
You can change that regex by changing the boolean value to a string, e.g.`open: ^https://github.com/`.

### [Restricting access to the](https://v2.tauri.app/reference/javascript/shell/#restricting-access-to-the-command-apis)[`Command`](https://v2.tauri.app/reference/javascript/shell/#commando)APIs

The plugin permissions object has a`scope`field that defines an array of CLIs that can be used.
Each CLI is a configuration object`{ name: string, cmd: string, sidecar?: bool, args?: boolean | Arg[] }`.

* `name`: the unique identifier of the command, passed to the[Command.create function](https://v2.tauri.app/reference/javascript/shell/#create).
If it’s a sidecar, this must be the value defined on`tauri.conf.json > bundle > externalBin`.
* `cmd`: the program that is executed on this configuration. If it’s a sidecar, this value is ignored.
* `sidecar`: whether the object configures a sidecar or a system program.
* `args`: the arguments that can be passed to the program. By default no arguments are allowed.`true`means that any argument list is allowed.`false`means that no arguments are allowed.otherwise an array can be configured. Each item is either a string representing the fixed argument value
or a`{ validator: string }`that defines a regex validating the argument value.

#### [Example scope configuration](https://v2.tauri.app/reference/javascript/shell/#example-scope-configuration)

CLI:`git commit -m "the commit message"`

Capability:

```json
{  "permissions": [    {      "identifier": "shell:allow-execute",      "allow": [        {          "name": "run-git-commit",          "cmd": "git",          "args": ["commit", "-m", { "validator": "\\S+" }]        }      ]    }  ]}
```

Usage:

```typescript
import { Command } from '@tauri-apps/plugin-shell'Command.create('run-git-commit', ['commit', '-m', 'the commit message'])
```

Trying to execute any API with a program not configured on the scope results in a promise rejection due to denied access.

## [Classes](https://v2.tauri.app/reference/javascript/shell/#classes)

[](https://v2.tauri.app/reference/javascript/shell/)

### [Child](https://v2.tauri.app/reference/javascript/shell/#child)

#### [Since](https://v2.tauri.app/reference/javascript/shell/#since)

2.0.0

#### [Constructors](https://v2.tauri.app/reference/javascript/shell/#constructors)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [new Child()](https://v2.tauri.app/reference/javascript/shell/#new-child)

```ts
new Child(pid): Child
```

| Parameter | Type |
| --- | --- |
| `pid` | `number` |

[`Child`](https://v2.tauri.app/reference/javascript/shell/#child)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L301](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L301)

#### [Properties](https://v2.tauri.app/reference/javascript/shell/#properties)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/shell/)`pid` | `number` | The child process`pid`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L299](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L299) |

#### [Methods](https://v2.tauri.app/reference/javascript/shell/#methods)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [kill()](https://v2.tauri.app/reference/javascript/shell/#kill)

```ts
kill(): Promise<void>
```

Kills the child process.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L336](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L336)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [write()](https://v2.tauri.app/reference/javascript/shell/#write)

```ts
write(data): Promise<void>
```

Writes`data`to the`stdin`.

| Parameter | Type | Description |
| --- | --- | --- |
| `data` | [`IOPayload`](https://v2.tauri.app/reference/javascript/shell/#iopayload)|`number`[] | The message to write, either a string or a byte array. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

A promise indicating the success or failure of the operation.

```typescript
import { Command } from '@tauri-apps/plugin-shell';const command = Command.create('node');const child = await command.spawn();await child.write('message');await child.write([0, 1, 2, 3, 4, 5]);
```

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L322](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L322)

---

[](https://v2.tauri.app/reference/javascript/shell/)

### [Command<O>](https://v2.tauri.app/reference/javascript/shell/#commando)

The entry point for spawning child processes.
It emits the`close`and`error`events.

#### [Example](https://v2.tauri.app/reference/javascript/shell/#example-1)

```typescript
import { Command } from '@tauri-apps/plugin-shell';const command = Command.create('node');command.on('close', data => {  console.log(`command finished with code ${data.code} and signal ${data.signal}`)});command.on('error', error => console.error(`command error: "${error}"`));command.stdout.on('data', line => console.log(`command stdout: "${line}"`));command.stderr.on('data', line => console.log(`command stderr: "${line}"`));
const child = await command.spawn();console.log('pid:', child.pid);
```

#### [Since](https://v2.tauri.app/reference/javascript/shell/#since-3)

2.0.0

#### [Extends](https://v2.tauri.app/reference/javascript/shell/#extends)

* [`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere)<[`CommandEvents`](https://v2.tauri.app/reference/javascript/shell/#commandevents)>

#### [Type Parameters](https://v2.tauri.app/reference/javascript/shell/#type-parameters)

| Type Parameter |
| --- |
| `O`extends[`IOPayload`](https://v2.tauri.app/reference/javascript/shell/#iopayload) |

#### [Properties](https://v2.tauri.app/reference/javascript/shell/#properties-1)

| Property | Modifier | Type | Description | Defined in |
| --- | --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/shell/)`stderr` | `readonly` | [`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere)<[`OutputEvents`](https://v2.tauri.app/reference/javascript/shell/#outputeventso)<`O`>> | Event emitter for the`stderr`. Emits the`data`event. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L384](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L384) |
| [](https://v2.tauri.app/reference/javascript/shell/)`stdout` | `readonly` | [`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere)<[`OutputEvents`](https://v2.tauri.app/reference/javascript/shell/#outputeventso)<`O`>> | Event emitter for the`stdout`. Emits the`data`event. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L382](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L382) |

#### [Methods](https://v2.tauri.app/reference/javascript/shell/#methods-1)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [addListener()](https://v2.tauri.app/reference/javascript/shell/#addlistener)

```ts
addListener<N>(eventName, listener): this
```

Alias for`emitter.on(eventName, listener)`.

| Type Parameter |
| --- |
| `N`extendskeyof[`CommandEvents`](https://v2.tauri.app/reference/javascript/shell/#commandevents) |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

[`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere).[`addListener`](https://v2.tauri.app/reference/javascript/shell/#addlistener-1)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L118](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L118)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [execute()](https://v2.tauri.app/reference/javascript/shell/#execute)

```ts
execute(): Promise<ChildProcess<O>>
```

Executes the command as a child process, waiting for it to finish and collecting all of its output.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`ChildProcess`](https://v2.tauri.app/reference/javascript/shell/#childprocesso)<`O`>>

A promise resolving to the child process output.

```typescript
import { Command } from '@tauri-apps/plugin-shell';const output = await Command.create('echo', 'message').execute();assert(output.code === 0);assert(output.signal === null);assert(output.stdout === 'message');assert(output.stderr === '');
```

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L530](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L530)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [listenerCount()](https://v2.tauri.app/reference/javascript/shell/#listenercount)

```ts
listenerCount<N>(eventName): number
```

Returns the number of listeners listening to the event named`eventName`.

| Type Parameter |
| --- |
| `N`extendskeyof[`CommandEvents`](https://v2.tauri.app/reference/javascript/shell/#commandevents) |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |

`number`

2.0.0

[`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere).[`listenerCount`](https://v2.tauri.app/reference/javascript/shell/#listenercount-1)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L241](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L241)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [off()](https://v2.tauri.app/reference/javascript/shell/#off)

```ts
off<N>(eventName, listener): this
```

Removes the all specified listener from the listener array for the event eventName
Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extendskeyof[`CommandEvents`](https://v2.tauri.app/reference/javascript/shell/#commandevents) |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

[`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere).[`off`](https://v2.tauri.app/reference/javascript/shell/#off-1)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L186](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L186)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [on()](https://v2.tauri.app/reference/javascript/shell/#on)

```ts
on<N>(eventName, listener): this
```

Adds the`listener`function to the end of the listeners array for the
event named`eventName`. No checks are made to see if the`listener`has
already been added. Multiple calls passing the same combination of`eventName`and`listener`will result in the`listener`being added, and called, multiple
times.

Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extendskeyof[`CommandEvents`](https://v2.tauri.app/reference/javascript/shell/#commandevents) |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

[`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere).[`on`](https://v2.tauri.app/reference/javascript/shell/#on-1)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L147](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L147)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [once()](https://v2.tauri.app/reference/javascript/shell/#once)

```ts
once<N>(eventName, listener): this
```

Adds aone-time`listener`function for the event named`eventName`. The
next time`eventName`is triggered, this listener is removed and then invoked.

Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extendskeyof[`CommandEvents`](https://v2.tauri.app/reference/javascript/shell/#commandevents) |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

[`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere).[`once`](https://v2.tauri.app/reference/javascript/shell/#once-1)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L169](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L169)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [prependListener()](https://v2.tauri.app/reference/javascript/shell/#prependlistener)

```ts
prependListener<N>(eventName, listener): this
```

Adds the`listener`function to thebeginningof the listeners array for the
event named`eventName`. No checks are made to see if the`listener`has
already been added. Multiple calls passing the same combination of`eventName`and`listener`will result in the`listener`being added, and called, multiple
times.

Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extendskeyof[`CommandEvents`](https://v2.tauri.app/reference/javascript/shell/#commandevents) |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

[`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere).[`prependListener`](https://v2.tauri.app/reference/javascript/shell/#prependlistener-1)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L258](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L258)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [prependOnceListener()](https://v2.tauri.app/reference/javascript/shell/#prependoncelistener)

```ts
prependOnceListener<N>(eventName, listener): this
```

Adds aone-time`listener`function for the event named`eventName`to the_beginning_ of the listeners array. The next time`eventName`is triggered, this
listener is removed, and then invoked.

Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extendskeyof[`CommandEvents`](https://v2.tauri.app/reference/javascript/shell/#commandevents) |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

[`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere).[`prependOnceListener`](https://v2.tauri.app/reference/javascript/shell/#prependoncelistener-1)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L280](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L280)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [removeAllListeners()](https://v2.tauri.app/reference/javascript/shell/#removealllisteners)

```ts
removeAllListeners<N>(event?): this
```

Removes all listeners, or those of the specified eventName.

Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extendskeyof[`CommandEvents`](https://v2.tauri.app/reference/javascript/shell/#commandevents) |

| Parameter | Type |
| --- | --- |
| `event`? | `N` |

`this`

2.0.0

[`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere).[`removeAllListeners`](https://v2.tauri.app/reference/javascript/shell/#removealllisteners-1)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L206](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L206)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [removeListener()](https://v2.tauri.app/reference/javascript/shell/#removelistener)

```ts
removeListener<N>(eventName, listener): this
```

Alias for`emitter.off(eventName, listener)`.

| Type Parameter |
| --- |
| `N`extendskeyof[`CommandEvents`](https://v2.tauri.app/reference/javascript/shell/#commandevents) |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

[`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere).[`removeListener`](https://v2.tauri.app/reference/javascript/shell/#removelistener-1)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L130](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L130)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [spawn()](https://v2.tauri.app/reference/javascript/shell/#spawn)

```ts
spawn(): Promise<Child>
```

Executes the command as a child process, returning a handle to it.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Child`](https://v2.tauri.app/reference/javascript/shell/#child)>

A promise resolving to the child process handle.

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L479](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L479)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [create()](https://v2.tauri.app/reference/javascript/shell/#create)

Creates a command to execute the given program.

```typescript
import { Command } from '@tauri-apps/plugin-shell';const command = Command.create('my-app', ['run', 'tauri']);const output = await command.execute();
```

The program to execute.
It must be configured in your project’s capabilities.

```ts
static create(program, args?): Command<string>
```

Creates a command to execute the given program.

| Parameter | Type |
| --- | --- |
| `program` | `string` |
| `args`? | `string`|`string`[] |

[`Command`](https://v2.tauri.app/reference/javascript/shell/#commando)<`string`>

```typescript
import { Command } from '@tauri-apps/plugin-shell';const command = Command.create('my-app', ['run', 'tauri']);const output = await command.execute();
```

The program to execute.
It must be configured in your project’s capabilities.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L406](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L406)

```ts
static create(   program,   args?,options?): Command<Uint8Array>
```

Creates a command to execute the given program.

| Parameter | Type |
| --- | --- |
| `program` | `string` |
| `args`? | `string`|`string`[] |
| `options`? | [`SpawnOptions`](https://v2.tauri.app/reference/javascript/shell/#spawnoptions)&`object` |

[`Command`](https://v2.tauri.app/reference/javascript/shell/#commando)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

```typescript
import { Command } from '@tauri-apps/plugin-shell';const command = Command.create('my-app', ['run', 'tauri']);const output = await command.execute();
```

The program to execute.
It must be configured in your project’s capabilities.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L407](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L407)

```ts
static create(   program,   args?,options?): Command<string>
```

Creates a command to execute the given program.

| Parameter | Type |
| --- | --- |
| `program` | `string` |
| `args`? | `string`|`string`[] |
| `options`? | [`SpawnOptions`](https://v2.tauri.app/reference/javascript/shell/#spawnoptions) |

[`Command`](https://v2.tauri.app/reference/javascript/shell/#commando)<`string`>

```typescript
import { Command } from '@tauri-apps/plugin-shell';const command = Command.create('my-app', ['run', 'tauri']);const output = await command.execute();
```

The program to execute.
It must be configured in your project’s capabilities.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L412](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L412)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [sidecar()](https://v2.tauri.app/reference/javascript/shell/#sidecar)

Creates a command to execute the given sidecar program.

```typescript
import { Command } from '@tauri-apps/plugin-shell';const command = Command.sidecar('my-sidecar');const output = await command.execute();
```

The program to execute.
It must be configured in your project’s capabilities.

```ts
static sidecar(program, args?): Command<string>
```

Creates a command to execute the given sidecar program.

| Parameter | Type |
| --- | --- |
| `program` | `string` |
| `args`? | `string`|`string`[] |

[`Command`](https://v2.tauri.app/reference/javascript/shell/#commando)<`string`>

```typescript
import { Command } from '@tauri-apps/plugin-shell';const command = Command.sidecar('my-sidecar');const output = await command.execute();
```

The program to execute.
It must be configured in your project’s capabilities.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L438](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L438)

```ts
static sidecar(   program,   args?,options?): Command<Uint8Array>
```

Creates a command to execute the given sidecar program.

| Parameter | Type |
| --- | --- |
| `program` | `string` |
| `args`? | `string`|`string`[] |
| `options`? | [`SpawnOptions`](https://v2.tauri.app/reference/javascript/shell/#spawnoptions)&`object` |

[`Command`](https://v2.tauri.app/reference/javascript/shell/#commando)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

```typescript
import { Command } from '@tauri-apps/plugin-shell';const command = Command.sidecar('my-sidecar');const output = await command.execute();
```

The program to execute.
It must be configured in your project’s capabilities.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L439](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L439)

```ts
static sidecar(   program,   args?,options?): Command<string>
```

Creates a command to execute the given sidecar program.

| Parameter | Type |
| --- | --- |
| `program` | `string` |
| `args`? | `string`|`string`[] |
| `options`? | [`SpawnOptions`](https://v2.tauri.app/reference/javascript/shell/#spawnoptions) |

[`Command`](https://v2.tauri.app/reference/javascript/shell/#commando)<`string`>

```typescript
import { Command } from '@tauri-apps/plugin-shell';const command = Command.sidecar('my-sidecar');const output = await command.execute();
```

The program to execute.
It must be configured in your project’s capabilities.

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L444](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L444)

---

[](https://v2.tauri.app/reference/javascript/shell/)

### [EventEmitter<E>](https://v2.tauri.app/reference/javascript/shell/#eventemittere)

#### [Since](https://v2.tauri.app/reference/javascript/shell/#since-15)

2.0.0

#### [Extended by](https://v2.tauri.app/reference/javascript/shell/#extended-by)

* [`Command`](https://v2.tauri.app/reference/javascript/shell/#commando)

#### [Type Parameters](https://v2.tauri.app/reference/javascript/shell/#type-parameters-10)

| Type Parameter |
| --- |
| `E`extends[`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,`any`> |

#### [Constructors](https://v2.tauri.app/reference/javascript/shell/#constructors-1)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [new EventEmitter()](https://v2.tauri.app/reference/javascript/shell/#new-eventemitter)

```ts
new EventEmitter<E>(): EventEmitter<E>
```

[`EventEmitter`](https://v2.tauri.app/reference/javascript/shell/#eventemittere)<`E`>

#### [Methods](https://v2.tauri.app/reference/javascript/shell/#methods-2)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [addListener()](https://v2.tauri.app/reference/javascript/shell/#addlistener-1)

```ts
addListener<N>(eventName, listener): this
```

Alias for`emitter.on(eventName, listener)`.

| Type Parameter |
| --- |
| `N`extends`string`|`number`|`symbol` |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L118](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L118)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [listenerCount()](https://v2.tauri.app/reference/javascript/shell/#listenercount-1)

```ts
listenerCount<N>(eventName): number
```

Returns the number of listeners listening to the event named`eventName`.

| Type Parameter |
| --- |
| `N`extends`string`|`number`|`symbol` |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |

`number`

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L241](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L241)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [off()](https://v2.tauri.app/reference/javascript/shell/#off-1)

```ts
off<N>(eventName, listener): this
```

Removes the all specified listener from the listener array for the event eventName
Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extends`string`|`number`|`symbol` |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L186](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L186)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [on()](https://v2.tauri.app/reference/javascript/shell/#on-1)

```ts
on<N>(eventName, listener): this
```

Adds the`listener`function to the end of the listeners array for the
event named`eventName`. No checks are made to see if the`listener`has
already been added. Multiple calls passing the same combination of`eventName`and`listener`will result in the`listener`being added, and called, multiple
times.

Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extends`string`|`number`|`symbol` |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L147](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L147)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [once()](https://v2.tauri.app/reference/javascript/shell/#once-1)

```ts
once<N>(eventName, listener): this
```

Adds aone-time`listener`function for the event named`eventName`. The
next time`eventName`is triggered, this listener is removed and then invoked.

Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extends`string`|`number`|`symbol` |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L169](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L169)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [prependListener()](https://v2.tauri.app/reference/javascript/shell/#prependlistener-1)

```ts
prependListener<N>(eventName, listener): this
```

Adds the`listener`function to thebeginningof the listeners array for the
event named`eventName`. No checks are made to see if the`listener`has
already been added. Multiple calls passing the same combination of`eventName`and`listener`will result in the`listener`being added, and called, multiple
times.

Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extends`string`|`number`|`symbol` |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L258](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L258)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [prependOnceListener()](https://v2.tauri.app/reference/javascript/shell/#prependoncelistener-1)

```ts
prependOnceListener<N>(eventName, listener): this
```

Adds aone-time`listener`function for the event named`eventName`to the_beginning_ of the listeners array. The next time`eventName`is triggered, this
listener is removed, and then invoked.

Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extends`string`|`number`|`symbol` |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L280](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L280)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [removeAllListeners()](https://v2.tauri.app/reference/javascript/shell/#removealllisteners-1)

```ts
removeAllListeners<N>(event?): this
```

Removes all listeners, or those of the specified eventName.

Returns a reference to the`EventEmitter`, so that calls can be chained.

| Type Parameter |
| --- |
| `N`extends`string`|`number`|`symbol` |

| Parameter | Type |
| --- | --- |
| `event`? | `N` |

`this`

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L206](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L206)

[](https://v2.tauri.app/reference/javascript/shell/)

##### [removeListener()](https://v2.tauri.app/reference/javascript/shell/#removelistener-1)

```ts
removeListener<N>(eventName, listener): this
```

Alias for`emitter.off(eventName, listener)`.

| Type Parameter |
| --- |
| `N`extends`string`|`number`|`symbol` |

| Parameter | Type |
| --- | --- |
| `eventName` | `N` |
| `listener` | (`arg`) =>`void` |

`this`

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L130](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L130)

## [Interfaces](https://v2.tauri.app/reference/javascript/shell/#interfaces)

[](https://v2.tauri.app/reference/javascript/shell/)

### [ChildProcess<O>](https://v2.tauri.app/reference/javascript/shell/#childprocesso)

#### [Since](https://v2.tauri.app/reference/javascript/shell/#since-25)

2.0.0

#### [Type Parameters](https://v2.tauri.app/reference/javascript/shell/#type-parameters-20)

| Type Parameter |
| --- |
| `O`extends[`IOPayload`](https://v2.tauri.app/reference/javascript/shell/#iopayload) |

#### [Properties](https://v2.tauri.app/reference/javascript/shell/#properties-2)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/shell/)`code` | `null`|`number` | Exit code of the process.`null`if the process was terminated by a signal on Unix. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L94](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L94) |
| [](https://v2.tauri.app/reference/javascript/shell/)`signal` | `null`|`number` | If the process was terminated by a signal, represents that signal. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L96](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L96) |
| [](https://v2.tauri.app/reference/javascript/shell/)`stderr` | `O` | The data that the process wrote to`stderr`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L100](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L100) |
| [](https://v2.tauri.app/reference/javascript/shell/)`stdout` | `O` | The data that the process wrote to`stdout`. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L98](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L98) |

---

[](https://v2.tauri.app/reference/javascript/shell/)

### [CommandEvents](https://v2.tauri.app/reference/javascript/shell/#commandevents)

#### [Properties](https://v2.tauri.app/reference/javascript/shell/#properties-3)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/shell/)`close` | [`TerminatedPayload`](https://v2.tauri.app/reference/javascript/shell/#terminatedpayload) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L345](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L345) |
| [](https://v2.tauri.app/reference/javascript/shell/)`error` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L346](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L346) |

---

[](https://v2.tauri.app/reference/javascript/shell/)

### [OutputEvents<O>](https://v2.tauri.app/reference/javascript/shell/#outputeventso)

#### [Type Parameters](https://v2.tauri.app/reference/javascript/shell/#type-parameters-21)

| Type Parameter |
| --- |
| `O`extends[`IOPayload`](https://v2.tauri.app/reference/javascript/shell/#iopayload) |

#### [Properties](https://v2.tauri.app/reference/javascript/shell/#properties-4)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/shell/)`data` | `O` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L350](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L350) |

---

[](https://v2.tauri.app/reference/javascript/shell/)

### [SpawnOptions](https://v2.tauri.app/reference/javascript/shell/#spawnoptions)

#### [Since](https://v2.tauri.app/reference/javascript/shell/#since-26)

2.0.0

#### [Properties](https://v2.tauri.app/reference/javascript/shell/#properties-5)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/shell/)`cwd?` | `string` | Current working directory. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L73](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L73) |
| [](https://v2.tauri.app/reference/javascript/shell/)`encoding?` | `string` | Character encoding for stdout/stderrSince2.0.0 | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L81](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L81) |
| [](https://v2.tauri.app/reference/javascript/shell/)`env?` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,`string`> | Environment variables. set to`null`to clear the process env. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L75](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L75) |

---

[](https://v2.tauri.app/reference/javascript/shell/)

### [TerminatedPayload](https://v2.tauri.app/reference/javascript/shell/#terminatedpayload)

Payload for the`Terminated`command event.

#### [Properties](https://v2.tauri.app/reference/javascript/shell/#properties-6)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/shell/)`code` | `null`|`number` | Exit code of the process.`null`if the process was terminated by a signal on Unix. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L560](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L560) |
| [](https://v2.tauri.app/reference/javascript/shell/)`signal` | `null`|`number` | If the process was terminated by a signal, represents that signal. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L562](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L562) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/shell/#type-aliases)

[](https://v2.tauri.app/reference/javascript/shell/)

### [IOPayload](https://v2.tauri.app/reference/javascript/shell/#iopayload)

```ts
type IOPayload: string | Uint8Array;
```

Event payload type

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L566](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L566)

## [Functions](https://v2.tauri.app/reference/javascript/shell/#functions)

[](https://v2.tauri.app/reference/javascript/shell/)

### [open()](https://v2.tauri.app/reference/javascript/shell/#open)

```ts
function open(path, openWith?): Promise<void>
```

Opens a path or URL with the system’s default app,
or the one specified with`openWith`.

The`openWith`value must be one of`firefox`,`google chrome`,`chromium``safari`,`open`,`start`,`xdg-open`,`gio`,`gnome-open`,`kde-open`or`wslview`.

#### [Parameters](https://v2.tauri.app/reference/javascript/shell/#parameters-26)

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | `string` | The path or URL to open. This value is matched against the string regex defined on`tauri.conf.json > plugins > shell > open`, which defaults to `^((mailto:\w+) |
| `openWith`? | `string` | The app to open the file or URL with. Defaults to the system default application for the specified path type. |

#### [Returns](https://v2.tauri.app/reference/javascript/shell/#returns-30)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

#### [Example](https://v2.tauri.app/reference/javascript/shell/#example-11)

```typescript
import { open } from '@tauri-apps/plugin-shell';// opens the given URL on the default browser:await open('https://github.com/tauri-apps/tauri');// opens the given URL using `firefox`:await open('https://github.com/tauri-apps/tauri', 'firefox');// opens a file using the default program:await open('/path/to/file');
```

#### [Since](https://v2.tauri.app/reference/javascript/shell/#since-27)

2.0.0

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L601](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/shell/guest-js/index.ts#L601)