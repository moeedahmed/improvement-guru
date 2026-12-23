# DESIGN.md: Improvement Guru

The look rules for anything visual in this repo. They are the shared warm-light house system, locked on 28 October 2026. This repo's own docs record no separate design choices.

## Character

A page a doctor trusts in five seconds: calm, warm, trustworthy, easy to read first and clever second.

## Colours

| Role | Light (default) | Dark |
|---|---|---|
| Ground | `#F5F3E9` cream | `#1B1915` warm charcoal (soft dark grey `#202124` accepted) |
| Card surface | `#FBFAF3` | `#24211C` |
| Hairline border | `#DCD8C4` | `#38342C` |
| Primary text | `#25382F` deep green | `#F1ECE0` |
| Muted text | `#5D6B62` | `#A89F8C` |
| Accent | `#226751` forest green, the only accent | `#3FB394` lifted green (amber `#D8B26E` also accepted) |

- Dark follows `prefers-color-scheme`, plus a manual toggle where one is provided.
- In dark mode, never pure black, green-black or pure white glare.
- Keep the red and green that carry meaning separate from the accent.

## Type

- Headlines: Source Serif 4 (500 or 600), with Georgia as fallback.
- Body and controls: Source Sans 3, with `system-ui` as fallback. Small labels may use Inter.
- Body text about 17 to 18px, about 65 characters per line, strong heading contrast, sentence case.

## Space, shape and motion

- Generous space: one idea per section, few items at a glance.
- Gently rounded 12px cards, pill buttons and hairline borders. Nested corners: inner radius = outer radius minus the gap, when the gap is under 32px and the result is over 2px.
- No shadows, neon, decorative gradients, thin coloured side stripes, NHS-style blue or playful bright clutter.
- Calm motion only: fade-in and gentle staggered reveals. No spring, slide or ambient loops. Respect `prefers-reduced-motion`.

## Where things live

- Decisions: [docs/design/decisions.md](docs/design/decisions.md)
- Approved screens: [docs/design/screens/](docs/design/screens/)
