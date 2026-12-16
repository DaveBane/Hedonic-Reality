# Hedonic Reality publishing protocol

**Owner:** David Banik  
**Established:** 2026-12-16

Every update to the public website at https://hedonicreality.com/ must be followed by synchronization to this public research repository. Treat publication and archive synchronization as one release operation.

## Required release sequence

1. Prepare and test the intended website update. Preserve the user's existing public research and add or revise the appropriate dated feed record.
2. Publish the website update and confirm the resulting live publication.
3. After the website is live, create or update `feed/publish-trigger.json` in this repository with its confirmed public website revision, timestamp and feed URL. Use the GitHub Contents API with the current blob SHA when the trigger already exists. Alternatively, manually dispatch the existing sync workflow.
4. Verify the triggered [sync workflow](.github/workflows/sync-feed.yml) succeeds and check `feed/records.json` for the relevant records. Verify declared SHA-256 checksums through the mirror workflow.
5. Report the website release complete only after the archive is verified. If the website deploys but synchronization fails, report a partially completed release and the remaining blocker; do not claim full success.

No scheduled polling. Synchronize after every confirmed publication, even if the feed is unchanged (the mirror will avoid a redundant archive commit). Do not publish private source, secrets, unpublished research or records not intended for public disclosure.

## Enforcement limitation

The current Sites hosting service has no exposed automatic deployment webhook in the available integration. This protocol is a mandatory procedure for the publishing agent or operator, not yet a mechanically enforced hosting-level gate. An automatic hosting event integration would be needed to guarantee that independent or manual deployments cannot skip it.
