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
| `licenses/` | the licenses of the fonts and scripts that the site carries |
| `docs/` | the finished site and PDF, as served by GitHub Pages |

## Build

With the `scholium` command at hand:

```sh
python3 build.py path/to/scholium
```

Then commit `docs/`. Nothing in it is edited by hand.

## License

The guide, its figures and its website text are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the full text is in [LICENSE](LICENSE). You may share and adapt them for any purpose if you:

- credit "The AI Doomer's Guide to Weathering the AIpocalypse", with a link to this repository or the site;
- link to the license; and
- say whether you made changes. Please take particular care to mark any change to a dose, a temperature or a safety warning.

The license does not cover what the site is built with. Scholium's scripts and styles are under the MIT License, and the fonts (Libertinus, Hanken Grotesk and Commit Mono) are under the SIL Open Font License 1.1. Their texts are in [licenses/](licenses).
