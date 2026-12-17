# 10004 Engraving: Read and Write

Date: 2023-09-08
Tags: engraving, read, write
Maintainers: Igor Korsukov

## Status: Accepted

## Context

Reading and writing a score element used to be methods on the element.

One read method held every version of the file format. A renamed tag, a dropped field, and a mapping from an obsolete value all lived in the same function, behind conditions on the version and on the tag name. Which lines belonged to which version was something you reconstructed by reading those conditions.

Those methods could call code that has nothing to do with reading or writing. A read could run a setter whose work reached past the field being set: another element, a link, a value computed for layout. What a load changed was the whole call chain. A load could change state that belongs to some other process, and the result was hard to predict from the read method itself.

Importing from another format was difficult. The native read method wrote the private members of its own class. Building the same element from MusicXML, or by hand from data, needs public operations. The read path never grew them, because it already sat inside the class.

## Decision

Reading and writing live in services outside the element: `TRead` and `TWrite`, under `src/engraving/rw/`.

Each range of the file format has its own folder and its own reader. A reader reads one major version and the minor versions that follow it, up to the next reader. Inside that range the differences are small, usually a new tag or a new field. The large combinations of versions are separate services.

```
src/engraving/rw/
  read114/   read206/   read302/
  read400/   read410/   read460/   read480/
  write/
```

`RWRegister::reader(version)` selects the reader from the MSC version. There is one writer, `TWrite`, and it writes the current format.

A reader builds the element the way any other caller would. `Factory` creates it. Public setters and `add` fill it. Writing takes the element as const and reads it through the public properties.

## Consequences

* A read function contains one version range. The code in a folder is the code for that range.
* A call that is outside reading or writing shows up in the body of the read or the write. The work a load does is the work that body calls.
* An element is filled through the same public methods that import and hand construction use. A property those callers need is a property the file reader already uses.
* The same read now exists once per version range. A change to the current format, and a change that old files must survive, often lands in every reader. That duplication is the cost of keeping each version readable on its own. It can be reduced later.
* The readers from 4.0 on each contain their own `TRead`. The 1.x and 2.x readers still call `read400::TRead` for properties the old format shares with 4.0. A load of an old file can still enter the 4.0 service. That sharing is a leftover of the split.

## Improvements

To avoid the need to apply changes to every version whenever elements are modified, one could implement a pipeline that converts data step-by-step, moving it up through the versions until it reaches the current one (this requires further research).

## Alternatives

Keep `read` and `write` as methods on the element.

This is the previous shape. Every version stays in one method, the call chain can reach anything the element can reach, and import has to be a friend of the class or grow a second way to set the same fields.

One reader service, with the version branches still inside each read function.

The methods leave the element, and the call sites become visible. The combinations stay. A function for one element still mixes every version, and a change to one version is an edit inside the function that reads all of them.

Read every old file by rewriting it into the current format, then run a single reader.

There is one `TRead`, and a change to an element is a change in one place. The rewrite has to express every historical tag as a transform into the current tree before any element exists, including links, spanners, and paste. The version readers already know those cases as reads of elements.

## Implementation

`RWRegister` picks the reader. A version below 4.0 goes to the 1.x, 2.x, or 3.x reader. From 4.0 on, a new reader starts where the format changed enough to need its own code: 4.0, 4.1, 4.6, 4.8.

```cpp
IReaderPtr RWRegister::reader(int version)
{
    if (version <= 114) {
        return std::make_shared<read114::Read114>();
    } else if (version <= 207) {
        return std::make_shared<read206::Read206>();
    } else if (version < 400) {
        return std::make_shared<read302::Read302>();
    } else if (version < 410) {
        return std::make_shared<read400::Read400>();
    } else if (version < 460) {
        return std::make_shared<read410::Read410>();
    } else if (version < 480) {
        return std::make_shared<read460::Read460>();
    }

    return std::make_shared<read480::Read480>();
}
```

`Breath` is a small element: a symbol and a pause. The current reader, in `read480`, accepts those two tags and sets them through the public setters. Anything else goes to the shared property reader, or is skipped as unknown.

```cpp
void TRead::read(Breath* b, XmlReader& e, ReadContext& ctx)
{
    while (e.readNextStartElement()) {
        const AsciiStringView tag(e.name());
        if (tag == "symbol") {
            b->setSymId(SymNames::symIdByName(e.readAsciiText()));
        } else if (tag == "pause") {
            b->setPause(e.readDouble());
        } else if (!readItemProperties(b, e, ctx)) {
            e.unknown();
        }
    }
}
```

Format 4.0 still stored the symbol as an integer `subtype`. That mapping lives in `read400` and only there:

```cpp
if (tag == "subtype") {                 // obsolete
    SymId symId = SymId::noSym;
    switch (e.readInt()) {
    case 0:
    case 1:
        symId = SymId::breathMarkComma;
        break;
    case 2:
        symId = SymId::caesuraCurved;
        break;
    case 3:
        symId = SymId::caesura;
        break;
    }
    b->setSymId(symId);
}
```

The element is created and attached with the same calls an import uses. `TRead::read` fills it afterwards.

```cpp
Breath* breath = Factory::createBreath(segment);
breath->setTrack(ctx.track());
breath->setPlacement(breath->track() & 1 ? PlacementV::BELOW : PlacementV::ABOVE);
TRead::read(breath, e, ctx);
segment->add(breath);
```

`setSymId` and `setPause` are public. The private fields stay private.

```cpp
void setSymId(SymId id) { m_symId = id; }
void setPause(double v) { m_pause = v; }
```

Writing is one function for the current format. The element is const, and the body writes the public properties.

```cpp
void TWrite::write(const Breath* item, XmlWriter& xml, WriteContext& ctx)
{
    if (!ctx.canWrite(item)) {
        return;
    }
    xml.startElement(item);
    writeProperty(item, xml, Pid::SYMBOL);
    writeProperty(item, xml, Pid::PAUSE);
    writeItemProperties(item, xml, ctx);
    xml.endElement();
}
```
