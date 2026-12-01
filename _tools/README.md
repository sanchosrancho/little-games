# Stash website

The landing, privacy policy and support pages are static GitHub Pages documents
in `stash/`, with English, Russian and Spanish versions. Existing URLs are preserved.

Edit copy in `stash-content.json`, then run from the repository root:

```sh
python3 _tools/build_stash.py
```

Edit styling in `stash/style.css`. No JavaScript, package install, build service,
external fonts, analytics or form backend is required. Native HTML details provide
FAQ disclosure; mobile screen galleries scroll horizontally.

`stash/assets/collage.jpg` is a size/compression export of the owner's approved
Stash collage; composition, bookmark and wordmark are unchanged. The nine screen
images are exports of the app's EN/RU/ES built-in example captures. They contain
no owner's notes, Instagram posts or account data. Their sources are maintained
in `little-apps/apps/k-sebe/fastlane/{creative-assets,screenshots}`. The app icon
is the existing approved site asset.

For local preview, serve a directory with a `little-games` symlink pointing to
this repository, then visit `/little-games/stash/`. Asset and navigation links use
that prefix; canonical/alternate/OG URLs use the live GitHub Pages origin.

Before publishing: check all nine routes and local links/assets, the mobile and
desktop layouts, FAQ disclosure and language switching. Keep the coming-soon label
until the app is publicly available; it is not a download button.

Privacy copy describes the current app, not planned cloud AI or a developer
backend. Recheck it when network features or data handling change. Reference
service policies:

- https://www.apple.com/legal/privacy/
- https://www.apple.com/legal/privacy/data/en/apple-maps/
- https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement
