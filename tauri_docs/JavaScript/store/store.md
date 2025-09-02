# https://v2.tauri.app/reference/javascript/store/

# @tauri-apps/plugin-store

## [Classes](https://v2.tauri.app/reference/javascript/store/#classes)

[](https://v2.tauri.app/reference/javascript/store/)

### [LazyStore](https://v2.tauri.app/reference/javascript/store/#lazystore)

A lazy loaded key-value store persisted by the backend layer.

#### [Implements](https://v2.tauri.app/reference/javascript/store/#implements)

* `IStore`

#### [Constructors](https://v2.tauri.app/reference/javascript/store/#constructors)

[](https://v2.tauri.app/reference/javascript/store/)

##### [new LazyStore()](https://v2.tauri.app/reference/javascript/store/#new-lazystore)

```ts
new LazyStore(path, options?): LazyStore
```

Note that the options are not applied if someone else already created the store

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | `string` | Path to save the store in`app_data_dir` |
| `options`? | [`StoreOptions`](https://v2.tauri.app/reference/javascript/store/#storeoptions) | Store configuration options |

[`LazyStore`](https://v2.tauri.app/reference/javascript/store/#lazystore)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L104](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L104)

#### [Methods](https://v2.tauri.app/reference/javascript/store/#methods)

[](https://v2.tauri.app/reference/javascript/store/)

##### [clear()](https://v2.tauri.app/reference/javascript/store/#clear)

```ts
clear(): Promise<void>
```

Clears the store, removing all key-value pairs.

Note: To clear the storage and reset it to its`default`value, use[`reset`](https://v2.tauri.app/reference/javascript/store/#reset)instead.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.clear`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L132](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L132)

[](https://v2.tauri.app/reference/javascript/store/)

##### [close()](https://v2.tauri.app/reference/javascript/store/#close)

```ts
close(): Promise<void>
```

Close the store and cleans up this resource from memory.You should not call any method on this object anymore and should drop any reference to it.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.close`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L177](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L177)

[](https://v2.tauri.app/reference/javascript/store/)

##### [delete()](https://v2.tauri.app/reference/javascript/store/#delete)

```ts
delete(key): Promise<boolean>
```

Removes a key-value pair from the store.

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

`IStore.delete`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L128](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L128)

[](https://v2.tauri.app/reference/javascript/store/)

##### [entries()](https://v2.tauri.app/reference/javascript/store/#entries)

```ts
entries<T>(): Promise<[string, T][]>
```

Returns a list of all entries in the store.

| Type Parameter |
| --- |
| `T` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`string`,`T`][]>

`IStore.entries`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L148](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L148)

[](https://v2.tauri.app/reference/javascript/store/)

##### [get()](https://v2.tauri.app/reference/javascript/store/#get)

```ts
get<T>(key): Promise<undefined | T>
```

Returns the value for the given`key`or`undefined`if the key does not exist.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`undefined`|`T`>

`IStore.get`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L120](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L120)

[](https://v2.tauri.app/reference/javascript/store/)

##### [has()](https://v2.tauri.app/reference/javascript/store/#has)

```ts
has(key): Promise<boolean>
```

Returns`true`if the given`key`exists in the store.

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

`IStore.has`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L124](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L124)

[](https://v2.tauri.app/reference/javascript/store/)

##### [init()](https://v2.tauri.app/reference/javascript/store/#init)

```ts
init(): Promise<void>
```

Init/load the store if it’s not loaded already

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L112](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L112)

[](https://v2.tauri.app/reference/javascript/store/)

##### [keys()](https://v2.tauri.app/reference/javascript/store/#keys)

```ts
keys(): Promise<string[]>
```

Returns a list of all keys in the store.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`[]>

`IStore.keys`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L140](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L140)

[](https://v2.tauri.app/reference/javascript/store/)

##### [length()](https://v2.tauri.app/reference/javascript/store/#length)

```ts
length(): Promise<number>
```

Returns the number of key-value pairs in the store.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`number`>

`IStore.length`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L152](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L152)

[](https://v2.tauri.app/reference/javascript/store/)

##### [onChange()](https://v2.tauri.app/reference/javascript/store/#onchange)

```ts
onChange<T>(cb): Promise<UnlistenFn>
```

Listen to changes on the store.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `cb` | (`key`,`value`) =>`void` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`UnlistenFn`>

A promise resolving to a function to unlisten to the event.

2.0.0

`IStore.onChange`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L171](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L171)

[](https://v2.tauri.app/reference/javascript/store/)

##### [onKeyChange()](https://v2.tauri.app/reference/javascript/store/#onkeychange)

```ts
onKeyChange<T>(key, cb): Promise<UnlistenFn>
```

Listen to changes on a store key.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` |  |
| `cb` | (`value`) =>`void` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`UnlistenFn`>

A promise resolving to a function to unlisten to the event.

2.0.0

`IStore.onKeyChange`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L164](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L164)

[](https://v2.tauri.app/reference/javascript/store/)

##### [reload()](https://v2.tauri.app/reference/javascript/store/#reload)

```ts
reload(options?): Promise<void>
```

Attempts to load the on-disk state at the store’s`path`into memory.

This method is useful if the on-disk state was edited by the user and you want to synchronize the changes.

Note:

* This method loads the data and merges it with the current store,
this behavior will be changed to resetting to default first and then merging with the on-disk state in v3,
to fully match the store with the on-disk state, set[`ignoreDefaults`](https://v2.tauri.app/reference/javascript/store/#reloadoptions)to`true`
* This method does not emit change events.

| Parameter | Type |
| --- | --- |
| `options`? | [`ReloadOptions`](https://v2.tauri.app/reference/javascript/store/#reloadoptions) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.reload`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L156](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L156)

[](https://v2.tauri.app/reference/javascript/store/)

##### [reset()](https://v2.tauri.app/reference/javascript/store/#reset)

```ts
reset(): Promise<void>
```

Resets the store to its`default`value.

If no default value has been set, this method behaves identical to[`clear`](https://v2.tauri.app/reference/javascript/store/#clear).

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.reset`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L136](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L136)

[](https://v2.tauri.app/reference/javascript/store/)

##### [save()](https://v2.tauri.app/reference/javascript/store/#save)

```ts
save(): Promise<void>
```

Saves the store to disk at the store’s`path`.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.save`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L160](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L160)

[](https://v2.tauri.app/reference/javascript/store/)

##### [set()](https://v2.tauri.app/reference/javascript/store/#set)

```ts
set(key, value): Promise<void>
```

Inserts a key-value pair into the store.

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` |  |
| `value` | `unknown` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.set`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L116](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L116)

[](https://v2.tauri.app/reference/javascript/store/)

##### [values()](https://v2.tauri.app/reference/javascript/store/#values)

```ts
values<T>(): Promise<T[]>
```

Returns a list of all values in the store.

| Type Parameter |
| --- |
| `T` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`T`[]>

`IStore.values`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L144](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L144)

---

[](https://v2.tauri.app/reference/javascript/store/)

### [Store](https://v2.tauri.app/reference/javascript/store/#store)

A key-value store persisted by the backend layer.

#### [Extends](https://v2.tauri.app/reference/javascript/store/#extends)

* `Resource`

#### [Implements](https://v2.tauri.app/reference/javascript/store/#implements-1)

* `IStore`

#### [Accessors](https://v2.tauri.app/reference/javascript/store/#accessors)

[](https://v2.tauri.app/reference/javascript/store/)

##### [rid](https://v2.tauri.app/reference/javascript/store/#rid)

```ts
get rid(): number
```

`number`

`Resource.rid`

Source: undefined

#### [Methods](https://v2.tauri.app/reference/javascript/store/#methods-1)

[](https://v2.tauri.app/reference/javascript/store/)

##### [clear()](https://v2.tauri.app/reference/javascript/store/#clear-1)

```ts
clear(): Promise<void>
```

Clears the store, removing all key-value pairs.

Note: To clear the storage and reset it to its`default`value, use[`reset`](https://v2.tauri.app/reference/javascript/store/#reset-1)instead.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.clear`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L267](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L267)

[](https://v2.tauri.app/reference/javascript/store/)

##### [close()](https://v2.tauri.app/reference/javascript/store/#close-1)

```ts
close(): Promise<void>
```

Destroys and cleans up this resource from memory.You should not call any method on this object anymore and should drop any reference to it.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.close`

`Resource.close`

Source: undefined

[](https://v2.tauri.app/reference/javascript/store/)

##### [delete()](https://v2.tauri.app/reference/javascript/store/#delete-1)

```ts
delete(key): Promise<boolean>
```

Removes a key-value pair from the store.

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

`IStore.delete`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L260](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L260)

[](https://v2.tauri.app/reference/javascript/store/)

##### [entries()](https://v2.tauri.app/reference/javascript/store/#entries-1)

```ts
entries<T>(): Promise<[string, T][]>
```

Returns a list of all entries in the store.

| Type Parameter |
| --- |
| `T` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`string`,`T`][]>

`IStore.entries`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L283](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L283)

[](https://v2.tauri.app/reference/javascript/store/)

##### [get()](https://v2.tauri.app/reference/javascript/store/#get-1)

```ts
get<T>(key): Promise<undefined | T>
```

Returns the value for the given`key`or`undefined`if the key does not exist.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`undefined`|`T`>

`IStore.get`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L245](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L245)

[](https://v2.tauri.app/reference/javascript/store/)

##### [has()](https://v2.tauri.app/reference/javascript/store/#has-1)

```ts
has(key): Promise<boolean>
```

Returns`true`if the given`key`exists in the store.

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

`IStore.has`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L253](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L253)

[](https://v2.tauri.app/reference/javascript/store/)

##### [keys()](https://v2.tauri.app/reference/javascript/store/#keys-1)

```ts
keys(): Promise<string[]>
```

Returns a list of all keys in the store.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`string`[]>

`IStore.keys`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L275](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L275)

[](https://v2.tauri.app/reference/javascript/store/)

##### [length()](https://v2.tauri.app/reference/javascript/store/#length-1)

```ts
length(): Promise<number>
```

Returns the number of key-value pairs in the store.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`number`>

`IStore.length`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L287](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L287)

[](https://v2.tauri.app/reference/javascript/store/)

##### [onChange()](https://v2.tauri.app/reference/javascript/store/#onchange-1)

```ts
onChange<T>(cb): Promise<UnlistenFn>
```

Listen to changes on the store.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `cb` | (`key`,`value`) =>`void` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`UnlistenFn`>

A promise resolving to a function to unlisten to the event.

2.0.0

`IStore.onChange`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L310](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L310)

[](https://v2.tauri.app/reference/javascript/store/)

##### [onKeyChange()](https://v2.tauri.app/reference/javascript/store/#onkeychange-1)

```ts
onKeyChange<T>(key, cb): Promise<UnlistenFn>
```

Listen to changes on a store key.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` |  |
| `cb` | (`value`) =>`void` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`UnlistenFn`>

A promise resolving to a function to unlisten to the event.

2.0.0

`IStore.onKeyChange`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L299](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L299)

[](https://v2.tauri.app/reference/javascript/store/)

##### [reload()](https://v2.tauri.app/reference/javascript/store/#reload-1)

```ts
reload(options?): Promise<void>
```

Attempts to load the on-disk state at the store’s`path`into memory.

This method is useful if the on-disk state was edited by the user and you want to synchronize the changes.

Note:

* This method loads the data and merges it with the current store,
this behavior will be changed to resetting to default first and then merging with the on-disk state in v3,
to fully match the store with the on-disk state, set[`ignoreDefaults`](https://v2.tauri.app/reference/javascript/store/#reloadoptions)to`true`
* This method does not emit change events.

| Parameter | Type |
| --- | --- |
| `options`? | [`ReloadOptions`](https://v2.tauri.app/reference/javascript/store/#reloadoptions) |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.reload`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L291](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L291)

[](https://v2.tauri.app/reference/javascript/store/)

##### [reset()](https://v2.tauri.app/reference/javascript/store/#reset-1)

```ts
reset(): Promise<void>
```

Resets the store to its`default`value.

If no default value has been set, this method behaves identical to[`clear`](https://v2.tauri.app/reference/javascript/store/#clear-1).

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.reset`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L271](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L271)

[](https://v2.tauri.app/reference/javascript/store/)

##### [save()](https://v2.tauri.app/reference/javascript/store/#save-1)

```ts
save(): Promise<void>
```

Saves the store to disk at the store’s`path`.

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.save`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L295](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L295)

[](https://v2.tauri.app/reference/javascript/store/)

##### [set()](https://v2.tauri.app/reference/javascript/store/#set-1)

```ts
set(key, value): Promise<void>
```

Inserts a key-value pair into the store.

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` |  |
| `value` | `unknown` |  |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`void`>

`IStore.set`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L237](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L237)

[](https://v2.tauri.app/reference/javascript/store/)

##### [values()](https://v2.tauri.app/reference/javascript/store/#values-1)

```ts
values<T>(): Promise<T[]>
```

Returns a list of all values in the store.

| Type Parameter |
| --- |
| `T` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`T`[]>

`IStore.values`

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L279](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L279)

[](https://v2.tauri.app/reference/javascript/store/)

##### [get()](https://v2.tauri.app/reference/javascript/store/#get-2)

```ts
static get(path): Promise<null | Store>
```

Gets an already loaded store.

If the store is not loaded, returns`null`. In this case you must[load](https://v2.tauri.app/reference/javascript/store/#load)it.

This function is more useful when you already know the store is loaded
and just need to access its instance. Prefer[Store.load](https://v2.tauri.app/reference/javascript/store/#load)otherwise.

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | `string` | Path of the store. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`null`|[`Store`](https://v2.tauri.app/reference/javascript/store/#store)>

```typescript
import { Store } from '@tauri-apps/api/store';let store = await Store.get('store.json');if (!store) {  store = await Store.load('store.json');}
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L231](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L231)

[](https://v2.tauri.app/reference/javascript/store/)

##### [load()](https://v2.tauri.app/reference/javascript/store/#load)

```ts
static load(path, options?): Promise<Store>
```

Create a new Store or load the existing store with the path.

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | `string` | Path to save the store in`app_data_dir` |
| `options`? | [`StoreOptions`](https://v2.tauri.app/reference/javascript/store/#storeoptions) | Store configuration options |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Store`](https://v2.tauri.app/reference/javascript/store/#store)>

```typescript
import { Store } from '@tauri-apps/api/store';const store = await Store.load('store.json');
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L204](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L204)

## [Type Aliases](https://v2.tauri.app/reference/javascript/store/#type-aliases)

[](https://v2.tauri.app/reference/javascript/store/)

### [ReloadOptions](https://v2.tauri.app/reference/javascript/store/#reloadoptions)

```ts
type ReloadOptions: object;
```

Options to IStore.reload a IStore

#### [Type declaration](https://v2.tauri.app/reference/javascript/store/#type-declaration)

| Name | Type | Description | Defined in |
| --- | --- | --- | --- |
| `ignoreDefaults` | `boolean` | To fully match the store with the on-disk state, ignoring defaults | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L461](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L461) |

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L457](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L457)

---

[](https://v2.tauri.app/reference/javascript/store/)

### [StoreOptions](https://v2.tauri.app/reference/javascript/store/#storeoptions)

```ts
type StoreOptions: object;
```

Options to create a store

#### [Type declaration](https://v2.tauri.app/reference/javascript/store/#type-declaration-1)

| Name | Type | Description | Defined in |
| --- | --- | --- | --- |
| `autoSave` | `boolean`|`number` | Auto save on modification with debounce duration in milliseconds, it’s 100ms by default, pass in`false`to disable it | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L28](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L28) |
| `createNew` | `boolean` | Force create a new store with default values even if it already exists. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L40](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L40) |
| `defaults` | `object` | Default value of the store | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L24](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L24) |
| `deserializeFnName` | `string` | Name of a deserialize function registered in the rust side plugin builder | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L36](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L36) |
| `overrideDefaults` | `boolean` | When creating the store, override the store with the on-disk state if it exists, ignoring defaults | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L44](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L44) |
| `serializeFnName` | `string` | Name of a serialize function registered in the rust side plugin builder | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L32](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L32) |

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L20](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L20)

## [Functions](https://v2.tauri.app/reference/javascript/store/#functions)

[](https://v2.tauri.app/reference/javascript/store/)

### [getStore()](https://v2.tauri.app/reference/javascript/store/#getstore)

```ts
function getStore(path): Promise<Store | null>
```

Gets an already loaded store.

If the store is not loaded, returns`null`. In this case you must[load](https://v2.tauri.app/reference/javascript/store/#load)it.

This function is more useful when you already know the store is loaded
and just need to access its instance. Prefer[Store.load](https://v2.tauri.app/reference/javascript/store/#load)otherwise.

#### [Parameters](https://v2.tauri.app/reference/javascript/store/#parameters-17)

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | `string` | Path of the store. |

#### [Returns](https://v2.tauri.app/reference/javascript/store/#returns-35)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Store`](https://v2.tauri.app/reference/javascript/store/#store)|`null`>

#### [Example](https://v2.tauri.app/reference/javascript/store/#example-2)

```typescript
import { getStore } from '@tauri-apps/api/store';const store = await getStore('store.json');
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L82](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L82)

---

[](https://v2.tauri.app/reference/javascript/store/)

### [load()](https://v2.tauri.app/reference/javascript/store/#load-1)

```ts
function load(path, options?): Promise<Store>
```

Create a new Store or load the existing store with the path.

#### [Parameters](https://v2.tauri.app/reference/javascript/store/#parameters-18)

| Parameter | Type | Description |
| --- | --- | --- |
| `path` | `string` | Path to save the store in`app_data_dir` |
| `options`? | [`StoreOptions`](https://v2.tauri.app/reference/javascript/store/#storeoptions) | Store configuration options |

#### [Returns](https://v2.tauri.app/reference/javascript/store/#returns-36)

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`Store`](https://v2.tauri.app/reference/javascript/store/#store)>

#### [Example](https://v2.tauri.app/reference/javascript/store/#example-3)

```typescript
import { Store } from '@tauri-apps/api/store';const store = await Store.load('store.json');
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L59](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/store/guest-js/index.ts#L59)