# The AI Doomer's Guide to Weathering the AIpocalypse

How a household can prepare for cyber, financial and physical failures.

This is a very comprehensive guide to mitigating a wide variety of black swan, worst-case scenarios. It is not a claim that these things will happen, but a guide to weathering them if they did. It is general information, not financial, legal, medical or other professional advice. The views are the author’s own and do not represent those of any employer.

Read it at <https://davidcox.github.io/ai-doomers-guide/>, or as a [PDF](docs/ai-doomers-guide.pdf).

## What is here

| | |
|---|---|
| `guide/guide.dj` | the guide, and the only place to edit it |
| `guide/home.dj` | the home page of the site |
| `build.py` | divides the guide into pages and has Scholium set them |
| `docs/` | the finished site and PDF, as served by GitHub Pages |

## Build

With the `scholium` command at hand:

```sh
python3 build.py path/to/scholium
```

Then commit `docs/`. Nothing in it is edited by hand.
