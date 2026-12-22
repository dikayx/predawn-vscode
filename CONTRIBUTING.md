# Contributing

Requires Node 22 or newer.

1. `npm ci`
2. Edit `src/palette.json` (colors) or `src/*.template.json` (where they are used). Do not edit `themes/` by hand.
3. `npm run check`, then press F5 in VS Code to preview.
4. Commit the regenerated `themes/` files. `npm run package` builds the `.vsix`.

To refresh the images: `python scripts/render-images.py`.

## Releasing

1. Update `CHANGELOG.md`, then run `npm version patch` (or `minor`, `major`).
2. `git push --follow-tags`. The Release workflow attaches the `.vsix` to a GitHub release.

## Marketplace publishing (optional, one-time setup)

1. Create a publisher on the Visual Studio Marketplace and put its ID in `package.json`.
2. Add a Trusted Publishing policy there for this repository and the workflow file `release.yml`.
3. Add the repository variable `PUBLISH_MARKETPLACE` with the value `true`.

No access token or secret is needed.
