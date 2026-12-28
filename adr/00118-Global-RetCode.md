# 00118 Global: RetCode

Date: 2026-12-24
Tags: ret, errors, framework, mcp
Maintainers: Igor Korsukov

## Status: Accepted

## Context

`Ret` used to carry an integer code. The ranges of those integers lived in `muse::Ret::Code`. That enum is part of Muse Framework, and the framework is shared by MuseScore Studio, Audacity, and other products. The enum still named product modules: `NotationFirst`, `ConverterFirst`, `EngravingFirst`, `ProjectFirst`.

A new module had to take a range from that list. Playback needed codes, and `Ret::Code` had no `PlaybackFirst`. Adding the range in the framework would have made every product inherit a MuseScore module. Leaving the ranges in documentation would have left the next module to guess the last used number. A shared application header, or a registration step at startup, would have pulled product modules toward one global place.

The integer was also a weak identity. A caller that needed to branch switched on the number. The text lived somewhere else, often in a `switch` inside `make_ret`. MCP sends `ret.toString()` to the model. A failed command with no text arrives as `"[3] "`. The model cannot tell what `"[3] "` means: the number is an internal code, and the description is empty. A bare code such as `NotAllowed` also does not say whether the project is closed or nothing is selected. ADR 00113 and ADR 00116 need a failed command to carry that reason.

`Ret::code()` returns the code by value, and codes are declared as constants in headers. A code has to stay cheap to copy and be usable in a constant expression.

## Decision

A result code is a `RetCode`. Its identity is the string `"module/key"`, for example `"playback/not-inited"`. The module name is the range. The framework does not assign numbers to product modules.

`RetCode` stores that string in a fixed buffer. Copying a code does not allocate, and a code can be built at compile time. `value()` returns the whole stored string. `module()` and `key()` are views into that buffer. The module and the key are both required, and neither may contain `/`. An invalid code, including one longer than the buffer, fails an assertion in debug builds and becomes an empty, invalid `RetCode` in release builds.

A code is a success when its key is `success`, in any module. The framework codes live in the `global` module: `global/success`, `global/not-allowed`, `global/cancel`. A module declares its own codes in its own header.

A `Ret` carries a `RetCode` and a `TranslatableString`. The code is the stable identity. The text is the description a user or a model can read. Standard results such as `NotAllowedRet` keep the code and the text together.

The text of a standard result is generic. A failure that needs a specific reason either keeps the standard code and supplies its own text, or declares a separate code in its module.

Integer codes remain available while `MUSE_MODULE_GLOBAL_RETCODE_AS_INT` is on. The option is on by default. `Ret::Code` and the integer overloads of `make_ret` exist only while it is on, so it stays on until the existing call sites are migrated.

A code that replaces an old integer may carry that integer as a third part, `"module/key/legacyCode"`, for example `"global/not-allowed/9"`. The legacy code is an integer from 0 to 999999. While the option is on, existing call sites can compare such a code with the number. When the option is off, the legacy code is ignored.

An integer-only code is also accepted while the option is on. The constructor `RetCode(std::string_view)` reads `"9"` as well as `"playback/not-inited"` and `"global/not-allowed/9"`. `RetCode::fromQVariant` also accepts an integer `QVariant`. An integer-only `0` is a success. The integer `-1` produces the empty, invalid code.

## Consequences

* A module can add a code without editing `muse::Ret::Code` and without choosing a free integer.
* `Ret::toString()`, msgpack, and MCP use `value()`. A new code appears as `"playback/not-inited"`. A code with a legacy integer appears with it, as `"global/cancel/3"`. A result created from a bare integer, such as `make_ret(Ret::Code::Cancel)`, still appears as `"3"`.
* `Ret::code()` stays a cheap value. The 80-character limit is part of the type and covers the whole string, including the separators and the legacy code.
* Two string codes are equal when their `"module/key"` values are equal. While the compatibility option is on, if both codes carry a legacy integer, those integers must also match.
* The code and the description can be declared together as a `constexpr` constant in a header. A module no longer needs a separate `switch` whose only job is to recover the text.
* Old integer checks keep working while the compatibility option is on, provided the code carries the legacy integer. A code without one equals no integer and converts to `-1`. New code should compare `RetCode` values. Comparing `value()` strings is unreliable during the transition, because equal codes can differ in the legacy part.
* msgpack stores the code as a string. Data written in the old integer format cannot be read back.
* Framework headers no longer need a new range for each product module. The old ranges stay only as long as the integer compatibility layer stays.

## Alternatives

Keep integer ranges, close the framework enum at `CodeLast = 10000`, and let each module compute `Last + offset + local`. Not taken. The range is still a number that someone has to reserve, and two modules can pick the same offset.

Store `module` and `key` as two `std::string` values. Not taken. `Ret::code()` returns by value, and a string longer than the small-string buffer allocates on every copy. A `std::string` also cannot be kept in a `constexpr` constant in a header.

Store two fixed arrays, one for the module and one for the key. Not taken. The identity on the wire and in the log is one string, `"module/key"`. One buffer keeps that form and one length limit.

Hold `std::string_view` into static literals. Not taken. Codes parsed from a string, msgpack, and `QVariant` must own the characters after the source string is gone.

Use the English text as the code. Not taken. The text is a description and may be translated. The code has to stay stable.

Register ranges at application startup, or put them in a shared application module. Not taken. A reusable engine would then depend on that application module.

Follow `std::error_code` and `std::error_category`. Not taken. That keeps a category plus an integer, and the integer still needs a home.

## Implementation

`RetCode` is declared in `muse/framework/global/types/ret.h`.

```cpp
ret_decl NotInitedRet = Ret(RetCode("playback", "not-inited"), TranslatableString("playback", "Not inited"));
```

The same code can be written as one string:

```cpp
RetCode code("playback/not-inited");
```

A code that replaces an old integer keeps that integer:

```cpp
ret_decl CancelRet = Ret(RetCode("global", "cancel", 3), TranslatableString("global", "Cancel"));
```

A standard failure already has both parts:

```cpp
return NotAllowedRet;
```

A failure with a specific reason keeps the standard code and replaces the text:

```cpp
return make_ret(NotAllowedRet.code(), TranslatableString("playback", "No project is open"));
```
