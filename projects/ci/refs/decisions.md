# Decisions

Recorded choices for CI builds and automation.

| Topic | Decision |
| --- | --- |
| GitHub authentication | We use GitHub Apps instead of personal access tokens (PATs). |
| Shared CI scripts | Shared scripts for MF, MSS, and AU are stored in the muse_framework repository and used through the `muse` submodule. |
| CI script language | We prefer to write CI scripts in CMake so they are shared and unified across all platforms. They are run with `cmake -P`. |
