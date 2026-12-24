# Policies

How we decide whether a contribution is good, for people and for agents. The rules are the same for both.

| Read | If you |
|---|---|
| [content.md](content.md) | write or change text, numbers or data |
| [design.md](design.md) | plan a topic, draw a figure or change a page |
| [writing.md](writing.md) | plan a chapter, or revise one that is correct but hard to learn from |
| [de-slop.md](de-slop.md) | write text, or repair text that is confusing or padded |
| [review.md](review.md) | review or merge a change |
| [agents.md](agents.md) | work with an AI agent, or are one |
| [RULES.md](RULES.md) | want every rule on one page |

## How it works

Each rule has a permanent id, one sentence saying what it demands, and a reason. They all live in one file, [`rules.toml`](rules.toml). A rule is enforced in one of two ways.

- **Check**: [`check.py`](check.py) decides. The same files always give the same verdict, because the fast checks use no clock, no network and no judgement. It needs only Python and git.
- **Review**: a person decides, because the question needs judgement. Reviewers quote the id, so a comment can be as short as "FACT-1: where is this from?"

We prefer a check wherever a machine can decide without false alarms. A rule that cries wolf teaches people to ignore all of them.

| Where | What runs |
|---|---|
| On your computer | the git hooks in [`hooks/`](hooks), after `git config core.hooksPath policies/hooks` |
| On GitHub | [`policy.yml`](../.github/workflows/policy.yml): all checks, the checker's own tests and every program in the text |
| On GitHub | [`rebuild.yml`](../.github/workflows/rebuild.yml): builds each course whose text changed. After a merge it also commits the pages and the counts in the catalogue |

Hooks are a convenience and can be skipped. The run on GitHub is the one that counts.

## Which source wins

1. The law, and the licence of whatever you use.
2. [`rules.toml`](rules.toml).
3. The guides in this folder.
4. `AGENTS.md` and other summaries.

If two of them disagree, follow the higher one and report the conflict.

## Changing a rule

Anyone may propose a change. Put it in a pull request of its own, never together with the work that it would allow (AGENT-3).

1. Edit [`rules.toml`](rules.toml). For a new rule, take the next free number. Never reuse one.
2. For a check, write the function in [`check.py`](check.py) and add at least one example that breaks the rule to [`test_check.py`](test_check.py). POL-1 fails without it.
3. Run `python3 policies/check.py --write-rules`, then `python3 policies/test_check.py`.
4. Bring existing material into line in the same pull request, or say why the rule applies only from now on.

A good rule has a reason you could explain to a newcomer, prevents a mistake that has happened or plainly will, and costs less than that mistake. Delete rules that stop earning their place.

## Exceptions

Add an entry to [`waivers.toml`](waivers.toml) with the rule, the path, the reason and the maintainer who approved it. A waiver that no longer suppresses anything fails the check (POL-2), so exceptions do not pile up. Secrets (REPO-5) and the policy rules themselves cannot be waived.
