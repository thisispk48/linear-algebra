# Linear Algebra Visualizations

Visualizing linear algebra concepts geometrically and intuitively using the community edition of the `manim` animation package.

## Project Structure

- `mac_py_3_12_4_requirements.txt` — Python package versions (manim, numpy, sympy)
- `manim.cfg` — Global render settings (quality, dark background, output dir)
- `src/manim/` — Shared toolbox: reusable colors and helpers (`utils.py`)
- `src/concepts/` — One independent file per concept (organized freely)
- `media/` — Auto-generated render output (videos)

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

```bash
PYTHONPATH=. manim -qp src/concepts/your_concept_file.py YourSceneClass
```
- `PYTHONPATH=.` — resolves the `src` package from the repo root
- `-qp` — render at default quality and auto-preview when done

## Windows / Linux

These steps are macOS-specific. The same components (Python 3.12, FFmpeg, Cairo, Pango, a LaTeX distribution with dvisvgm) have equivalents on other platforms (e.g. `apt`/`choco`), but you must configure them independently — they are not covered here.
