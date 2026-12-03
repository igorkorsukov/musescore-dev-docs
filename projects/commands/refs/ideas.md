# Ideas

Working ideas for the command system. These are not accepted ADRs.

- Commands fully replace the actions system.
- Commands are identified by a URI.
- Every command returns a `Ret`.
- Commands can return data.
- Commands are asynchronous. The caller obtains the data through a Promise.
- There is a global command registry.
- Every command has a state `{ enabled, checked }`. That state is decided in one place: the command state controller.
- Every module has a file that declares its commands.
- A command declaration is typed. It describes the command id, info, input, and output.
- The typed declaration is what C++ uses to send and receive commands.
- Commands are serialized and deserialized automatically.
- Commands have an availability flag. Some are available only to the UI, others only to the API and MCP.
- Alias commands exist. An alias is usually a command with no parameters that redirects to another command with a fixed parameter.
- Commands are planned as the main shared API for external parties: MCP, extensions, and other projects.
