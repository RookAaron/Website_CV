# Personal website

`index.html` is the page (search for `TODO`), `style.css` is the styling.

## Preview locally

    python -m http.server 8000

## Re-make the rook animation

    python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # once
    .venv/bin/python python/fourier_rook.py

This writes `assets/fourier_rook.gif`. GitHub Pages can't run Python, so commit the GIF.

## Publish to GitHub Pages

Push this folder to a repo named `<your-username>.github.io`. It goes live at `https://<your-username>.github.io`.
