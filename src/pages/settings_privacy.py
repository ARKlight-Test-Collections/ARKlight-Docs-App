# include <stdlib.ARKlight>

from components.m3 import PageShell


def settings_privacy():
    """/settings/privacy -- previously dropped at the scaffold stage
    (docs/foundational/architecture.md's route table,
    docs/proposal/roadmap.md's "Open questions": "a no-accounts/no-
    collection static site arguably doesn't need either"). That
    premise hasn't changed -- this is still a fully static site with
    no server, no accounts, and no `Provider` integration -- so rather
    than ship placeholder legal boilerplate, this states the real,
    checked-against-the-code facts: no `State(persist=True)` anywhere
    in this project (grep-checked), no `Provider`/`PlatformAPI.db`
    usage, and no third-party `scripts=[...]`/`site.import_style(...)`
    (see the `arklight-sites` skill's experimental-APIs table for what
    those would mean if they were ever added)."""
    return Page(
        PageShell(
            "settings",
            "Privacy",
            Text(
                "This site is fully static: every page is built once, ahead of "
                "time, and served as plain HTML/CSS/JS -- there is no server-side "
                "code running when you visit, so there is nothing here that could "
                "read, store, or process anything about you.",
                class_name="md-body",
            ),
            Text("What this site does not do", class_name="md-settings-section-label"),
            Text(
                "No accounts, no sign-in, no cookies set by this site, no "
                "analytics or tracking scripts, and no third-party fonts or "
                "scripts loaded from anywhere else.",
                class_name="md-body",
            ),
            Text("The one piece of local state", class_name="md-settings-section-label"),
            Text(
                "The light/dark Theme switch (Settings \u2192 Theme) flips a CSS "
                "class in your browser for the current page view. It is not "
                "saved: ARKlight's persisted-state feature "
                "(`State(persist=True)`) isn't used anywhere in this project, "
                "so the choice doesn't carry over to your next visit and isn't "
                "sent anywhere.",
                class_name="md-body",
            ),
            Text(
                "Your web host (wherever this build is served from) may keep "
                "ordinary server access logs -- that's a property of web "
                "hosting in general, not of this site's own code.",
                class_name="md-body-muted",
            ),
        ),
        title="Privacy — ARKlight Docs",
        description="What this static site does and doesn't collect.",
        favicon="assets/icon.svg",
    )
