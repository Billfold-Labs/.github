# Billfold Labs brand kit

The logo, banner, colors and typeface of Billfold Labs.

## Mark

| Use | File |
| --- | --- |
| Organization picture, 1024 by 1024 | [`avatar.png`](avatar.png), [`avatar.svg`](avatar.svg) |
| Mark | [`mark.svg`](mark.svg) |
| Mark beside the profile page's heading, with clear space under it | [`heading-mark.svg`](heading-mark.svg) |
| Small mark, for under 24 pixels | [`small.svg`](small.svg) |
| Icon with round corners | [`icon.svg`](icon.svg) |

<p>
<img src="avatar.svg" width="128" alt="The organization picture: the word bill in slate on a square of amber">
<img src="mark.svg" width="96" alt="The mark: the word bill in slate on an amber square with round corners">
<img src="small.svg" width="32" alt="The small mark: a slate letter b on an amber square with round corners">
</p>

## Name

| Background | One line | Two lines |
| --- | --- | --- |
| Light | [`horizontal-on-light.svg`](horizontal-on-light.svg) | [`stacked-on-light.svg`](stacked-on-light.svg) |
| Dark | [`horizontal-on-dark.svg`](horizontal-on-dark.svg) | [`stacked-on-dark.svg`](stacked-on-dark.svg) |

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="horizontal-on-dark.svg"><img src="horizontal-on-light.svg" width="360" alt="The name billfold labs on one line, with bill highlighted in amber"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="stacked-on-dark.svg"><img src="stacked-on-light.svg" width="220" alt="The name billfold labs on two lines, with bill highlighted in amber"></picture>
</p>

## Banner and shared-link picture

| Use | Light | Dark |
| --- | --- | --- |
| Banner for computers | [`banner.svg`](banner.svg) | [`banner-dark.svg`](banner-dark.svg) |
| Banner for phones | [`phone.svg`](phone.svg) | [`phone-dark.svg`](phone-dark.svg) |
| Shared link, 1280 by 640 | [`social-preview.png`](social-preview.png) | |

The profile page shows the banner for computers at every width. GitHub cannot follow both the
screen's width and a theme the reader chose.

<p><img src="social-preview.png" width="640" alt="The shared-link picture: billfold labs with bill highlighted, and Know what you pay. Stop what you don’t use. under it, on white"></p>

## Colors

| Name | Code | Use |
| --- | --- | --- |
| Amber | `#E0A03F` | The highlighter and the mark |
| Slate | `#24323F` | Letters on amber and on light backgrounds |
| Mist | `#E8EDF0` | Letters on dark backgrounds |

## Typeface

[Bricolage Grotesque](https://github.com/ateliertriay/bricolage), under the
[SIL Open Font License](fonts/OFL.txt). Extra bold and lowercase for the name, medium for
everything else. Words in the drawn files are paths, so nobody needs the font to see them.

## Badges

<p>
<img src="badges/swift.svg" alt="Swift iPhone app">
<img src="badges/astro.svg" alt="Astro website">
<img src="badges/typescript.svg" alt="TypeScript code">
<img src="badges/bun.svg" alt="Bun checks">
<img src="badges/flox.svg" alt="Flox dev env">
</p>

The badge drawings come from [Simple Icons](https://simpleicons.org), under
[CC0](icons/LICENSE.md). The names and logos they show belong to their owners.
[`private-light.svg`](private-light.svg) and [`private-dark.svg`](private-dark.svg) mark an app
that is not public yet.

## Using the brand

- Write "Billfold Labs" in sentences.
- Keep the mark whole, upright, in its own colors and with space around it.
- Do not suggest that Billfold Labs endorses you.

The app logos in [`logos/`](logos/SOURCES.md) belong to their apps.

## Changing a drawing

Edit [`draw.py`](draw.py), not the drawn files, then run these from the repository's root:

```sh
uv run brand/draw.py
uv run brand/draw.py --check
```
