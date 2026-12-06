"""
ARKlight project configuration -- optional.

ARKlight works fine without this file; every section below is
commented out and only takes effect once you uncomment it. Full
reference: `arklight/config.py` in the ARKlight source (there is no
separate "Configuration" section in the README).

This file must be named exactly `arklight.config.py` and sit next to
`site.py` -- it is not searched for in parent directories, and other
names (`config.py`, `config.js`, `arklight.config.json`) are ignored.
Section and key names must match exactly: an unrecognized one prints a
build-time warning ("did you mean ...?") rather than silently doing
nothing, but is never rejected outright.
"""

CONFIG = {
    # Settings for `arklight live-streaming` (the dev server that
    # rebuilds and live-reloads on save). Only read when you use
    # `--subscribe`; irrelevant to a plain `arklight build`.
    # "live_streaming": {
    #     "host": "127.0.0.1",
    #     "port": 8347,          # int, 1-65535
    #     "poll_interval": 0.5,  # seconds between file checks
    # },

    # Force the Content-Security-Policy on/off for every build from
    # this project, regardless of what any individual `Site(strict_csp
    # =...)` says. `None` (the default) means "no override".
    # "csp": {"strict_csp": None},

    # Default build narration when no --verbose/--narrate flag is
    # passed: "plain", "verbose", or "narrate".
    # "rei": {"default_mode": "plain"},

    # Warnings about experimental APIs (docs/Foundational/
    # EXPERIMENTAL-APIS.md) -- silence them once you've made peace
    # with leaning on an escape hatch.
    # "experimental": {
    #     "heavy_reliance_nudge": True,
    #     "devtools_console_reminder": True,
    # },

    # `arklight android scaffold` app identity.
    # Status: built via this repo's own .github/workflows/
    # native-wrappers.yml (workflow_dispatch, manual/evaluation only --
    # not a push/PR gate; see the `desktop` block below for the rest of
    # what that workflow does). Its `android` job assembles a debug APK
    # with plain `gradle assembleDebug` -- no signing config, no
    # debug.keystore caching between runs, so don't expect two CI runs
    # to share a signature; fine for throwaway installs, not a stable
    # identity. (Note: a standalone `arklight android scaffold` run
    # outside CI also self-generates its own, separate android-project/
    # .github/workflows/android-build.yml with an emulator smoke test --
    # that file isn't what's running here; it never leaves the
    # uploaded android-project artifact in this repo's setup.) No
    # --release / signing secrets configured either, so this only ever
    # produces a debug, sideload-only APK.
    "android": {
        "app_name": "ARKlight Docs",
        "package_id": "com.arklight.docsapp",
        "version_name": "1.0.0",
        "version_code": 1,
        "orientation": "portrait",
    },

    # `arklight desktop scaffold` / `build` (Linux, GTK + WebKit).
    # Status: Linux-only target (`--target` has no other option yet).
    # Scaffold has no title-derivation fallback the way `android` does --
    # leaving this block commented builds an app hardcoded to "ARKlight
    # App" / `com.arklight.app`, so it's set explicitly here instead.
    # `desktop build` shells out to `make`. Built via CI, not just a
    # local check: .github/workflows/native-wrappers.yml (workflow_
    # dispatch, manual/evaluation only -- not a push/PR gate) scaffolds
    # android-project + desktop-project from one `arklight build` output,
    # then its `desktop` job installs libgtk-3-dev/libwebkit2gtk-4.1-dev,
    # runs `arklight desktop build`, and smoke-tests the resulting binary
    # headlessly under Xvfb (still alive 5s after launch) before
    # uploading it as an artifact. That workflow's `android` job is the
    # one that builds the debug APK referenced in the android block
    # above, via plain `gradle assembleDebug` -- no signing config, no
    # debug.keystore caching between runs, so don't expect two runs to
    # share a signature.
    "desktop": {
        "app_name": "ARKlight Docs",
        "app_id": "com.arklight.docsapp",
        "width": 1024,
        "height": 768,
    },
}
