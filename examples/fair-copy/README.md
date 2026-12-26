# Example: Fair Copy

This folder is what the skill produced from one short author brief, [author-brief.md](author-brief.md), in a single unattended run. The skill's output was not edited by hand; this page and the author's brief are the only files added. It is here to show what a novel's folder looks like after chapter 1, not as a model of good fiction.

The author could not be asked anything during the run, so the settings and the brief are marked as not confirmed, and the main decisions the model made are listed under "Choices made by the AI". It did not list every small one, which is a fair picture of how closely a model follows the rule.

| File | What it is |
|---|---|
| [author-brief.md](author-brief.md) | What the author gave |
| [brief.md](brief.md) | The same, put into the skill's brief shape, with the model's choices marked |
| [_SETTINGS.md](_SETTINGS.md) | The settings every later session reads first |
| [progress.md](progress.md) | Provisional plan, calendar, and the state after chapter 1 |
| [notes/](notes/) | Characters, the place, the system and the power ladder |
| [chapters/001 A Signed Receipt.md](chapters/001%20A%20Signed%20Receipt.md) | Chapter 1 |

To run the check script on it:

```bash
python3 skills/ai-novelist/scripts/check.py examples/fair-copy 1
```
