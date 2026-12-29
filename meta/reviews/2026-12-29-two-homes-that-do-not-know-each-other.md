# Two homes that do not know each other

**2026-12-29.** The owner's model for a second home, written down as stated and then checked against the
tools. It is narrower than the architecture that was being designed against it, and most of what looked like
a blocker does not apply.

## The model, in the owner's terms

- **Homes do not know each other**, in the same way a carrier is not tied to a home.
- **The person says which home to use**, or tells the agent which are available. Nothing in a repository
  routes between them.
- Each home is therefore **completely self-sufficient**: its own identity, its own version line, its own
  records, its own carriers.
- Homes **may connect occasionally to share something** — but that is *an operation*, not a relationship.
  Nothing persists after it.

## What that removes

A survey had listed what assumes a single home. Against this model most of it is not a defect:

| Looked like a blocker | Why it is not |
|---|---|
| `upstream` is the home marker, so a repository is a home **or** a carrier | Nothing needs to be both. A second home sets an empty `upstream` and is a home, full stop |
| A proposal's id seals the carrier but not the home, so the same proposal offered to two homes collides | A proposal goes to the home the person names. Nothing offers one to two homes |
| `splice`, `register`, `align` and `gather` write without checking the target's `upstream` | They are run from a home over the carriers that home knows. There is no shared set |
| One Semantic Versioning line for the whole bundle | Each home's line is its own, which the method already allows for a fork |

**What remains real:** the lookup that finds "the home on this machine" returns the **first** directory in the
machine's manifest that has the release tools, with no tie-break. With two homes on one machine it would
quietly name one of them. A tool that cannot know the answer should say so and let the person choose, which
is the model's own rule applied to the tool.

## The occasional share, and why it is already safe

Checked rather than argued, on two repositories built for it. A private home declares the terms that are its
own (`own_terms`, added the same day). Content naming one of them:

- **passes inside that home** — its own nouns are not a leak in its own files;
- **fails the moment the same file is read in the other home** — a different repository, where the term is
  somebody else's private name.

So a one-off share needs no new machinery and no trust in the sender: the destination's own check is what
stops a private noun from crossing. The direction that matters was already covered for proposals, which are
checked against every term, own terms included, because a proposal is what leaves a repository.

What a sharing operation still has to do by hand: carry the content, and let the receiving home decide
whether to admit it. That is the ordinary admission route and nothing about it is special to homes.

## Status

The stance, the private folder and `own_terms` are built, tested and released into the line. The second home
itself is being prepared. The tie-break in the home lookup is **not** built and is the one piece this model
still asks for.
