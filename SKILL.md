---
name: awesome-assem-readme-skill
description: Architect and generate publication-grade GitHub READMEs with bespoke real-artifact visuals, animated motion demo GIFs, adaptive editorial palettes, Mermaid architecture diagrams, and complete GitHub/LinkedIn/X/WhatsApp social preview launch kits (1280x640 OG card, repo topics, and shareable copy). Semantically analyzes any repository (CLI, web app, AI agent, library, mobile app, or document engine) and adapts the visual strategy instead of copying a rigid template. Use whenever the user asks to write, redesign, polish, or launch a GitHub README, create repo demo GIFs or showcase banners, or prepare a repository for open-source sharing.
license: MIT
compatibility: Requires Python 3.10+ with Pillow and ffmpeg for 2-pass palettegen GIF encoding and 1280x640 studio card rendering.
metadata:
  author: Ahmed Assem
  standard: agentskills.io
  version: "1.0.0"
---

# Awesome Assem README Skill

Transform any GitHub repository into a refined, high-trust, Stripe/Linear/Apple-caliber open-source presentation with real-artifact visuals, silky animated demo GIFs, and a complete social sharing package (GitHub Social Preview card for LinkedIn, X, WhatsApp, and Discord).

## When to Use

- Writing a brand-new `README.md` for a public or private GitHub repository.
- Upgrading an existing plain-text README into an elegant, visual, conversion-ready open-source showcase.
- Producing bespoke repo media assets: dual-purpose `1280x640` Hero / Social Preview cards, real-workflow animated demo GIFs, and multi-panel output spreads.
- Preparing a repository for public launch (Social Preview OG image, GitHub About description, discovery topics, and launch posts).

## Step 1: Semantic Repository Analysis (Never Copy a Static Template)

Before writing a single line of Markdown or rendering any image, inspect the actual repository files (`package.json`, `pyproject.toml`, `SKILL.md`, source code, tests, CLI flags, sample outputs, or screenshots) to build a grounded understanding:

1. **Classify the Project Archetype:** Identify whether the repo is a CLI/DevTool, Web App/SaaS, AI Agent/Skill, Library/SDK, PDF/Media Engine, Mobile App, or Data/ML Pipeline.
2. **Extract Real Proof Points:** List only verified commands, real flags, real file paths, real compatibility targets, and concrete engineering problems the project solves. Never invent benchmarks, fake stats, or unverified features.
3. **Read `references/readme-craft.md`:** Select the matching archetype-to-visual strategy and one restrained 3-color editorial palette aligned to the project's domain.

## Step 2: Smart Visual & Motion Strategy Gate

Evaluate what real visual artifacts exist (or can be captured/rendered directly from the project) and present a concise visual plan or interactive choice gate (using your agent's structured question tool if available, or a brief smart proposal):

- **Dual-Purpose Studio Hero & Social Preview (`assets/social-preview.png`, `1280x640` PNG, `< 1 MB`):** Prefer real staggered project visuals (actual UI screens, terminal outputs, rendered PDF pages, or architecture cards) paired with bold editorial typography over abstract clipart. This single studio asset works cleanly BOTH as the README's top hero banner AND as GitHub's Open Graph Social Preview card.
- **Real Workflow Motion Demo GIF (`assets/demo-*.gif`, `12-16 fps`, `< 2.5 MB`):** Build an animated walkthrough from real project frames showing the core user workflow in action (cursor hover/click, live typing, terminal execution, state transitions, or smart decision gates).
- **Real Output Showcase Spread (`assets/showcase-spread.png`, `1440x780` PNG):** Multi-panel studio gallery with soft elevation shadows when the project produces 2-4 distinct visual outputs or screens.
- **Interactive Architecture Diagram (Mermaid):** Include a clean, palette-styled Mermaid flowchart whenever the project has a multi-step pipeline, decision gate, or system architecture.

## Step 3: Generate Studio Visuals & Motion Assets

Use `scripts/readme_studio_kit.py` (or compose custom frame sequences from real project outputs and pass them to `scripts/readme_studio_kit.py gif`) to build all assets cleanly:

```bash
# 1. Generate Dual-Purpose 1280x640 Hero Banner + Social Preview Card (GitHub/LinkedIn/X/WhatsApp)
python3 scripts/readme_studio_kit.py social \
  --title "Your Project Name" \
  --accent-word "Project" \
  --eyebrow "OPEN SOURCE  •  MIT LICENSE" \
  --subtitle "Concise value proposition explaining what the project solves." \
  --platforms "macOS  •  Linux  •  Windows" \
  --pills "Fast,Zero Config,MIT License" \
  --repo-url "github.com/owner/repo-name" \
  --images screen1.png,screen2.png,screen3.png \
  --output assets/social-preview.png

# 2. Generate 1440x780 Multi-Panel Real Output Showcase Spread
python3 scripts/readme_studio_kit.py spread \
  --heading "Real Output Showcase" \
  --subheading "Captured directly from live execution" \
  --images out1.png,out2.png,out3.png \
  --labels "01 • Input,02 • Processing,03 • Result" \
  --output assets/showcase-spread.png

# 3. Encode PNG Frame Sequence (f_0000.png ...) into a Crisp <2.5MB 2-Pass PaletteGen GIF + QC Sheet
python3 scripts/readme_studio_kit.py gif \
  --frames-dir /tmp/demo_frames \
  --fps 14 \
  --output assets/demo-workflow.gif \
  --qc-out /tmp/qc_demo.png
```

## Step 4: Architect the Flagship `README.md`

Write a serene, architectural, scannable `README.md` with zero emoji soup and zero hype filler:

1. **Centered Hero Header:** Embed `assets/social-preview.png` (or a bespoke hero banner), followed by 4-5 flat-square shields (`style=flat-square`), a sharp 2-sentence pitch, and a clean single-row anchor navigation bar (`Live Demo · Architecture · Showcase · Install`).
2. **Live Demo Above the Fold:** Place the primary animated workflow GIF right after the header so visitors grasp the project in 5 seconds.
3. **Architecture & Value Proof:** Combine a concise capability breakdown, a styled Mermaid diagram (when relevant), and a crisp "Problem vs. How This Solves It" or Compatibility Matrix table.
4. **Zero-Friction Installation & Quick Start:** Exact verified copy-pasteable commands (clone, install, run) plus a live downloadable sample link if the project outputs files.
5. **Progressive Disclosure:** Wrap lengthy CLI flag tables, configuration schemas, and directory trees inside collapsible `<details><summary>...</summary></details>` blocks.
6. **Clean Footer:** Author attribution and MIT (or repo-matched) license link.

## Step 5: Complete GitHub Social Sharing & Launch Kit (Mandatory)

Every README build must also equip the user to share their repository cleanly across GitHub, LinkedIn, X, WhatsApp, and Discord:

1. **Social Preview Card (`assets/social-preview.png`):** Verified at exact `1280x640 px`, `< 1 MB`, with `>= 64px` safe margins so messaging apps and social feeds never crop text. Remind the user to upload it once in **GitHub Repo -> Settings -> General -> Social preview -> Edit -> Upload an image** (GitHub does not auto-enable repo files as OG cards).
2. **GitHub About & Discovery Topics:** Provide a crisp 1-line About description and 8-12 relevant GitHub topics (plus a ready `gh repo edit --description "..." --add-topic ...` command).
3. **Ready-to-Share Launch Blurb (Optional):** Offer a tight, natural announcement snippet tailored for LinkedIn, X, or WhatsApp when the user is launching publicly.

## Step 6: Mandatory Visual & Truthfulness QC Gate

Before finalizing or committing:

1. **Visual Inspection:** Open `assets/social-preview.png`, `assets/showcase-spread.png`, and the multi-frame GIF QC contact sheet (`--qc-out`) visually to verify zero clipped text, zero overlapping UI chrome, crisp readability on dark/light GitHub themes, and `>= 64px` OG safe margins.
2. **Truthfulness Audit:** Confirm every command, flag, filename, relative image path (`assets/...`), and claim in `README.md` matches the actual repository on disk.

## Gotchas

- **GitHub OG Image Caching:** After uploading `assets/social-preview.png` in GitHub Settings, WhatsApp and LinkedIn may cache an older preview for a few hours; appending `?v=2` when testing or using LinkedIn Post Inspector refreshes the card.
- **Oversized GIFs:** GitHub degrades or stalls loading on GIFs over `5 MB`. Always use 2-pass `ffmpeg` (`palettegen` + `paletteuse`) and keep each GIF under `2.5 MB` at `12-16 fps`.
- **Real Artifacts Beat Abstract Wireframes:** Whenever real screenshots, terminal outputs, or rendered pages exist, feature them prominently in `social-preview.png` rather than generic abstract illustrations.
- **No Fake Placeholder Cards or Color-Name Jargon:** Never print palette/theme names (e.g., "Deep Navy + Cyan + Gold", "Obsidian + Emerald") or generic fake commands (`$ cli-tool analyze ./src`, `GET /v1/projects/preview`) inside a public README or showcase image. Show real design and real output — let the visuals speak for themselves.
- **Mermaid Clipping Guard:** Never put more than 4 nodes in a single horizontal `flowchart LR` row on GitHub (GitHub's floating pan/zoom buttons clip the rightmost node). Prefer omitting redundant flowcharts or keeping diagrams compact and vertical (`flowchart TD`).
