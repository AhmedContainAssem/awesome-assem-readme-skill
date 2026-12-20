<div align="center">

<a href="#see-the-difference">
  <img src="assets/social-preview.png" alt="Awesome Assem README Skill — Visual GitHub README Studio" width="100%" />
</a>

<br />
<br />

<p>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io-090D16?style=flat-square&logo=gitbook&logoColor=10B981" alt="agentskills.io Standard" /></a>
  <img src="https://img.shields.io/badge/OG_Card-1280×640-38BDF8?style=flat-square" alt="1280x640 Social Preview" />
  <img src="https://img.shields.io/badge/Python-3.10%2B-F59E0B?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0F766E?style=flat-square" alt="MIT License" /></a>
</p>

<p>
  <strong>Make every GitHub repository look like a flagship product launch.</strong><br />
  Reads your real codebase, creates bespoke visuals and smooth demo GIFs, and prepares a ready-to-share preview card for GitHub, LinkedIn, X, and WhatsApp.
</p>

<p>
  <a href="#see-the-difference">Demo</a> &nbsp;·&nbsp;
  <a href="#adapts-to-any-project">Visuals</a> &nbsp;·&nbsp;
  <a href="#ready-to-share-everywhere">Social Preview</a> &nbsp;·&nbsp;
  <a href="#installation">Install</a> &nbsp;·&nbsp;
  <a href="#more-skills">More Skills</a>
</p>

</div>

---

## See the Difference

From a plain wall of text to a crisp, scannable showcase built from real project outputs:

<div align="center">
  <img src="assets/demo-transformation.gif" alt="Before and After README Transformation" width="96%" />
</div>

---

## Adapts to Any Project

No rigid templates and no fake placeholder cards. Developer tools, editorial engines, and web apps each get a visual style built around what they actually do:

<div align="center">
  <img src="assets/showcase-visuals.png" alt="Visual Showcase for CLI Tools, Editorial Engines, and Web Apps" width="100%" />
</div>

---

## Ready to Share Everywhere

Every run builds a clean **`1280×640` preview card** (`assets/social-preview.png`) sized safely so your title and visuals never get cropped on LinkedIn, X, WhatsApp, or Discord:

<div align="center">
  <img src="assets/demo-social-previews.gif" alt="Social Preview Rendering Across LinkedIn, X, and WhatsApp" width="96%" />
</div>

---

## Installation

Works with **Antigravity**, **Claude Code**, **Cursor**, **Gemini CLI**, and any [`agentskills.io`](https://agentskills.io) compatible agent.

### 1. Clone into your skills folder

```bash
git clone https://github.com/AhmedContainAssem/awesome-assem-readme-skill.git
```

### 2. Install dependencies

```bash
pip install Pillow
```

Make sure `ffmpeg` is on your `PATH` for smooth 2-pass GIF encoding.

---

<details>
<summary><strong>CLI Reference — <code>scripts/readme_studio_kit.py</code></strong></summary>

<br />

```bash
# 1. Generate 1280x640 Hero Banner + Social Preview Card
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

# 2. Generate 1440x780 Multi-Panel Output Spread
python3 scripts/readme_studio_kit.py spread \
  --heading "Real Output Showcase" \
  --subheading "Captured directly from live execution" \
  --images out1.png,out2.png,out3.png \
  --labels "01 • Input,02 • Processing,03 • Result" \
  --output assets/showcase-spread.png

# 3. Encode PNG Frames (f_0000.png ...) into a Crisp <2.5MB GIF
python3 scripts/readme_studio_kit.py gif \
  --frames-dir /tmp/demo_frames \
  --fps 14 \
  --output assets/demo-workflow.gif \
  --qc-out /tmp/qc_demo.png
```

</details>

<details>
<summary><strong>Repository Structure</strong></summary>

<br />

```text
awesome-assem-readme-skill/
├── SKILL.md                           # Agent workflow, visual standards & QC rules
├── references/
│   └── readme-craft.md                # Visual strategy & OG safe-zone guidelines
├── scripts/
│   └── readme_studio_kit.py           # Renderer for 1280x640 cards, spreads & GIFs
├── assets/
│   ├── social-preview.png             # 1280x640 Hero Banner & Social Preview
│   ├── demo-transformation.gif        # Before & After transformation animation
│   ├── showcase-visuals.png           # Studio showcase across project types
│   └── demo-social-previews.gif       # LinkedIn / X / WhatsApp preview simulator
├── LICENSE                            # MIT License
└── README.md
```

</details>

---

## More Skills

- [**awesome-assem-pdf-skill**](https://github.com/AhmedContainAssem/awesome-assem-pdf-skill) — Editorial magazine-grade PDFs with universal cross-platform interactive AcroForms.

---

<div align="center">

Created by **Ahmed Assem** ([@AhmedContainAssem](https://github.com/AhmedContainAssem)) &nbsp;·&nbsp; [MIT License](LICENSE)

</div>
