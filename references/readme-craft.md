# Flagship README Craft & Visual Design System

Reference guide for `awesome-assem-readme-skill`. Consult this guide when selecting visual assets, color systems, layout rhythm, and social preview specifications for any repository.

## 1. Archetype-to-Visual-Asset Mapping (Semantic Adaptation)

Never force the same template onto every repository. Match the visual proof to what the project actually does:

| Repository Archetype | Best Hero Visual (Right Side of `1280x640` Card) | Best Animated Motion Demo (`.gif`) | Best Secondary Proof |
| :--- | :--- | :--- | :--- |
| **CLI / DevTool / Package** | Crisp syntax-highlighted terminal window showing a real command & colored output | Animated terminal typing + live command execution & result highlight | Benchmark / before-vs-after comparison table |
| **Web App / SaaS / Dashboard** | 2-3 staggered real app screens (desktop + mobile frame) with soft drop shadows | Real interactive UI walkthrough (cursor hover, click, live state change) | 3-4 panel feature showcase spread (`1440x780`) |
| **AI Agent / Skill / Framework** | Real artifact produced by the agent + clean architecture node visual | Smart Decision Gate / tool-calling workflow -> real output reveal | Mermaid orchestration flowchart + compatibility matrix |
| **PDF / Document / Media Engine** | Staggered 3-page real rendered document fan | Real page navigation + clicking/typing/rendering in motion | 4-page studio spread (`1440x780`) |
| **Library / SDK / API** | Clean 8-line minimal code snippet card paired with structured output card | Request -> response or before/after code transformation animation | Collapsible API reference + quick-start snippet |
| **Mobile App / Game** | 2-3 angled device mockups showing real in-app / gameplay frames | Smooth 12-16fps real gameplay or gesture flow clip | Platform support matrix & release links |

## 2. Domain-Adaptive Editorial Palettes

Choose one restrained 3-color palette matched to the project's domain (1 deep canvas, 1 primary accent, 1 warm/contrast secondary accent). Avoid rainbow gradients and neon clutter:

- **AI Systems & Engineering:** Canvas `#060E1F`, Primary `#00D2FF`, Secondary `#F59E0B`
- **Developer Tools & CLI:** Canvas `#0B1117`, Primary `#10B981`, Secondary `#38BDF8`
- **Design, Media & Creative:** Canvas `#11101B`, Primary `#A78BFA`, Secondary `#F472B6`
- **Data, FinTech & Analytics:** Canvas `#0A1622`, Primary `#14B8A6`, Secondary `#FBBF24`
- **Security & Infrastructure:** Canvas `#0F1419`, Primary `#EF4444`, Secondary `#94A3B8`

## 3. Elegance & Restraint Rules

- **Zero Emoji Soup:** Do not prefix every heading or bullet with random emojis. Let clean typography, horizontal rhythm, crisp tables, and real visuals carry the authority.
- **Minimalist Badge Strip:** Keep badges to `4-5` high-signal flat-square (`style=flat-square`) shields (e.g., Standard/Runtime, Version/Build, Platforms, License) in one centered row.
- **Scannable Hierarchy:** Keep the top viewport (Hero Banner + Badges + 2-sentence Pitch + Anchor Navigation) tight so visitors immediately see the Live Demo GIF without endless scrolling.
- **Progressive Disclosure:** Tuck long CLI flag references, environment variables, and directory trees inside collapsible `<details><summary>...</summary></details>` blocks so the main page stays serene and architectural.
- **Real Artifacts Over Abstract Wireframes:** Whenever the project produces visible output (UI, PDF, CLI output, charts, images), showcase the real artifact in the hero and GIFs rather than abstract geometric placeholders.

## 4. Social Sharing & Open Graph Specifications (GitHub, LinkedIn, X, WhatsApp)

- **Exact Dimensions:** `1280 x 640 px` (2:1 aspect ratio), PNG format, strictly `< 1 MB` (target `250-550 KB` via `optimize=True`).
- **Safe Margins:** Keep all text and critical visual focal points inside a `>= 64px` safe zone on all four edges so WhatsApp squares, LinkedIn link cards, X cards, and Discord embeds never clip headlines or URLs.
- **Dual-Purpose Efficiency:** A crisp `1280x640` studio card featuring real project visuals on the right and bold editorial typography on the left works seamlessly BOTH as the GitHub Social Preview (`Settings -> General -> Social preview`) AND as the README's top hero banner.
- **GIF Encoding Budget:** Encode all README GIFs with 2-pass `ffmpeg` (`palettegen=max_colors=192:stats_mode=diff` + `paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle`) at `12-16 fps`, keeping each GIF under `2.5 MB` for instant GitHub CDN rendering on desktop and mobile.
