# 00115 Commands: Object contract

Date: 2026-12-17
Tags: commands, nested data, objects
Maintainers: Igor Korsukov

## Status: Accepted

## Context

A typed command converts each field between a C++ member and a parameter. The supported members are scalars, strings, and enums. An enum becomes a string through an enum contract declared beside the commands.

Command output is often a structure: several named fields that belong together. Those types usually already exist in the domain. A note-input state, a selection, a playback position. The domain header must not include the command headers, and the command layer must not be a field of the domain type.

The value on the wire is a map. A free-form map and a closed set of named fields are different things for the caller. The schema has to say which one a field is. MCP still receives a JSON object for both, because that is how a map is published there.

## Decision

A nested field keeps the domain type. The mapping of its fields lives in an object contract, declared next to the commands, the same way an enum contract is declared next to them. One domain type has one contract. The contract is found by the type, so a command field is written as `SomeData nestedData`.

Conversion walks that contract. The nested value is a `ValMap`. A missing optional object leaves the member as it is. When the object is present, the required fields inside it are required. An error on an inner field is reported under the object key, as `state.value`. Unknown keys are judged once, by the policy of the top-level conversion.

In the command schema the field type is `DataType::Object`, and the argument stores the child fields of the contract. MCP publishes `DataType::Object` as a JSON object with those properties and their required list. `DataType::Map` stays a JSON object without properties.

## Consequences

* A domain type is unchanged. The handler reads and writes `output.state.value`.
* The contract is declared once and reused by every command that passes that type.
* A second wire shape for the same type needs its own command struct. There is no second contract for one type.
* The contract specialization is declared in `namespace muse::rcommand`, and it must be visible where the conversion is instantiated.
* Inner failures name the field (`state.value`), so a bad nested value is not collapsed into the object key alone.
* MCP clients see the nested value as an object, with the child fields and which of them are required. A free-form map stays an object without properties.

## Alternatives

Put the field scheme on the domain struct. Not taken. Those types must not know about commands.

Wrap the member, as `object_t<SomeData>`, the way `required_t` marks a required value. Not taken. `required_t` is an initialization constraint. It does not carry a field scheme. A wrapper would replace the domain type in the command output, and the scheme would still have to be found by the type.

Publish the nested value as `DataType::Map`. Not taken. A map is an open dictionary. An object is a fixed set of fields. MCP publishes both as a JSON object. Only the object lists its fields.

## Implementation

The scheme and the contract live beside the commands. The domain type stays in its own header.

```cpp
struct SomeData {
    bool enabled = true;
    int value = 0;
};

struct SomeDataContract {
    static const inline auto schema = FieldsScheme {
        Field("enabled", &SomeData::enabled, "Whether it is enabled"),
        Field("value", &SomeData::value, "Value", 0, 100),
    };
};

namespace muse::rcommand {
DECLARE_OBJECT_CONTRACT(SomeDataContract);
}
```

The macro deduces `SomeData` from the scheme and specializes `ObjectContract<SomeData>`. After that, a typed command uses the domain type directly.

```cpp
struct Output {
    SomeData state;
};

using O = RequestStateCommand::Output;
cprop_decl output = FieldsScheme {
    Field("state", &O::state, "Current state"),
};
```

`ObjectContract<SomeData>::defined` is false when no contract was declared, so an unknown structure fails as an unsupported type. Conversion, in both directions, uses `ObjectContract<T>::schema`.
