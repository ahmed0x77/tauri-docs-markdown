# https://v2.tauri.app/reference/javascript/sql/

# @tauri-apps/plugin-sql

## [Classes](https://v2.tauri.app/reference/javascript/sql/#classes)

[](https://v2.tauri.app/reference/javascript/sql/)

### [default](https://v2.tauri.app/reference/javascript/sql/#default)

Database

The`Database`class serves as the primary interface for
communicating with the rust side of the sql plugin.

#### [Constructors](https://v2.tauri.app/reference/javascript/sql/#constructors)

[](https://v2.tauri.app/reference/javascript/sql/)

##### [new default()](https://v2.tauri.app/reference/javascript/sql/#new-default)

```ts
new default(path): default
```

| Parameter | Type |
| --- | --- |
| `path` | `string` |

[`default`](https://v2.tauri.app/reference/javascript/sql/#default)

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L29](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L29)

#### [Properties](https://v2.tauri.app/reference/javascript/sql/#properties)

| Property | Type | Defined in |
| --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/sql/)`path` | `string` | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L28](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L28) |

#### [Methods](https://v2.tauri.app/reference/javascript/sql/#methods)

[](https://v2.tauri.app/reference/javascript/sql/)

##### [close()](https://v2.tauri.app/reference/javascript/sql/#close)

```ts
close(db?): Promise<boolean>
```

close

Closes the database connection pool.

| Parameter | Type | Description |
| --- | --- | --- |
| `db`? | `string` | Optionally state the name of a database if you are managing more than one. Otherwise, all database pools will be in scope. |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`boolean`>

```ts
const success = await db.close()
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L162](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L162)

[](https://v2.tauri.app/reference/javascript/sql/)

##### [execute()](https://v2.tauri.app/reference/javascript/sql/#execute)

```ts
execute(query, bindValues?): Promise<QueryResult>
```

execute

Passes a SQL expression to the database for execution.

| Parameter | Type |
| --- | --- |
| `query` | `string` |
| `bindValues`? | `unknown`[] |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`QueryResult`](https://v2.tauri.app/reference/javascript/sql/#queryresult)>

```ts
// for sqlite & postgres// INSERT exampleconst result = await db.execute(   "INSERT into todos (id, title, status) VALUES ($1, $2, $3)",   [ todos.id, todos.title, todos.status ]);// UPDATE exampleconst result = await db.execute(   "UPDATE todos SET title = $1, completed = $2 WHERE id = $3",   [ todos.title, todos.status, todos.id ]);
// for mysql// INSERT exampleconst result = await db.execute(   "INSERT into todos (id, title, status) VALUES (?, ?, ?)",   [ todos.id, todos.title, todos.status ]);// UPDATE exampleconst result = await db.execute(   "UPDATE todos SET title = ?, completed = ? WHERE id = ?",   [ todos.title, todos.status, todos.id ]);
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L108](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L108)

[](https://v2.tauri.app/reference/javascript/sql/)

##### [select()](https://v2.tauri.app/reference/javascript/sql/#select)

```ts
select<T>(query, bindValues?): Promise<T>
```

select

Passes in a SELECT query to the database for execution.

| Type Parameter |
| --- |
| `T` |

| Parameter | Type |
| --- | --- |
| `query` | `string` |
| `bindValues`? | `unknown`[] |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<`T`>

```ts
// for sqlite & postgresconst result = await db.select(   "SELECT * from todos WHERE id = $1", [ id ]);
// for mysqlconst result = await db.select(   "SELECT * from todos WHERE id = ?", [ id ]);
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L141](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L141)

[](https://v2.tauri.app/reference/javascript/sql/)

##### [get()](https://v2.tauri.app/reference/javascript/sql/#get)

```ts
static get(path): default
```

get

A static initializer which synchronously returns an instance of
the Database class while deferring the actual database connection
until the first invocation or selection on the database.

The path is relative to`tauri::path::BaseDirectory::App`and must start with`sqlite:`.

| Parameter | Type |
| --- | --- |
| `path` | `string` |

[`default`](https://v2.tauri.app/reference/javascript/sql/#default)

```ts
const db = Database.get("sqlite:test.db");
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L72](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L72)

[](https://v2.tauri.app/reference/javascript/sql/)

##### [load()](https://v2.tauri.app/reference/javascript/sql/#load)

```ts
static load(path): Promise<default>
```

load

A static initializer which connects to the underlying database and
returns a`Database`instance once a connection to the database is established.

The path is relative to`tauri::path::BaseDirectory::App`and must start with`sqlite:`.

| Parameter | Type |
| --- | --- |
| `path` | `string` |

[`Promise`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[`default`](https://v2.tauri.app/reference/javascript/sql/#default)>

```ts
const db = await Database.load("sqlite:test.db");
```

Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L48](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L48)

## [Interfaces](https://v2.tauri.app/reference/javascript/sql/#interfaces)

[](https://v2.tauri.app/reference/javascript/sql/)

### [QueryResult](https://v2.tauri.app/reference/javascript/sql/#queryresult)

#### [Properties](https://v2.tauri.app/reference/javascript/sql/#properties-1)

| Property | Type | Description | Defined in |
| --- | --- | --- | --- |
| [](https://v2.tauri.app/reference/javascript/sql/)`lastInsertId?` | `number` | The last inserted`id`. This value is not set for Postgres databases. If the last inserted id is required on Postgres, the`select`function must be used, with a`RETURNING`clause (`INSERT INTO todos (title) VALUES ($1) RETURNING id`). | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L18](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L18) |
| [](https://v2.tauri.app/reference/javascript/sql/)`rowsAffected` | `number` | The number of rows affected by the query. | Source:[https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L9](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/sql/guest-js/index.ts#L9) |