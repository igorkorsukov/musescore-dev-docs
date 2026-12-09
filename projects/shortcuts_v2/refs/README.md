# References

Reference data for this project. Prefer these files over re-reading the MuseScore sources.

| Reference | Contents |
| --- | --- |
| [mss-4.7-actions.md](mss-4.7-actions.md) | Registered UI actions in MuseScore Studio 4.7.8. Each action has a code, title, description, UI context, shortcut context, and the default shortcut from `shortcuts.xml`. |
| [mss-4.7-actions.csv](mss-4.7-actions.csv) | The same actions as a table. Columns: `code`, `title`, `description`, `ui_context`, `sc_context`, `shortcut`, `module`. |
| [mss-main-commands.md](mss-main-commands.md) | Registered commands in the current MuseScore Studio tree whose availability is `UI`, `All`, or unset. Each command has an id, title, description, and the default shortcut from `shortcuts.json`. |
| [mss-main-commands.csv](mss-main-commands.csv) | The same commands as a table. Columns: `id`, `title`, `description`, `shortcut`, `module`. |
| [mss-4.7-actions-to-main-commands.md](mss-4.7-actions-to-main-commands.md) | Pairs of a 4.7 action and a current command. Matched by title, description, and the call traced as far as NotationInteraction. |
| [mss-4.7-actions-to-main-commands.csv](mss-4.7-actions-to-main-commands.csv) | The same pairs as a table. Columns: `action_code`, `command_id`, `basis`, `call`. |
| [mss-main-commands-renamed-from-4.7.md](mss-main-commands-renamed-from-4.7.md) | Commands whose title differs from the title of the paired 4.7 action, with both descriptions. |
| [mss-main-commands-renamed-from-4.7.csv](mss-main-commands-renamed-from-4.7.csv) | The same commands as a table. Columns: `command_id`, `command_title`, `command_description`, `action_code`, `action_title`, `action_description`. |
| [mss-4.7-actions-removed.md](mss-4.7-actions-removed.md) | 4.7 actions that have no corresponding current command. These actions are removed. |
| [mss-4.7-actions-removed.csv](mss-4.7-actions-removed.csv) | The same actions as a table. Columns: `code`, `title`, `description`. |
