# Gallery cover artwork

Keep `engineering-ops/preview.png` a 1600 × 900 blue cover with the project title, a short description, and both the desktop and Android illustrations. Do not replace it with a standalone desktop screenshot.

Use only reviewed, fictional demo illustrations from the public repositories. Never use live terminal captures, real ticket titles, internal project names, account information, credentials or private paths. Check any new source image visually before generating the cover.

The current cover uses Desktop v0.4.6 and Android v0.1.25. From the public desktop repository root, with the public Android repository available in a sibling directory, rebuild with ImageMagick 7, Inkscape and DejaVu Sans fonts:

```bash
bash docs/images/render-gallery.sh \
  docs/images/demo-workspace-v046.png \
  ../herdr-ops-android/docs/screenshots/agents-v0125.png \
  docs/images/engineering-ops-icon.svg \
  engineering-ops/preview.png
```

When updating versions, select the matching reviewed fictional illustrations and update the version labels in the renderer and gallery caption together. Inspect the rendered cover at full size and at gallery thumbnail size; the test checks the canvas size, not the visual content.
