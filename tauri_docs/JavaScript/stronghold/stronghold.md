# https://v2.tauri.app/reference/javascript/stronghold/

# @tauri-apps/plugin-stronghold

## [Classes](https://v2.tauri.app/reference/javascript/stronghold/#classes)

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [Client](https://v2.tauri.app/reference/javascript/stronghold/#client)

#### [Constructors](https://v2.tauri.app/reference/javascript/stronghold/#constructors)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [new Client()](https://v2.tauri.app/reference/javascript/stronghold/#new-client)

```ts
new Client(path, name): Client
```

| Parameter | Type |
| --- | --- |
| `path` | `string` |
| `name` | [`ClientPath`](https://v2.tauri.app/reference/javascript/stronghold/#clientpath) |

[`Client`](https://v2.tauri.app/reference/javascript/stronghold/#client)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L265](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L265)

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`name` | [`ClientPath`](https://v2.tauri.app/reference/javascript/stronghold/#clientpath) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L263](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L263) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`path` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L262](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L262) |

#### [Methods](https://v2.tauri.app/reference/javascript/stronghold/#methods)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [getStore()](https://v2.tauri.app/reference/javascript/stronghold/#getstore)

```ts
getStore(): Store
```

[`Store`](https://v2.tauri.app/reference/javascript/stronghold/#store)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L280](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L280)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [getVault()](https://v2.tauri.app/reference/javascript/stronghold/#getvault)

```ts
getVault(name): Vault
```

Get a vault by name.

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | [`VaultPath`](https://v2.tauri.app/reference/javascript/stronghold/#vaultpath) |  |

[`Vault`](https://v2.tauri.app/reference/javascript/stronghold/#vault)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L276](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L276)

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [Location](https://v2.tauri.app/reference/javascript/stronghold/#location)

#### [Constructors](https://v2.tauri.app/reference/javascript/stronghold/#constructors-1)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [new Location()](https://v2.tauri.app/reference/javascript/stronghold/#new-location)

```ts
new Location(type, payload): Location
```

| Parameter | Type |
| --- | --- |
| `type` | `string` |
| `payload` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,`unknown`> |

[`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L86](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L86)

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-1)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`payload` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,`unknown`> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L84](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L84) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`type` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L83](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L83) |

#### [Methods](https://v2.tauri.app/reference/javascript/stronghold/#methods-1)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [counter()](https://v2.tauri.app/reference/javascript/stronghold/#counter)

```ts
static counter(vault, counter): Location
```

| Parameter | Type |
| --- | --- |
| `vault` | [`VaultPath`](https://v2.tauri.app/reference/javascript/stronghold/#vaultpath) |
| `counter` | `number` |

[`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L98](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L98)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [generic()](https://v2.tauri.app/reference/javascript/stronghold/#generic)

```ts
static generic(vault, record): Location
```

| Parameter | Type |
| --- | --- |
| `vault` | [`VaultPath`](https://v2.tauri.app/reference/javascript/stronghold/#vaultpath) |
| `record` | [`RecordPath`](https://v2.tauri.app/reference/javascript/stronghold/#recordpath) |

[`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L91](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L91)

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [Store](https://v2.tauri.app/reference/javascript/stronghold/#store)

#### [Constructors](https://v2.tauri.app/reference/javascript/stronghold/#constructors-2)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [new Store()](https://v2.tauri.app/reference/javascript/stronghold/#new-store)

```ts
new Store(path, client): Store
```

| Parameter | Type |
| --- | --- |
| `path` | `string` |
| `client` | [`ClientPath`](https://v2.tauri.app/reference/javascript/stronghold/#clientpath) |

[`Store`](https://v2.tauri.app/reference/javascript/stronghold/#store)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L289](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L289)

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-2)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`client` | [`ClientPath`](https://v2.tauri.app/reference/javascript/stronghold/#clientpath) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L287](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L287) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`path` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L286](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L286) |

#### [Methods](https://v2.tauri.app/reference/javascript/stronghold/#methods-2)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [get()](https://v2.tauri.app/reference/javascript/stronghold/#get)

```ts
get(key): Promise<null | Uint8Array>
```

| Parameter | Type |
| --- | --- |
| `key` | [`StoreKey`](https://v2.tauri.app/reference/javascript/stronghold/#storekey) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L294](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L294)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [insert()](https://v2.tauri.app/reference/javascript/stronghold/#insert)

```ts
insert(   key,   value,lifetime?): Promise<void>
```

| Parameter | Type |
| --- | --- |
| `key` | [`StoreKey`](https://v2.tauri.app/reference/javascript/stronghold/#storekey) |
| `value` | `number`[] |
| `lifetime`? | [`Duration`](https://v2.tauri.app/reference/javascript/stronghold/#duration) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L302](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L302)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [remove()](https://v2.tauri.app/reference/javascript/stronghold/#remove)

```ts
remove(key): Promise<null | Uint8Array>
```

| Parameter | Type |
| --- | --- |
| `key` | [`StoreKey`](https://v2.tauri.app/reference/javascript/stronghold/#storekey) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L316](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L316)

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [Stronghold](https://v2.tauri.app/reference/javascript/stronghold/#stronghold)

A representation of an access to a stronghold.

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-3)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`path` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L388](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L388) |

#### [Methods](https://v2.tauri.app/reference/javascript/stronghold/#methods-3)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [createClient()](https://v2.tauri.app/reference/javascript/stronghold/#createclient)

```ts
createClient(client): Promise<Client>
```

| Parameter | Type |
| --- | --- |
| `client` | [`ClientPath`](https://v2.tauri.app/reference/javascript/stronghold/#clientpath) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Client`](https://v2.tauri.app/reference/javascript/stronghold/#client)>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L428](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L428)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [loadClient()](https://v2.tauri.app/reference/javascript/stronghold/#loadclient)

```ts
loadClient(client): Promise<Client>
```

| Parameter | Type |
| --- | --- |
| `client` | [`ClientPath`](https://v2.tauri.app/reference/javascript/stronghold/#clientpath) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Client`](https://v2.tauri.app/reference/javascript/stronghold/#client)>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L421](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L421)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [save()](https://v2.tauri.app/reference/javascript/stronghold/#save)

```ts
save(): Promise<void>
```

Persists the stronghold state to the snapshot.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L439](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L439)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [unload()](https://v2.tauri.app/reference/javascript/stronghold/#unload)

```ts
unload(): Promise<void>
```

Remove this instance from the cache.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L415](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L415)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [load()](https://v2.tauri.app/reference/javascript/stronghold/#load)

```ts
static load(path, password): Promise<Stronghold>
```

Load the snapshot if it exists (password must match), or start a fresh stronghold instance otherwise.

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | `string` | - |
| `password` | `string` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Stronghold`](https://v2.tauri.app/reference/javascript/stronghold/#stronghold)>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L405](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L405)

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [Vault](https://v2.tauri.app/reference/javascript/stronghold/#vault)

A key-value storage that allows create, update and delete operations.
It does not allow reading the data, so one of the procedures must be used to manipulate
the stored data, allowing secure storage of secrets.

#### [Extends](https://v2.tauri.app/reference/javascript/stronghold/#extends)

* `ProcedureExecutor`

#### [Constructors](https://v2.tauri.app/reference/javascript/stronghold/#constructors-3)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [new Vault()](https://v2.tauri.app/reference/javascript/stronghold/#new-vault)

```ts
new Vault(   path,   client,   name): Vault
```

| Parameter | Type |
| --- | --- |
| `path` | `string` |
| `client` | [`ClientPath`](https://v2.tauri.app/reference/javascript/stronghold/#clientpath) |
| `name` | [`VaultPath`](https://v2.tauri.app/reference/javascript/stronghold/#vaultpath) |

[`Vault`](https://v2.tauri.app/reference/javascript/stronghold/#vault)

`ProcedureExecutor.constructor`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L340](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L340)

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-4)

| Property | Type | Description | Inherited from | Defined in |
| --- | --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`client` | [`ClientPath`](https://v2.tauri.app/reference/javascript/stronghold/#clientpath) | - | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L336](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L336) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`name` | [`VaultPath`](https://v2.tauri.app/reference/javascript/stronghold/#vaultpath) | The vault name. | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L338](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L338) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`path` | `string` | The vault path. | - | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L335](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L335) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`procedureArgs` | [`Record`](https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type)<`string`,`unknown`> | - | `ProcedureExecutor.procedureArgs` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L107](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L107) |

#### [Methods](https://v2.tauri.app/reference/javascript/stronghold/#methods-4)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [deriveSLIP10()](https://v2.tauri.app/reference/javascript/stronghold/#deriveslip10)

```ts
deriveSLIP10(   chain,   source,   sourceLocation,outputLocation): Promise<Uint8Array>
```

Derive a SLIP10 private key using a seed or key.

| Parameter | Type | Description |
| --- | --- | --- |
| `chain` | `number`[] | The chain path. |
| `source` | `"Seed"`|`"Key"` | The source type, either ‘Seed’ or ‘Key’. |
| `sourceLocation` | [`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location) | The source location, must be the`outputLocation`of a previous call to`generateSLIP10Seed`or`deriveSLIP10`. |
| `outputLocation` | [`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location) | Location of the record where the private key will be stored. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

`ProcedureExecutor.deriveSLIP10`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L145](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L145)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [generateBIP39()](https://v2.tauri.app/reference/javascript/stronghold/#generatebip39)

```ts
generateBIP39(outputLocation, passphrase?): Promise<Uint8Array>
```

Generate a BIP39 seed.

| Parameter | Type | Description |
| --- | --- | --- |
| `outputLocation` | [`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location) | The location of the record where the BIP39 seed will be stored. |
| `passphrase`? | `string` | The optional mnemonic passphrase. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

`ProcedureExecutor.generateBIP39`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L200](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L200)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [generateSLIP10Seed()](https://v2.tauri.app/reference/javascript/stronghold/#generateslip10seed)

```ts
generateSLIP10Seed(outputLocation, sizeBytes?): Promise<Uint8Array>
```

Generate a SLIP10 seed for the given location.

| Parameter | Type | Description |
| --- | --- | --- |
| `outputLocation` | [`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location) | Location of the record where the seed will be stored. |
| `sizeBytes`? | `number` | The size in bytes of the SLIP10 seed. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

`ProcedureExecutor.generateSLIP10Seed`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L120](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L120)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [getEd25519PublicKey()](https://v2.tauri.app/reference/javascript/stronghold/#geted25519publickey)

```ts
getEd25519PublicKey(privateKeyLocation): Promise<Uint8Array>
```

Gets the Ed25519 public key of a SLIP10 private key.

| Parameter | Type | Description |
| --- | --- | --- |
| `privateKeyLocation` | [`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location) | The location of the private key. Must be the`outputLocation`of a previous call to`deriveSLIP10`. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

A promise resolving to the public key hex string.

2.0.0

`ProcedureExecutor.getEd25519PublicKey`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L223](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L223)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [insert()](https://v2.tauri.app/reference/javascript/stronghold/#insert-1)

```ts
insert(recordPath, secret): Promise<void>
```

Insert a record to this vault.

| Parameter | Type |
| --- | --- |
| `recordPath` | [`RecordPath`](https://v2.tauri.app/reference/javascript/stronghold/#recordpath) |
| `secret` | `number`[] |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L358](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L358)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [recoverBIP39()](https://v2.tauri.app/reference/javascript/stronghold/#recoverbip39)

```ts
recoverBIP39(   mnemonic,   outputLocation,passphrase?): Promise<Uint8Array>
```

Store a BIP39 mnemonic.

| Parameter | Type | Description |
| --- | --- | --- |
| `mnemonic` | `string` | The mnemonic string. |
| `outputLocation` | [`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location) | The location of the record where the BIP39 mnemonic will be stored. |
| `passphrase`? | `string` | The optional mnemonic passphrase. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

`ProcedureExecutor.recoverBIP39`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L175](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L175)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [remove()](https://v2.tauri.app/reference/javascript/stronghold/#remove-1)

```ts
remove(location): Promise<void>
```

Remove a record from the vault.

| Parameter | Type | Description |
| --- | --- | --- |
| `location` | [`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location) | The record location. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L374](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L374)

[](https://v2.tauri.app/reference/javascript/stronghold/)

##### [signEd25519()](https://v2.tauri.app/reference/javascript/stronghold/#signed25519)

```ts
signEd25519(privateKeyLocation, msg): Promise<Uint8Array>
```

Creates a Ed25519 signature from a private key.

| Parameter | Type | Description |
| --- | --- | --- |
| `privateKeyLocation` | [`Location`](https://v2.tauri.app/reference/javascript/stronghold/#location) | The location of the record where the private key is stored. Must be the`outputLocation`of a previous call to`deriveSLIP10`. |
| `msg` | `string` | The message to sign. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Uint8Array`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)>

A promise resolving to the signature hex string.

2.0.0

`ProcedureExecutor.signEd25519`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L244](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L244)

## [Interfaces](https://v2.tauri.app/reference/javascript/stronghold/#interfaces)

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [AddressInfo](https://v2.tauri.app/reference/javascript/stronghold/#addressinfo)

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-5)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`peers` | [`Map`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Map)<`string`,[`PeerAddress`](https://v2.tauri.app/reference/javascript/stronghold/#peeraddress)> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L43](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L43) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`relays` | `string`[] | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L44](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L44) |

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [ClientAccess](https://v2.tauri.app/reference/javascript/stronghold/#clientaccess)

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-6)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`cloneVaultDefault?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L52](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L52) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`cloneVaultExceptions?` | [`Map`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Map)<[`VaultPath`](https://v2.tauri.app/reference/javascript/stronghold/#vaultpath),`boolean`> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L53](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L53) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`readStore?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L54](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L54) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`useVaultDefault?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L48](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L48) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`useVaultExceptions?` | [`Map`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Map)<[`VaultPath`](https://v2.tauri.app/reference/javascript/stronghold/#vaultpath),`boolean`> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L49](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L49) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`writeStore?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L55](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L55) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`writeVaultDefault?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L50](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L50) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`writeVaultExceptions?` | [`Map`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Map)<[`VaultPath`](https://v2.tauri.app/reference/javascript/stronghold/#vaultpath),`boolean`> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L51](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L51) |

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [ConnectionLimits](https://v2.tauri.app/reference/javascript/stronghold/#connectionlimits)

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-7)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`maxEstablishedIncoming?` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L31](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L31) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`maxEstablishedOutgoing?` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L32](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L32) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`maxEstablishedPerPeer?` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L33](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L33) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`maxEstablishedTotal?` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L34](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L34) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`maxPendingIncoming?` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L29](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L29) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`maxPendingOutgoing?` | `number` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L30](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L30) |

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [Duration](https://v2.tauri.app/reference/javascript/stronghold/#duration)

A duration definition.

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-8)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`nanos` | `number` | The fractional part of this Duration, in nanoseconds. Must be greater or equal to 0 and smaller than 1e+9 (the max number of nanoseoncds in a second) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L79](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L79) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`secs` | `number` | The number of whole seconds contained by this Duration. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L77](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L77) |

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [NetworkConfig](https://v2.tauri.app/reference/javascript/stronghold/#networkconfig)

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-9)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`addresses?` | [`AddressInfo`](https://v2.tauri.app/reference/javascript/stronghold/#addressinfo) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L69](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L69) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`connectionTimeout?` | [`Duration`](https://v2.tauri.app/reference/javascript/stronghold/#duration) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L65](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L65) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`connectionsLimit?` | [`ConnectionLimits`](https://v2.tauri.app/reference/javascript/stronghold/#connectionlimits) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L66](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L66) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`enableMdns?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L67](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L67) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`enableRelay?` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L68](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L68) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`peerPermissions?` | [`Map`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Map)<`string`,[`Permissions`](https://v2.tauri.app/reference/javascript/stronghold/#permissions)> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L70](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L70) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`permissionsDefault?` | [`Permissions`](https://v2.tauri.app/reference/javascript/stronghold/#permissions) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L71](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L71) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`requestTimeout?` | [`Duration`](https://v2.tauri.app/reference/javascript/stronghold/#duration) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L64](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L64) |

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [PeerAddress](https://v2.tauri.app/reference/javascript/stronghold/#peeraddress)

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-10)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`known` | `string`[] | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L38](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L38) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`use_relay_fallback` | `boolean` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L39](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L39) |

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [Permissions](https://v2.tauri.app/reference/javascript/stronghold/#permissions)

#### [Properties](https://v2.tauri.app/reference/javascript/stronghold/#properties-11)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`default?` | [`ClientAccess`](https://v2.tauri.app/reference/javascript/stronghold/#clientaccess) | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L59](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L59) |
| [](https://v2.tauri.app/reference/javascript/stronghold/)`exceptions?` | [`Map`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Map)<[`VaultPath`](https://v2.tauri.app/reference/javascript/stronghold/#vaultpath),[`ClientAccess`](https://v2.tauri.app/reference/javascript/stronghold/#clientaccess)> | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L60](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L60) |

## [Type Aliases](https://v2.tauri.app/reference/javascript/stronghold/#type-aliases)

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [ClientPath](https://v2.tauri.app/reference/javascript/stronghold/#clientpath)

```ts
type ClientPath: string | Iterable<number> | ArrayLike<number> | ArrayBuffer;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L7](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L7)

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [RecordPath](https://v2.tauri.app/reference/javascript/stronghold/#recordpath)

```ts
type RecordPath: string | Iterable<number> | ArrayLike<number> | ArrayBuffer;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L17](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L17)

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [StoreKey](https://v2.tauri.app/reference/javascript/stronghold/#storekey)

```ts
type StoreKey: string | Iterable<number> | ArrayLike<number> | ArrayBuffer;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L22](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L22)

---

[](https://v2.tauri.app/reference/javascript/stronghold/)

### [VaultPath](https://v2.tauri.app/reference/javascript/stronghold/#vaultpath)

```ts
type VaultPath: string | Iterable<number> | ArrayLike<number> | ArrayBuffer;
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L12](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/stronghold/guest-js/index.ts#L12)