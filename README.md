# Linear Algebra Visualizations

Visualizing linear algebra concepts geometrically and intuitively using the community edition of the `manim` animation package.

## Project Structure

- `mac_py_3_12_4_requirements.txt` — Python package versions (manim, numpy, sympy)
- `manim.cfg` — Global render settings (quality, dark background, output dir, cache flushing)
- `render.sh` — Render one concept and keep only the final `.mp4` (prunes all caches)
- `src/manim/` — Shared toolbox: reusable colors and helpers (`utils.py`)
- `src/concepts/` — One independent file per concept (`NN_topic.py`)
- `media/` — Auto-generated render output (videos only; git-ignored)

## Setup (macOS)

Manim wraps native libraries (Cairo/Pango graphics, FFmpeg video, LaTeX math), so this is more than a `pip install`.

- **1. Python** — Confirm global Python 3.12.4: `python3 --version`
- **2. Homebrew** — Confirm it exists: `which brew`. If missing, install from an **admin** account via the official script at https://brew.sh
- **3. Non-admin permission fix** — If your daily user is *not* an admin, Homebrew installs/casks fail. From an **admin** terminal (`su - <admin-user>`), grant your standard user group access:
  ```bash
  sudo chown -R <your-username>:staff /opt/homebrew
  sudo chmod -R g+w /opt/homebrew
  ```
- **4. Shell PATH** — Ensure Homebrew loads, then Python 3.12 wins over any brew-installed Python. In `~/.zprofile`:
  ```bash
  eval "$(/opt/homebrew/bin/brew shellenv)"
  export PATH="/Library/Frameworks/Python.framework/Versions/3.12/bin:$PATH"
  ```
- **5. Graphics + video libs** — `brew install ffmpeg pkg-config cairo pango`
- **6. LaTeX (for math labels)** — BasicTeX (~90MB; avoid the 6.9GB MacTeX). The `.pkg` installer needs admin:
  ```bash
  brew install --cask basictex                       # run from an admin account
  eval "$(/usr/libexec/path_helper)"
  sudo tlmgr update --self
  sudo tlmgr install standalone preview doublestroke relsize \
       fundus-calligra wasysym physics cm-super babel-english
  ```
- **7. dvisvgm (DVI→SVG converter)** — `brew install dvisvgm` (this pulls in Homebrew `texlive`). Then point its kpathsea at the texlive tree by adding to `~/.zprofile`:
  ```bash
  export TEXMFROOT="/opt/homebrew/opt/texlive/share"
  export TEXMFDIST="/opt/homebrew/opt/texlive/share/texmf-dist"
  export TEXMFCNF="/opt/homebrew/opt/texlive/share/texmf-dist/web2c"
  ```
- **8. Python packages** — `pip3 install -r mac_py_3_12_4_requirements.txt`
- **9. Verify** — Open a new terminal and render the test scene (below). It should produce `media/videos/VerificationTest.mp4` with a grid, a vector, and a typeset math label.

## Rendering a Concept

Use the wrapper script — it renders the scene, derives the output name from the
file prefix, then deletes every cache so only the final video remains:

```bash
./render.sh src/concepts/01_vectors.py Vectors          # quality from manim.cfg
./render.sh src/concepts/01_vectors.py Vectors -ql       # fast low-quality preview
```

Equivalent raw command (if you don't want the auto-cleanup):

```bash
PYTHONPATH=. python3 -m manim -qm -o 01_vectors src/concepts/01_vectors.py Vectors
```
- `PYTHONPATH=.` — resolves the `src` package from the repo root
- `python3 -m manim` — invokes Manim under the correct interpreter (the bare `manim` command may not be on `PATH`)
- `-o 01_vectors` — output filename (Scene classes can't start with a digit, so the file prefix is set explicitly)

## Conventions & Best Practices

Follow these so the project stays consistent and easy to extend (for humans and AI assistants alike):

**Structure & naming**
- One self-contained concept per file in `src/concepts/`, named `NN_topic.py` (e.g. `02_linear_combinations.py`).
- Prefer a single `Scene` per file that flows through the whole topic in sequence, producing one combined video. If a file has multiple scenes, output as `NN_topic_concept_1.mp4`, `_2`, …
- Break each scene into small private `_section()` methods called in order from `construct()`; keep method definition order matching playback order.
- Put anything reusable (colors, plane/vector factories, **animation templates**) in `src/manim/utils.py` — never duplicate it per concept.

**Templates & consistency**
- Recurring ideas must look and behave identically across concepts. Reuse the shared templates in `src/manim/utils.py` (`moving_scaled_vector`, `combination_parts`, `coeff_readout`, …) instead of hand-rolling a new variant each time.
- If a concept needs a new recurring pattern, add it to `utils.py` as a reusable helper so later concepts inherit the same look.

**Captions & Pedagogical Scoping (Strict Rules)**
- **Never invent on-screen text.** Do not add or change any title, note, or label wording without the user's explicit approval — always ask for the exact wording first.
- **Mandatory LaTeX Math Rendering (GLOBAL MANDATORY RULE):** NEVER use raw ASCII text or plain `Text()` for mathematical symbols, vector spaces, or vector notation (e.g. NEVER write raw `R, R^2, R^n, U ∩ V, u+v`). EVERY title, caption, note, and label containing ANY math symbol, vector, or set notation MUST be rendered using LaTeX math (`MathTex`) with proper LaTeX formatting (`\mathbb{R}, \mathbb{R}^2, \mathbb{R}^n, \vec{v}, U \cap V`). Plain `Text()` for math titles or notes is strictly prohibited.
- **Strict Curriculum Scoping (Do Not Jump the Gun):** NEVER introduce terminology, notation, or concepts that the series hasn't defined yet (e.g., avoid matrices, matrix multiplication, transformation matrices, or basis changes until explicitly introduced by the curriculum). Stick strictly to currently established concepts (e.g., column vectors $\begin{bmatrix} x \\ y \end{bmatrix}$, linear combinations $\alpha\vec{u}+\beta\vec{v}$, span, linear independence).
- **Typography Consistency:** Always format bottom notes and captions using `MathTex(r"\text{...}")` for uniform LaTeX Computer Modern rendering across all videos.
- Use rigorous notation: vectors are typeset with LaTeX arrows (`\vec{v}`); scalars are Greek letters ($\alpha, \beta, \gamma$); vectors are $u, v, w$.
- **Exact Mathematical Definition Rule:** Always state core definitions with strict mathematical precision (e.g. *"A non-empty subset S of a Vector Space V is a Subspace..."*).

**Visual Foundations & Edge Cases (Strict Base Rules)**
- **Spatial Layout Zone Rule (GLOBAL BASE RULE):**
  - **Top Zone ($y > 3.0$):** Exclusively reserved for section titles (`_title()`).
  - **Bottom Zone ($y < -2.8$):** Exclusively reserved for section notes (`_note()`).
  - **Middle Zone ($-2.5 \le y \le 2.0$):** Reserved for vector geometry. Upward-pointing vectors (e.g. $[1, 2, 0]$) must place labels off-axis (`RIGHT` or `DR`) so labels stay below $y = 2.0$ and never collide with top titles or question boxes. Always fade out previous label groups before creating new text prompts.
- **Background Plane Control Rule (GLOBAL MANDATORY RULE):** When presenting pure text, formula cards, set definitions, or summary lists without active geometric vectors, hide (`FadeOut`) the `NumberPlane` grid plane so text renders cleanly on a dark background without grid lines cutting through. Bring back (`FadeIn`) the `NumberPlane` grid ONLY when animating spatial geometry, vectors, lines, coordinate axes, or vector arithmetic.
- **Interactive Pedagogical Pacing Rule (GLOBAL MANDATORY RULE):** Never dump all 3 vector space conditions at once. Present each condition sequentially: `Condition 1 -> Visual -> Pause (wait(1.8)) -> Condition 2 -> Visual -> Pause -> Condition 3 -> Visual -> Pause -> Conclusion`. Deliberate pauses (`self.wait(1.8)`) after each visual are mandatory for viewer reflection.
- **Origin Alignment & Dynamic Sampling Rule:** In Condition 2 (Addition), vectors $\vec{u}$ and $\vec{v}$ MUST both originate at the origin $(0,0)$. Tip-to-tail / parallelogram construction is drawn from the origin. Sample 3–4 vector pairs dynamically per concept rather than static snapshots. Drive scalar scaling continuously ($c \in [-2, 2]$) using `ValueTracker`.
- **Zero Visual Pass-Through (GLOBAL BASE RULE):** NO line, vector shaft, arrow, or grid element may cut through any text, label, or math expression. All text labels must be protected by a `BackgroundRectangle(fill_opacity=0.85, buff=0.08)`.
- **Summary Box Screen Bounds Rule (Zero Cutoff Rule):** Summary text cards must NEVER exceed screen width ($12.0$ units). Always check `if summary_box.width > 12.0: summary_box.scale_to_fit_width(12.0)` or split long lines into concise multi-line math text so text NEVER cuts off at screen edges.
- **Dim Base Vector Reference Rule:** When animating a scaling or moving vector ($\alpha\vec{v}$ or $\beta\vec{v}$), always keep the original base vector $\vec{v}$ visible as a static, dimmed reference arrow (`opacity = 0.35`). The viewer must never lose track of the underlying unit/base vector while the darker dynamic vector sweeps.
- **Component Projections:** Use `component_breakdown()` from `utils.py` to visually project vectors into horizontal ($x$) and vertical ($y$) component arrows when explaining coordinate mechanics.
- **Zero Vector Edge Cases:** Always address the zero vector ($\vec{0} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$) edge case (magnitude 0, origin point) when discussing scalar multiples, spans, or linear dependence.
- **Vector Subtraction Dual View:** Present subtraction using both Method 1 ($\vec{u} + (-\vec{v})$ tip-to-tail) and Method 2 (direct tip-to-tip displacement arrow pointing from the tip of $\vec{v}$ to the tip of $\vec{u}$).

**Colour convention (vectors)**
- `u` → blue (`VEC_A_COLOR`), `v` → red (`VEC_B_COLOR`), `w` → teal (`VEC_C_COLOR`).
- The final result/answer of a section → yellow (`RESULT_COLOR`).
- Intermediate pieces keep their source colour; only the answer turns yellow. Negating/scaling a vector does **not** change its colour (it's still the same vector).

**Scene building**
- Start every scene from a shared `create_plane()` grid; keep it persistent and fade only the per-section mobjects between sections (a `_reset()` helper).
- Every concept scene file MUST end with a dedicated `_summary()` section called at the end of `construct()`, recapping all key concepts on a clean dark background (`FadeOut(self.plane)`).
- Add readable captions: a title pinned to the top edge, an explanatory note at the bottom, both on a semi-transparent black background rectangle for legibility on the dark theme.
- Use tip-to-tail arrows for addition/subtraction and show the construction (slide copies, parallelogram) before revealing the result.
- For continuously changing quantities (e.g. a scaling factor), drive them with a `ValueTracker` + `always_redraw`, and display live numbers with `DecimalNumber` — **never** rebuild `MathTex`/`Tex` every frame (LaTeX recompiles are slow).
- Guard against degenerate geometry (e.g. a zero-length `Vector` at scale 0 → draw a `Dot` instead).
- Space labels along their own arrow shafts (midpoints) so coincident tips don't overlap.

**Shared Code Regression Prevention (GROUND TRUTH RULE)**
- **Zero Regression Guarantee:** Any changes to shared code in `src/manim/utils.py` or global configuration must NEVER silently break or alter existing videos (e.g., Video 01 or Video 02). Whenever common utilities or shared visual helpers are updated, ALL previous concept videos MUST be re-rendered and verified alongside the new video script.

**Rendering & file hygiene**
- Always render via `render.sh` so caches don't accumulate. `manim.cfg` also sets `flush_cache = True`.
- Only the final `.mp4` under `media/videos/` is worth keeping; everything else in `media/` is disposable scratch and is git-ignored.
- The agent writes/updates code only; the maintainer renders and visually verifies (keeps token usage low).

**Git**
- Work happens on the `feature` branch. Commit each finished concept with a descriptive multi-line message; don't push without asking.

## Windows / Linux

These steps are macOS-specific. The same components (Python 3.12, FFmpeg, Cairo, Pango, a LaTeX distribution with dvisvgm) have equivalents on other platforms (e.g. `apt`/`choco`), but you must configure them independently — they are not covered here.
