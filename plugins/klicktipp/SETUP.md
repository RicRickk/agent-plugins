---
name: klicktipp-setup
description: Sign the user in to the KlickTipp MCP server after the KlickTipp plugin has been installed. Use when a KlickTipp tool call fails with an authentication or 401 error, when the user asks how to connect or log in to KlickTipp, or right after the plugin is installed and no KlickTipp tool has ever succeeded in this project.
prerequisites: A KlickTipp account.
---

# Connect the KlickTipp plugin

This plugin ships one MCP server, `klicktipp`, pointing at
`https://mcp.klicktipp.com/mcp`. The user signs in once per machine in the browser;
the client handles that sign-in itself. Nothing in the plugin has to be
configured or filled in.

## What "not signed in yet" looks like

Until the user has signed in, the server answers `401` and asks the client to
sign in. The tool
list may come up empty and tool calls fail with an authentication error. **This
is the expected run-up to the login, not a defect** — do not start debugging the
endpoint, and do not offer to add the server a second time by hand.

## Sign in

The server of an installed plugin is its own connection with its own prefixed
name. Use the full name — a login for a hand-added server called `klicktipp` does
not count here, because each connection has its own sign-in:

```bash
claude mcp login plugin:klicktipp:klicktipp
```

The short name alone is rejected with `No MCP server named "klicktipp"`. Inside
Claude Code, `/mcp` offers the same login; the connection is listed under exactly
that prefixed name.

A browser window opens, the user signs in to KlickTipp there and approves the
access. The client keeps the connection signed in — this is a one-time step per
machine.

## Check that it worked

Ask for something harmless and read-only, and confirm the account is the one the
user expects:

> Show me my opt-in processes.

If that returns a list, the connection is live. If it still fails with `401`,
the login did not complete — repeat it rather than changing the configuration.

## Before writing anything

Tools that write reach a live customer account.

**No newsletter goes out without a person's confirmation.** `send-newsletter`
sends or schedules only after the person confirms the recipient estimate in the
client's own dialog; no, cancel or no answer sends nothing. Before the call,
show what confirming will do — subject, who receives it (mode `all_contacts`
means every active contact of the account), the recipient estimate, sender and
moment. A client without that dialog gets the newsletter's schedule page, where
the person sends it in KlickTipp. A sent newsletter cannot be taken back.

Four writes have no undo. Say what they cost before calling them:

- `replace-email-editor-content-from-html` — only to bring in a design that exists as
  HTML and nowhere else. Read the newsletter first and pass its `importWarnings`
  to the user verbatim enough to be understood. KlickTipp decisions and AI blocks
  are deleted beyond recovery.
- `remove-email-editor-block` — a removed block does not come back.
- `publish-newsletter-email-content` — changes what real recipients would
  receive.
- `delete-newsletter-draft` — only for a draft the user explicitly asked
  to delete.

`get-opt-in-process-redirect-url` returns a URL that identifies a subscriber
(subscriber ID, email address, list, subscriber key, referral link). Treat its
result as personal data: use it, do not repeat it back in full unless the user
asked for the URL itself.
