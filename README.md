<div align="center">

<table border="0" cellpadding="0" cellspacing="0">
<tr>
<td width="120" valign="middle" align="center">

<img src="src/assets/icon.svg" width="100" alt="Icon">

</td>
<td valign="middle" align="center">

# ARKlight Docs Web App

![Version](https://img.shields.io/badge/Version-V1-blue?style=for-the-badge)
![Built With ARKlight](https://img.shields.io/badge/Built%20with-ARKlight-7B68EE?style=for-the-badge&logo=python&logoColor=white)
![Last verified](https://img.shields.io/badge/Build%20last%20verified-2026--12--06-4B95DE?style=flat)

<p align="center">
  <a href="https://github.com/ARKlight-Test-Collections/ARKlight-Docs-App/releases/latest"><img alt="Latest Release" src="https://img.shields.io/github/v/release/ARKlight-Test-Collections/ARKlight-Docs-App?color=64B5F6&style=flat&include_prereleases"></a>
  <a href="https://github.com/ARKlight-Test-Collections/ARKlight-Docs-App/releases/"><img alt="Downloads" src="https://img.shields.io/github/downloads/ARKlight-Test-Collections/ARKlight-Docs-App/total.svg?color=4B95DE&style=flat"></a>
</p>

[![Website](https://img.shields.io/website?url=https%3A%2F%2Farklight-test-collections.github.io%2FARKlight-Docs-App%2F&style=flat-square&label=website)](https://arklight-test-collections.github.io/ARKlight-Docs-App/)
[![Website Source](https://img.shields.io/badge/website-source-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/ARKlight-Ecosystem/ARKlight.dev)

</td>
</tr>
</table>

<p align="center">
  <a href="https://apps.obtainium.imranr.dev/redirect?r=obtainium%3A%2F%2Fapp%2F%257B%2522id%2522%253A%2522ARKlightDocsApp%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fgithub.com%252FARKlight-Test-Collections%252FARKlight-Docs-App%2522%252C%2522author%2522%253A%2522ARKlight-Test-Collections%2522%252C%2522name%2522%253A%2522ARKlight%2520Docs%2522%257D"><img src="https://github.com/Rae-ARK/ARKarium/blob/main/assets/badge_obtainium.png" alt="Get it on Obtainium" height="80"></a>
  <a href="https://github.com/ARKlight-Test-Collections/ARKlight-Docs-App/releases/"><img src="https://raw.githubusercontent.com/machiav3lli/oandbackupx/034b226cea5c1b30eb4f6a6f313e4dadcbb0ece4/badge_github.png" alt="Get it on GitHub" height="80"></a>
</p>

</div>

> [!IMPORTANT]
> Installation isn't available yet. The two badges above will report "no releases" / 0 downloads until v1 ships a tagged release with an attached APK — right now the Android/Desktop wrapper build (`.github/workflows/native-wrappers.yml`) is manual-dispatch-only and uploads to ephemeral GitHub Actions artifacts, not Release assets, so Obtainium has nothing to track yet. Before then, the only way to see this app is `arklight build` from [`src/`](src).

<h4 align="center">
  <a href="docs">Docs</a> |
  <a href="src">Source + build steps</a> |
  <a href="docs/proposal/roadmap.md">Roadmap</a> |
  <a href="src/assets/arklight-from-zero-to-mastery.epub">EPUB guide</a>
</h4>

A documentation website for ARKlight, built with ARKlight. Its UI/UX repurposes the [`arkster`](https://github.com/rae-ark/arkster) reading app's shelf/detail/preferences navigation for browsing docs instead of novels — full rationale in [`docs/foundational/`](docs/foundational).

<details>
<summary><b>Screenshots</b></summary>

<table>
  <tr>
    <td colspan="2">
      <img src="assets/screenshots/home.png" alt="Home page" width="100%">
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center"><sub>Home</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/screenshots/docs-browse.png" alt="Browse all docs page"></td>
    <td width="50%"><img src="assets/screenshots/doc-detail.png" alt="Doc detail page"></td>
  </tr>
  <tr>
    <td align="center"><sub>Browse</sub></td>
    <td align="center"><sub>Doc detail</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/screenshots/about.png" alt="About page"></td>
    <td width="50%"><img src="assets/screenshots/settings.png" alt="Settings page"></td>
  </tr>
  <tr>
    <td align="center"><sub>About</sub></td>
    <td align="center"><sub>Settings</sub></td>
  </tr>
</table>

Captured with Playwright against a real `arklight build` — re-capture after UI changes, and bump the badge above.

</details>

## Status

Scaffold is built and working; only the Foundational doc category has real content so far. Details and what's left: [`docs/proposal/roadmap.md`](docs/proposal/roadmap.md).

> [!NOTE]
> `docs/foundational/ui-ux-mapping.md` argues against a dedicated settings page, but `/settings` exists and builds today (see screenshots). Code wins over a stale doc — see [`docs/implementation/m3-rollout.md`](docs/implementation/m3-rollout.md).

## Building

See [`src/README.md`](src/README.md) for the full build/test/add-a-page steps (targets ARKlight-Alpha, not `main` — why: [`docs/implementation/site-structure.md`](docs/implementation/site-structure.md)).

## License

This repo has no `LICENSE` file yet —  ARKlight itself is GPLv3 with attribution terms; read `ARKlight-Alpha`'s own [`LICENSE`](https://github.com/ARKlight-Ecosystem/ARKlight/blob/main/LICENSE) before distributing a built site.
