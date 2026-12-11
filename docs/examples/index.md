# Examples

Tests tell you whether the code does what its author expected. These examples
help you see what a change does with real data, and whether it affects the
components that depend on it.

| Example | Use it when |
|---|---|
| [Sandbox environment](sandbox.md) | You want Perceval and Chronicler from `main` in one place, to produce test data |
| [Fetch items with Perceval](perceval-items.md) | A PR changes a Perceval backend, or you need input for Chronicler |
| [Generate events with Chronicler](chronicler-events.md) | You need GrimoireLab events, from the command line or from Python |
| [Explore events with jq](explore-events.md) | You want to look at events by type, field or commit |
| [Compare a branch with main](compare-branches.md) | A PR changes what a component produces |
| [Test a change in a dependent component](cross-component.md) | A PR in one component may break another (toolkit → all, Chronicler → core) |
| [Watch a real RQ worker](rq-worker.md) | A PR changes how core's scheduler handles running jobs |

All examples use the public repository
[chaoss/grimoirelab-toolkit](https://github.com/chaoss/grimoirelab-toolkit)
as data: it is small and fetching it needs no token. Any public Git repository
works.
