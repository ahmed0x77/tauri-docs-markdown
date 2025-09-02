# https://v2.tauri.app/reference/acl/scope/

# Scope

An argument for fine grained behavior control of Tauri commands.

It can be of any serde serializable type and is used to allow or prevent certain actions inside a Tauri command.
The configured scope is passed to the command and will be enforced by the command implementation.

### [Example](https://v2.tauri.app/reference/acl/scope/#example)

```json
{  "allow": [{ "path": "$HOME/**" }],  "deny": [{ "path": "$HOME/secret.txt" }]}
```

Object Properties:

* allow
* deny

### [allow](https://v2.tauri.app/reference/acl/scope/#allow)

[`Value`](https://v2.tauri.app/reference/acl/scope/#value)[] |`null`

Data that defines what is allowed by the scope.

### [deny](https://v2.tauri.app/reference/acl/scope/#deny)

[`Value`](https://v2.tauri.app/reference/acl/scope/#value)[] |`null`

Data that defines what is denied by the scope. This should be prioritized by validation logic.

## [Definitions](https://v2.tauri.app/reference/acl/scope/#definitions)

### [Number](https://v2.tauri.app/reference/acl/scope/#number)

Any of the following:

* `integer`formatted as`int64`Represents an [`i64`].
* `number`formatted as`double`Represents a [`f64`].

A valid ACL number.

### [Value](https://v2.tauri.app/reference/acl/scope/#value)

Any of the following:

* `null`Represents a null JSON value.
* `boolean`Represents a [`bool`].
* [`Number`](https://v2.tauri.app/reference/acl/scope/#number)Represents a valid ACL [`Number`].
* `string`Represents a [`String`].
* [`Value`](https://v2.tauri.app/reference/acl/scope/#value)[] Represents a list of other [`Value`]s.
* Represents a map of [`String`] keys to [`Value`]s.Allows additional properties:[`Value`](https://v2.tauri.app/reference/acl/scope/#value)

All supported ACL values.