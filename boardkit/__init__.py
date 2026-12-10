"""boardkit: the curses-free TUI engine behind marshal-board and dash-tui.

text     cell-width aware clipping/wrapping, glyphs, control-char cleaning
styles   256/8-colour style tables (curses attrs resolved lazily)
layout   tiers, boxes, viewport scrolling
cursor   UIState, pure key handling, overlay/expansion bookkeeping
panels   boxed panels in a flow layout, grids, panel focus, the z zoom (tjq1)
workers  Runner, SourceWorker, Coalescer, Gen
expand   background expansion fetches with token ownership
app      the curses loop, clipboard, herdr pane jump and split, url open
windows  the board: … herdr tabs: list, switch ([ / ]), count; the herdr CLI helper
context  the registry: name, schema, snapshot path, launch command, tab label
launcher board <context>: one herdr tab per context, focused when it exists

Nothing here imports curses at module level.

Version rule (erzg): a commit that changes what a board draws bumps
__version__ in the same commit. That covers tier thresholds, layout, boxes,
panels, glyphs, colours and text formatting, and also the standard keymap and
the registry. The version is the date of the bump, YYYY.MM.DD; a second bump
on one day appends .01, then .02, always two digits: consumers compare the
version as a string, where .10 sorts before .9. It only ever increases.
Before such a change lands, check every consumer:
  repoman-board     calls layout.tier_for
  routing-board     draws with panels
  experiment-board  draws with layout
  dash-tui          calls layout.tier_for; lives in another repository, pins
                    BOARDKIT_MIN_VERSION and keeps hashes of rendered frames

Published to https://github.com/ito-works/boardkit by ops/repoman/bin/boardkit-publish after each landing (S3d).
"""

# y9nb: the contract S3's dash-tui pins against (the standard keymap,
# [ / ], the registry). 6swq: J / K joined the standard keymap, so a board
# that bound either to its own action is refused at startup. erzg: the first
# version that promises the dashboard tier from 120 columns (it was 140; zcss
# changed it under 2026.09.25), the 1-9 panel keys' "zoom" action, the herdr
# launcher and the 256-colour yellow.
__version__ = "2026.12.10"
