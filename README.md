# Hedonic Reality

Public research archive of Hedonic Reality and Tron Theory by David Banik.

Official site: [HedonicReality.com](https://hedonicreality.com/)

## Public research

- [Research encyclopedia](https://hedonicreality.com/wiki)
- [Publications](https://hedonicreality.com/research)
- [Interactive models](https://hedonicreality.com/models)
- [Obserspace](https://hedonicreality.com/obserspace)
- [Publication feed](https://hedonicreality.com/feed)

## Dated research records

- [2026-12-16 — Observerse expansion and historical layering](records/2026-12-16-observerse-expansion.md)

## Publishing protocol

[Mandatory website-to-GitHub publishing protocol](PUBLISHING-PROTOCOL.md): each successful website release must trigger and verify the public feed mirror before the release is reported complete.

## Automatic feed mirror

The [sync workflow](.github/workflows/sync-feed.yml) is event-triggered, not scheduled. After a successful publication of HedonicReality.com, update `feed/publish-trigger.json` in this repository with the public site revision ID and publication timestamp, or manually dispatch the workflow in GitHub Actions. The website hosting service does not currently expose an automatic deployment webhook to this integration; a publishing agent must perform this post-publication trigger. It writes the feed export to `feed/records.json`, downloads only explicitly listed public assets, validates their SHA-256 checksums, and retains verified files under digest-specific paths in `feed/assets/`. It commits only when the content changes. Private site source and unpublished research are excluded.

The website remains the authoritative source. A feed mirror is not a complete encyclopedia or manuscript archive of material not listed in the feed. GitHub commits record repository changes separately from website publication dates. They do not establish independent discovery or constitute an immutable timestamp.

Research hypotheses are distinguished from proven mathematical results and established physical evidence.
