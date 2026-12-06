<div align="center">

<img src="src/assets/icon.svg" width="150" alt="Icon">

<h1>ARKlight Docs Web App</h1>

![Version](https://img.shields.io/badge/Version-V1-blue?style=for-the-badge)
![Built With ARKlight](https://img.shields.io/badge/Built%20with-ARKlight-7B68EE?style=for-the-badge&logo=python&logoColor=white)
![Last verified](https://img.shields.io/badge/Build%20last%20verified-2026--12--06-4B95DE?style=flat)

</div>

<h4 align="center">
  <a href="docs">Docs</a> |
  <a href="src">Source + build steps</a> |
  <a href="docs/proposal/roadmap.md">Roadmap</a>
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
