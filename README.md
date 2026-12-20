<div align="center">

<a href="#before--after-transformation">
  <img src="assets/social-preview.png" alt="Awesome Assem README Skill — Semantic GitHub README Studio with Real-Artifact Visuals, Motion GIFs & Social Launch Kits" width="100%" />
</a>

<br />
<br />

<p>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io-090D16?style=flat-square&logo=gitbook&logoColor=10B981" alt="agentskills.io Standard" /></a>
  <img src="https://img.shields.io/badge/Mode-Semantic_&_Adaptive-10B981?style=flat-square" alt="Semantic & Adaptive" />
  <img src="https://img.shields.io/badge/OG_Card-1280×640_Safe--Zone-38BDF8?style=flat-square" alt="1280x640 Social Preview" />
  <img src="https://img.shields.io/badge/Python-3.10%2B-F59E0B?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0F766E?style=flat-square" alt="MIT License" /></a>
</p>

<p>
  <strong>Turn any AI coding or general agent into an open-source art director and launch engineer.</strong><br />
  Semantically inspects your repository, adapts its palette and visual strategy to your project's archetype, renders real-artifact motion GIFs, and ships a complete GitHub, LinkedIn, X, and WhatsApp social preview kit.
</p>

<p>
  <a href="#before--after-transformation">Live Transformation</a> &nbsp;·&nbsp;
  <a href="#semantic-adaptation">Semantic Adaptation</a> &nbsp;·&nbsp;
  <a href="#social-sharing-launch-kit">Social Launch Kit</a> &nbsp;·&nbsp;
  <a href="#installation">Install</a> &nbsp;·&nbsp;
  <a href="#more-skills-by-ahmed-assem">More Skills</a>
</p>

</div>

---

## Before & After Transformation

No generic templates, no emoji soup, and no invented claims. The agent reads your actual codebase, captures or renders real project artifacts, and upgrades a plain README into an editorial showcase:

<div align="center">
  <img src="assets/demo-transformation.gif" alt="Live Before and After README Transformation Demo" width="96%" />
</div>

---

## Semantic Adaptation

A CLI tool should not look like a PDF studio, and a SaaS dashboard should not look like a Python SDK. Before writing a single line of Markdown, **Awesome Assem README Skill** classifies your repository and adapts its visual proof, palette, and motion assets automatically:

<div align="center">
  <img src="assets/archetypes-gallery.png" alt="Semantic Adaptation Across CLI, AI Agent, Document Engine, and Web App Archetypes" width="100%" />
</div>

```mermaid
flowchart LR
    A["Inspect Repository\n(Code, CLI, Outputs, Docs)"] --> B["Classify Archetype\n(CLI / Web / AI / SDK / PDF)"]
    B --> C["Select Adaptive Palette\n& Real Artifact Strategy"]
    C --> D["Render Studio Visuals\n1280x640 OG + 2-Pass GIFs"]
    D --> E["Author Refined README\n+ Verified Commands Only"]
    E --> F["Visual & Truthfulness QC\n+ Social Launch Kit"]

    style A fill:#090D16,stroke:#38BDF8,color:#F8FAFC
    style B fill:#111827,stroke:#10B981,color:#F8FAFC
    style C fill:#111827,stroke:#F59E0B,color:#F8FAFC
    style D fill:#0F1E2E,stroke:#10B981,color:#F8FAFC
    style E fill:#0F1E2E,stroke:#38BDF8,color:#F8FAFC
    style F fill:#0F2922,stroke:#10B981,color:#F8FAFC
```

---

## Social Sharing Launch Kit

A great repository deserves to look sharp the second you drop its link in a chat or feed. Every run automatically builds a **dual-purpose `1280×640` Studio Card** (`assets/social-preview.png`, `< 1 MB`, `>= 64px` safe margins) that serves both as your README hero banner and your GitHub Social Preview — verified against cropping across **LinkedIn, X (Twitter), WhatsApp, and Discord**:

<div align="center">
  <img src="assets/demo-social-previews.gif" alt="Live Social Preview Rendering Across LinkedIn, X, and WhatsApp" width="96%" />
</div>

| Launch Asset | Specification | Purpose |
| :--- | :--- | :--- |
| **`assets/social-preview.png`** | `1280×640` PNG, `< 1 MB`, `64px` safe margins | Dual-purpose README Hero + GitHub/LinkedIn/X/WhatsApp OG card |
| **Motion Demo GIFs** | `12-16 fps`, 2-pass `ffmpeg palettegen`, `< 2.5 MB` | Real workflow proof that renders instantly on GitHub desktop & mobile |
| **Output Showcase Spread** | `1440×780` PNG studio gallery | Multi-panel visual proof of real screens, pages, or terminal outputs |
| **Discovery Metadata** | 1-line About + 8–12 GitHub Topics + `gh repo edit` | Instant search visibility and clean repository positioning |

---

## Why This Beats Generic AI READMEs

| Generic AI README | Awesome Assem README Skill |
| :--- | :--- |
| Walls of text and emoji-stuffed bullet lists | Restrained editorial hierarchy with collapsible `<details>` reference blocks |
| Abstract clipart or broken external image URLs | Real project outputs staged inside a `1280×640` studio card + local `assets/` |
| Zero motion proof of how the tool actually works | Crisp 2-pass `ffmpeg` demo GIFs generated directly from real workflows |
| Forgets social sharing (plain text link on WhatsApp/LinkedIn) | Ships a safe-zone `1280×640` OG Social Preview + repo topics + upload guide |
| Hallucinates CLI flags, benchmarks, or install steps | Mandatory truthfulness audit verifying every command and path against disk |

---

## Installation

Compliant with the [**agentskills.io**](https://agentskills.io) open standard — works out of the box with **Antigravity**, **Claude Code**, **Cursor**, **Gemini CLI**, and any `SKILL.md`-compatible agent.

### 1. Clone into your agent's skills directory

```bash
git clone https://github.com/AhmedContainAssem/awesome-assem-readme-skill.git
```

Place the `awesome-assem-readme-skill/` folder inside your agent's skills path (for example `.agent/skills/`, `~/.claude/skills/`, or Antigravity's skills folder).

### 2. Install studio helper dependencies

```bash
pip install Pillow
```

Ensure `ffmpeg` is available on your `PATH` for 2-pass `palettegen` GIF encoding.

---

<details>
<summary><strong>CLI Reference — <code>scripts/readme_studio_kit.py</code></strong></summary>

<br />

```bash
# 1. Generate Dual-Purpose 1280x640 Hero Banner + Social Preview Card
python3 scripts/readme_studio_kit.py social \
  --title "Your Project Name" \
  --accent-word "Project" \
  --eyebrow "OPEN SOURCE  •  MIT LICENSE" \
  --subtitle "Concise value proposition explaining what your repository solves." \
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

# 3. Encode PNG Frames (f_0000.png ...) into a Crisp <2.5MB 2-Pass GIF + QC Sheet
python3 scripts/readme_studio_kit.py gif \
  --frames-dir /tmp/demo_frames \
  --fps 14 \
  --output assets/demo-workflow.gif \
  --qc-out /tmp/qc_demo.png
```

</details>

<details>
<summary><strong>Repository Structure (<code>agentskills.io</code> Compliant)</strong></summary>

<br />

```text
awesome-assem-readme-skill/
├── SKILL.md                           # Semantic workflow, visual gate, launch kit & QC rules
├── references/
│   └── readme-craft.md                # Archetype mapping, adaptive palettes & OG safe-zone specs
├── scripts/
│   └── readme_studio_kit.py           # Studio renderer for 1280x640 OG cards, spreads & 2-pass GIFs
├── assets/
│   ├── social-preview.png             # Dual-purpose 1280x640 Hero Banner & OG Social Preview
│   ├── demo-transformation.gif        # Before -> Semantic Scan -> After wipe animation
│   ├── demo-social-previews.gif       # LinkedIn / X / WhatsApp live preview simulator
│   └── archetypes-gallery.png         # Semantic adaptation across project archetypes
├── LICENSE                            # MIT License
└── README.md
```

</details>

---

## More Skills by Ahmed Assem

- [**awesome-assem-pdf-skill**](https://github.com/AhmedContainAssem/awesome-assem-pdf-skill) — Publication-grade editorial PDFs with universal interactive ISO 32000-1 AcroForms engineered for Apple PDFKit, Android Google Drive, Chrome, Firefox, and Adobe Acrobat.

---

<div align="center">

Created by **Ahmed Assem** ([@AhmedContainAssem](https://github.com/AhmedContainAssem)) &nbsp;·&nbsp; Released under the [MIT License](LICENSE)

</div>
