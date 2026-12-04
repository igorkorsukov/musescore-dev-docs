# Engine boundary

Status: open. This note records a discussion. It is not an accepted decision.

Date: 2 December 2026

Participants: Igor Korsukov, Elnur Ismailzada, Dmitry Makarenko

Follow-up to [Events and notifications](events-and-notifications.md) and [Resources and getters](resources-and-getters.md). Those threads split commands, events, and state. This one is about where that traffic enters and leaves a module, and what to call the boundary.

## Question

Notifications should not be fired from the place the fact happens, the way `async::Notification` is used today. Igor does not want them sent from anywhere.

Commands already have a shape. Clients talk to a controller, and the controller talks to the service:

```text
UI        \
Shortcut   \
API        -->  command  -->  Controller  -->  Service
MCP        /
X          /
```

Notifications need the same path in the other direction. The service tells the controller, and the controller tells the clients:

```text
UI        \
Shortcut   \
API        <--  notification  <--  Controller  <--  Service
MCP        /
X          /
```

State is a request and a response through that same controller:

```text
UI        \
Shortcut   \
API        -->  state request   -->  Controller  <->  Service
MCP        <--  state response  <--
X          /
```

`X` is any other client of the engine.

## One controller, and what it is called

Probably one controller per module for commands, notifications, and state. The notation controller is already huge, so splitting it into several is allowed.

That makes the module name `rcommand` a poor fit. It would serve commands, notifications, and state, and only for traffic between layers. UI counts as its own layer. The thing starts to look like a gateway.

Typed commands are then the API: the way the engine talks to the outside world. The names would follow:

- `SomeModuleActionController` and `SomeModuleCommandController` become `SomeModuleGatewayController`
- `somemodulecommands.h` becomes `somemodulegateway.h`

Elnur is reluctant to add another term. There is no single established name for "commands + notifications + state". Each part has one. Gateway, in this role, has little precedent. He listed the usual names, from general practice, without checking them in other codebases:

| Approach | Name for this surface |
| --- | --- |
| Hexagonal architecture, ports and adapters | Inbound (driving) port. UI, shortcuts, API, and MCP are adapters that call the port. The outbound side is a driven port. |
| Clean Architecture | Input/output boundary, with a use case or interactor behind it. |
| CQRS and buses | Command bus, query bus, mediator (MediatR in .NET), and a separate event bus. State is a query. Notifications are events. |
| Frontend, Redux | Actions, store, selectors. Commands are actions, state is the store, a subscription is `subscribe`. |
| PoEAA | Service layer and application facade: the application's operations for its clients, often one facade per module. Android projects put a use case and a repository beside that. |
| VS Code and similar IDEs | `ICommandService` for commands, and separate services with `onDidChange…` for notifications. No single object owns all three. |

Elnur's reading of those options:

- **Port** is the closest meaning: the module interface that outside layers talk to. `SomeModulePort` reads clearly and does not collide with "API".
- **Facade** fits when the controller hides several services. Controller to service is that shape.
- **Gateway** is usually an adapter facing out of the system: a payment gateway, an API gateway. New developers will ask what it means here. It works if the project writes that meaning down.

By familiarity he would pick port or facade. Gateway is fine when the point is "the boundary between layers", and then it belongs in the architecture docs.

Igor's meaning for gateway is specific: this trio is how the engine, made of modules, talks to the outside world. He then asked whether that should be one gateway for the whole engine. Elnur does not want one. Everything would be pushed into it.

Igor: make the gateway its own module, which talks to the others. That makes it easier to keep this infrastructure out of the inside of the engine. UI, MCP, extensions, and the embedded engine (XTZ) would each have their own gateway, and the gateways would connect to each other.

Actions were already a way to separate the UI from services. This is that idea with more clients.

API was the other candidate: `SomeModuleApiController`, `somemoduleapi.h`. Igor thinks it will be misunderstood. The project already says "API" for the plugin API and the extension API.

On Elnur's warning that a gateway usually faces truly external systems, Igor said that is what this should be. The parts may live in one executable or in several. He has already raised a client-server application in another chat. He then stepped back: if gateway means only the far outside, the name for the seam between layers inside one product is still open.

## Do not use the dispatchers inside the engine

Dmitry read "do not use this inside the engine" as "do not use `SomeModuleGatewayController` inside". Igor meant the other thing: inside the engine, do not talk through the command and notification dispatchers.

Nothing about that is harmful by itself. The failure mode is that internal details start travelling on that bus. He remembers a case where data was stored in a static global so the command handler could read it.

Inside the engine, call the service:

```cpp
playbackController()->play();
playbackController()->statusChanged().onNotify(...);
```

rather than:

```cpp
commandDispatcher()->dispatch("command://playback/play");
notificationDispatcher()->onNotify("notification://playback/status_changed", []() { ... });
```

The wish is to keep talk with other layers separate from talk inside a layer. The dispatchers are like a `TcpSocket` between layers. This is the same direction as [Resources and getters](resources-and-getters.md): the boundary replaces public methods for outside clients, and the inside of the engine stays on methods.

## MuseScore Studio as an engine

Igor reported a decision, made outside this thread: MuseScore Studio becomes an engine, and there will be another UI. The picture he drew:

```text
Desktop UI (QML)   \
Web UI, binding     -->  MS engine
Mobile UI, binding /
```

AI is one more UI:

```text
AI UI, binding (MCP)  -->  MS engine
```

Notifications are what make that work. A change made through one UI updates the others, including the desktop UI, when they are connected.

Dmitry asked whether MuseScore would then maintain two front ends. Igor: this team keeps the desktop UI. Other UIs are other teams. The web and mobile binding is the XTZ team. "Binding" here is the connection to the engine, not a view-model binding, and it is not a plan to reinvent QML.

Dmitry's worry was a product called MuseScore Studio Web whose UI differed from the desktop app. Igor: that is not the goal. The other UI is a light editor, so it is a different UI on purpose. A full MuseScore Studio on the web would be a Qt/QML port instead. Dmitry had assumed a full port, and dropped the objection once that was clear.

## Where the thread left it

Not adopted here as a decision. The MSS-as-engine part is Igor's report of a decision taken elsewhere.

- Commands, notifications, and state all pass through a controller. Commands and state requests go in. Notifications and state responses come out. Services sit behind the controller.
- One controller per module is the working idea. It may be split when it grows, as in notation. One controller for the whole engine was rejected.
- Inside the engine, call the service. Do not dispatch commands or subscribe to notification dispatchers there. Those dispatchers are the seam between layers.
- Clients of the engine are the desktop UI, a web UI, a mobile UI, and an AI UI over MCP. This team owns the desktop UI. Web and mobile bindings belong to XTZ and target a light editor, not a second MuseScore Studio.
- A change that arrives through one client should reach the others through notifications.

## Still open

- The name. Gateway, port, facade, API, and a command/query/event bus are all on the table. Gateway matches "the outside of the engine", including a possible process boundary, and it is the word most likely to be misread. Port and facade are the familiar alternatives. API collides with the plugin and extension APIs.
- Whether each module has a gateway, or the gateways are separate modules that the engine, UI, MCP, extensions, and XTZ connect together.
- How far "inside the engine, use the service" reaches when two engine modules need to talk, and when a call is really a cross-layer call.
