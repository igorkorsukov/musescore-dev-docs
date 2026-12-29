# CI build time

Status: open. This note records a discussion. It is not an accepted decision.

Date: 28–29 December 2026

Participants: Igor Korsukov, Anton Shpakovskiy, Dmitry Makarenko. Elnur Ismailzada was in the channel.

Related:

- [MSS workflows](../refs/mss_workflows.md)
- [ADR 00001 Core Architecture: Modularity](../../../adr/00001-CoreArch-Modularity.md)
- [ADR 00004 Core Architecture: MVVM](../../../adr/00004-CoreArch-MVVM.md)
- [ADR 00102 Extensions: Adding support for native code plugins](../../../adr/00102-Extensions-Adding-support-for-native-code-plugins.md)
- [Code guidelines, includes](../../../CodeGuidelines.md#includes)
- [Audacity PR 13165, CI: make ccache hit on PR builds](https://github.com/audacity/audacity/pull/13165)
- [MuseScore PR 36189, CI: build without debug info on Linux and macOS when not uploading symbols](https://github.com/musescore/MuseScore/pull/36189)

## Question

With agent-assisted development, CI build time is becoming the bottleneck, at least in MuseScore Studio. An agent can finish a task in 5–10 minutes. CI then takes 40–50 minutes, and the developer waits.

The gap will grow. Agents can add many unit tests, and those tests also have to be built.

How should this be solved?

Igor opened with a first list of ideas:

- Try C++ modules. They are said to give a good build-speed gain.
- Build packages for manual testing only on request. About half of pull requests are technical and are not tested by hand.
- Stop building every platform on every pull request, for example Windows ARM and Linux ARM. Those jobs run in parallel, but they occupy available workers.
- Stop rebuilding Muse Framework. A prebuilt copy should exist somewhere, because each framework build already saves itself somewhere.
- Skip visual tests when the `engraving` module did not change.
- Skip building and running unit tests for modules that did not change.

## Current CI shape

CI is GitHub Actions. Muse Framework is the `muse` submodule of both MuseScore Studio and Audacity, and every application build currently compiles that submodule from source.

A MuseScore Studio pull request starts, among other checks:

| Workflow | What it builds | Runner |
| --- | --- | --- |
| Build: Linux | AppImage, x86_64 and ARM64 | `ubuntu-24.04`, `ubuntu-24.04-arm` |
| Build: macOS | Universal app | `xcode-27` |
| Build: Windows | x64 and ARM64 installers. Portable is skipped on pull requests. | `windows-2025`, `windows-11-arm` |
| Build: Without Qt | Configuration without Qt | `ubuntu-24.04` |
| Check: Unit Tests | Debug unit tests, then run them | `ubuntu-24.04` |
| Check: Visual Tests | Current and reference revisions, then PNG compare | `ubuntu-24.04` |

Visual tests always run on a pull request. There is no path filter for `engraving`.

Unit tests are a separate Linux Debug job. They exist so AddressSanitizer can run and so asserts fire. The assert is a project macro.

ccache is restored on pull-request jobs. Pull-request jobs do not save ccache. Only non-pull-request runs save it, and symbol-upload builds also skip the save. The shared ccache config sets `max_size = 1G`. An hourly cleanup keeps the newest ccache entry per ref and cache type, and deletes caches of closed pull requests.

Unity builds and precompiled headers are on by default. The unity batch size is 12. The PCH holds frequently used standard and Qt headers, collected earlier with an include-count tool. The PCH file says to keep that list to the most common includes.

Audacity pull requests build with the pinned Muse Framework commit. Audacity nightly builds check out Muse Framework `main`, so framework breakage shows up as early as possible. MuseScore Studio pull requests and nightlies use the pinned submodule unless a caller overrides `framework_ref`.

Public-repository GitHub-hosted runners for the labels used here are 4 CPU / 16 GB on Linux and Windows, and 3-core M1 / 7 GB on `xcode-27`. Standard macOS concurrency is 5 jobs on Free, Team, and Pro plans. Cache storage is 10 GB per repository.

## What a recent MuseScore Studio pull request actually waited for

These times are from one successful pull request on 28 December 2026, [Fix Jianpu octave dots](https://github.com/musescore/MuseScore/actions?query=branch%3Ajianpu-octave-dot-B). They are wall-clock job times from a single run.

| Job | Build step | Job duration |
| --- | --- | --- |
| Windows x64 | 58.0 min | 60.9 min |
| Unit tests | 36.1 min build, 5.2 min run | 43.1 min |
| Windows ARM64 | 27.2 min | 31.1 min |
| macOS universal | 22.9 min | 27.5 min |
| Linux x64 | 13.3 min | 15.9 min, then Testflow |
| Linux ARM64 | 10.6 min | 14.0 min |
| Visual tests | two builds | 15.7 min |
| Without Qt | — | 9.7 min |

The pull-request wait is the slowest job, here Windows x64 at about 61 minutes. Unit tests are the next longest job. Linux is already much shorter than the 40–50 minute figure from the discussion, after the recent debug-info and cache-size work on Linux. Windows x64 and the unit-test job remain the critical path.

Igor's figures from the discussion, taken from unit-test builds and a screenshot of one run:

- Unit-test build about 43 minutes, test run about 7 minutes. Building and running unit tests is already the longest action he was looking at.
- Muse Framework itself is about 20 minutes on Linux, a bit less after subtracting the tests, and longer on the other platforms.
- One MuseScore Studio build directory is about 16 GB. That figure is the build tree.

Those screenshots were not in the saved conversation. The job times above are the independent check.

## Why ccache is a weak bet

Igor does not want to stake the plan on ccache.

The cache is easy to invalidate:

- A change in a widely included header rebuilds the project. Examples named in the discussion: `ret.h`, `TranslatableString`, `ioc.h`, `asyncable.h`. Dmitry said a dozen such headers exist. Anton first looked at proxy headers that had not changed for months; Dmitry pointed at the real `framework/global/modularity/ioc.h`.
- Unity builds rebuild a unity translation unit when a file is added or removed, and that invalidates the cache for the whole unity group.
- Precompiled headers have the same kind of blast radius when a header inside the PCH changes.
- On Audacity, Windows hits were zero because of `/Zi`. The three macOS jobs shared one cache key and overwrote each other. Debug info filled the 1 GB ccache and the 10 GB repository cache, so master entries were evicted and pull requests started cold.

Dmitry described the pull-request loop that follows from eviction:

1. Open a pull request. The first build runs.
2. CodeRabbit reports something.
3. The fix starts a new build, and the cache is already gone.
4. Repeat.

Anton is less sure that ccache has been exhausted. His open Audacity pull request [13165](https://github.com/audacity/audacity/pull/13165) stops pull-request cache saves, puts the macOS architecture in the cache key, switches MSVC to `/Z7` when ccache is used, drops debug info when symbols are not uploaded, and raises the unit-test ccache limit to 3 GB. His measurements on that pull request, one file changed, warm cache:

| Job | Before | Warm, 1 file changed |
| --- | --- | --- |
| Linux x64 | 41.7 min | 2.5 min |
| Windows x64 | 49.0 min | 6.8 min |
| Unit tests | 59.3 min | pending at the time of the PR |

MuseScore Studio already has the matching debug-info change on Linux and macOS in [PR 36189](https://github.com/musescore/MuseScore/pull/36189), merged 23 December 2026. Cold Linux x64 fell from 38.8 min to 32.1 min, and the saved Linux cache from about 763 MB to 94 MB. macOS CI builds Release, so the RelWithDebInfo flag change does not affect the macOS compile.

Dmitry suggested using releases or packages to deliver a cache for every Muse Framework commit, because nightly-only cache updates still miss pull requests whenever a base framework header changes. He also asked for cache hit/miss statistics. Igor asked for the same.

Header-change frequency is mixed. `asyncable.h` last changed in May 2026. `ioc.h` changed several times in February–March 2026 and again in May 2026. `ret.h` changed on 24 December 2026. A header that is quiet for months can still force a full rebuild on the day it changes.

## Prebuilt Muse Framework

Igor's preferred large-chunk approach is to treat Muse Framework like the other dependencies:

1. Muse Framework changes.
2. CI builds it and, after merge, publishes it, for example as a release.
3. Application CI downloads the prebuilt framework.
4. The application build no longer compiles the framework.

That is the same pattern already used for third-party dependencies. Igor previously used Conan for this. Audacity had Conan and dropped it, because it was another system to administer. GitHub itself can host the artifacts.

Dmitry asked how much time that would save, and then ran an informal experiment on 28 December 2026. He said the measurement was unscientific and would need several runs. The public runs are:

- Framework packages: [kryksyh/muse_framework run 52301406332](https://github.com/kryksyh/muse_framework/actions/runs/52301406332), published as [release audacity-d9586fd6b1ef-52301406332](https://github.com/kryksyh/muse_framework/releases/tag/audacity-d9586fd6b1ef-52301406332)
- Audacity baseline, framework from source: branch `ci/muse-source-baseline`
- Audacity with prebuilt framework: branch `ci/prebuilt-muse`

The framework package build used RelWithDebInfo and ccache disabled. Build-step times for the packages:

| Target | Framework package build |
| --- | --- |
| Linux x86_64 | 8.1 min |
| Linux aarch64 | 8.2 min |
| macOS x86_64 | 7.1 min |
| macOS universal | 16.4 min |
| Windows x86_64 | 16.6 min |
| Windows aarch64 | 16.8 min |
| macOS ARM64 | runner not acquired; the published ARM64 package was sliced from the universal build |

Audacity application build-step times, one run each:

| Job | Framework from source | Prebuilt framework | Saved |
| --- | --- | --- | --- |
| Linux x86_64 | 45.8 min | 27.0 min | 18.8 min |
| Linux aarch64 | 31.9 min | 26.2 min | 5.7 min |
| Windows x86_64 | 42.3 min | 18.6 min | 23.7 min |
| Windows aarch64 | 36.2 min | 27.4 min | 8.8 min |
| macOS | failed, no runner | failed, no runner | — |

On Linux x86_64 and Windows x86_64 the saving is close to Igor's 20-minute estimate. ARM savings were smaller in this single run. macOS ARM tests were missing because GitHub did not give a runner for two hours.

The published Linux packages are about 300 MB compressed. Windows packages are about 320–330 MB. macOS universal is about 380 MB.

Dmitry's constraint: CI builds and local work have to split. Local builds should stay as they are, so a developer can still edit and rebuild the framework and the application without extra steps. Anton described the same split from earlier work: a heavy library published as a versioned artifact, plus a development mode that clones the library beside the application.

Anton offered to repeat the measurement. On 29 December he had not yet done the multi-run version. Dmitry then started a macOS build on a private runner: [kryksyh/audacity run 52483953415](https://github.com/kryksyh/audacity/actions/runs/52483953415), branch `ci/macbook`. That run was still in progress when this note was written. The hosted `macos-26` jobs in the same workflow were skipped; the active job used a self-hosted label.

## Ideas discussed

### Compile the same code faster

**C++ modules.** Igor listed them first. Anton had already written a short research note and does not treat them as a silver bullet. The note itself was linked in the chat and is not reproduced here. CMake's Apple Clang limitation was raised. Igor said the project can use Clang from LLVM. Anton has never built a Mac application with non-Xcode Clang, and expects possible notarization or other surprises. App Store submission is not a requirement.

**PCH and includes.** Anton asked whether anyone had already done a serious pass on what belongs in the PCH. Igor said that 3–4 years ago he ran a tool that counted includes, and the PCH was built from that. The remaining problem is project headers with a huge include fan-out, not the standard library. Forward declarations are already a coding-guideline rule. Igor listed "use forward declarations everywhere" as another speed option.

**ccache.** Covered above. Anton thinks the Audacity cache fix is a fast win, especially for the extra pull-request builds after CodeRabbit. Igor still would not make ccache the main plan.

**Distributed compilation.** Igor asked about compiling one build across several runners, possibly borrowing runners from another organization to go past 20, and about measuring whether the limit is CPU or network.

**Rewrite in another language.** Mentioned and dropped. Anton joked about Rust. Igor has heard that Rust builds take longer than C++.

### Build and test less

Igor's near-term cuts:

- Manual-test packages only on request.
- Fewer platforms on every pull request. Dmitry later suggested dropping x86 and universal macOS builds for pull requests. Igor later suggested that macOS need not be built for every pull request by default.
- Skip visual tests when `engraving` did not change.
- Skip unit tests for modules that did not change.
- Skip Muse Framework unit tests inside MuseScore Studio and Audacity. Those tests already run in the framework repository.

Anton agrees with stopping some builds, and is unsure what can be dropped. Agent-assisted development implies many tests. Anton Belov is expected to add them in volume, as he already does on UG. Company goals for 2027 include automatic checks at a higher level, so Anton does not see a path that simply stops building macOS.

Anton also asked whether tests should run immediately after the platform build, in RelWithDebInfo, instead of as a separate Debug flow. The quality argument is that Debug tests can pass while optimized builds fail. Chrome and Firefox run tests in every configuration. Igor said Debug was chosen for ASan and asserts. ASan can run in a release-like build, but that build is no longer a real release: it is slower and can assert where a release build would continue. Igor's conclusion was that this may be acceptable for pull requests, and that it would likely increase build time, because optimized compiles take longer. Anton noted that onboarding says the team prefers "and" over "or".

### More machines

Anton proposed self-hosted runners. He has positive experience with them, and no open-source experience: the team could use them internally and leave the community on public runners. He offered to file an IT Support request. Two concerns: someone still has to administer the machines, including Xcode updates, and the size of the machines is unspecified.

Igor's objections:

- At current load, and with more agent traffic, any runner pool can be saturated. Clusters are expensive.
- GitHub-hosted runners look weak next to a typical developer machine. Anton said his average personal machine builds much faster.
- macOS can be built only on macOS.
- One self-hosted runner per platform is probably not enough. Dmitry guessed about three machines, and about 200 GB of cache for active pull requests. Igor said a per-developer runner, or a per-developer cache, would be needed if people switch branches. Dmitry thought a shared cache of that size would be enough.
- Paid GitHub larger runners need a Team or Enterprise plan, and quotas still disappear. On XTZ, a project about a quarter the size of MuseScore Studio, the macOS quota vanished quickly. XTZ uses a physical Mac mini, currently at a host in Germany. Anton mentioned MacStadium bare metal at about $120–$190 per month for M2 Pro / M4 class machines, and that UG already has office Macs.
- Dmitry offered to attach personal machines as an experiment. Igor declined. He noted that the Audacity team had recently collected machine configurations, so there is hardware to choose from.

Dmitry's view of the main pain is repeated pull-request builds after review, with the cache already evicted. Self-hosted runners with a large local cache would help that loop. Recently there were often no free macOS runners at all, or only one or two, while three were needed.

Igor first estimated that GitHub gives about 12 runners at 2 GHz and 2 cores, then corrected himself from screenshots that the allocation is larger. Those screenshots were not preserved. Dmitry added that the larger number only helps when runners are actually free.

### Change the architecture

Igor's longer ideas, marked by him as going deeper:

- Modules currently interact through interfaces and shared data types. If they interacted through commands, and data types were not shared except in core, each module could be versioned and only changed modules would be rebuilt. Half the modules go years without a change and are still rebuilt every time.
- Split View / ViewModel from Domain / Service. That split may happen anyway because of MCP and MuseScore Studio as an engine for web and mobile. Then each module can be cut in two, and the parts talk only through a command bus, without interfaces and without shared types.
- Stop writing product features in C++. Write them as extensions in JS/TS/QML, or HTML. That matches the goal of two weeks from idea to user: easy to implement, deliver, check, and throw away. Application releases would no longer need to ship every two weeks. The applications become platforms for extensions. Igor had this shape in a previous C++/Qt B2B mobile project.

Anton called the module-versioning idea good in a vacuum, depending on which modules and how many. Independent module updates could also ship a 5 MB fix faster. It also complicates the system, so it needs a hard look before anyone commits to it. He first compared the extension idea to a super-app with SDUI. Igor said that is a different thing: extensions would own View/ViewModel, and the domain would stay in C++ behind an API with no UI knowledge. That is closer to frontend and backend inside one application. Anton then described it as clean architecture in a more decoupled form.

The current architecture already has modules, MVVM, and an extension system with QML and JS. Native extension code was added later. The command work in the commands project is moving module traffic toward commands. None of that currently versions or prebuilds modules for CI.

## Two paths

Igor reduced the discussion to two paths:

1. Add capacity. This needs money, organization, and administration.
2. Stop building and testing what did not change. This needs restructuring and engineering time.

He thinks the first path may be cheaper today, and the second will scale better. Anton thinks capacity should first go up by a factor of 2–3, and only then should the team try to go faster inside that capacity.

## Open questions

- What is the MuseScore Studio equivalent of the Audacity prebuilt-framework experiment, including unit tests and visual tests?
- How much of the Windows x64 and unit-test critical path is Muse Framework, and how much is application code?
- What are ccache hit and miss rates on current MuseScore Studio and Audacity pull requests, after the debug-info change?
- Can pull requests restore a cache that matches the compiler flags they actually use, including Debug unit tests versus RelWithDebInfo packages?
- Which pull-request jobs can become on-demand without missing the 2027 automatic-check goals: extra architectures, macOS, visual tests, manual-test packages?
- Can Muse Framework unit tests run only in the framework repository?
- If framework packages are published, where do they live, how are they keyed to a commit, and how does a local checkout keep building the submodule from source?
- Are C++ modules worth a time-boxed experiment with LLVM Clang on macOS?
- What self-hosted or hosted macOS capacity is actually available, including UG machines, and who administers it?
- Is distributed compilation limited by CPU or by network on the current runners?
- How far can module rebuilds be narrowed without changing module interaction from interfaces to commands?

## Follow-up already in motion

- Dmitry's prebuilt-framework experiment on Audacity, including a private macOS runner.
- Anton offered to repeat the timing measurement.
- Anton offered to request self-hosted runners from IT Support.
- Audacity ccache pull request 13165 is still open.
- A 2027 planning conversation on agent-assisted development and automatic checks was mentioned for the next day.
