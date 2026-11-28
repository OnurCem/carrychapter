# CarryChapter

Pick up where someone else left off. CarryChapter is an open-source AI skill that keeps a topic’s working state in sync across separate AI conversations.

Use one Google Doc as the shared source, or use a Markdown file. Everyone keeps their own chat. CarryChapter uses the AI client's existing tools to read fresh shared state and automatically save topic-relevant changes as the conversation continues. It requires no CarryChapter account, server, MCP server, or model API key.

## Install

- **Claude:** Download the Claude skill ZIP from Releases, or build it with `python3 scripts/package.py`. In Claude open **Customize → Skills**, then upload the ZIP. Enable Skills and connect Google Workspace for Docs.
- **Claude Code / Codex and other supported agents:** Use `npx skills add https://github.com/OnurCem/carrychapter` after the repository is published. For a local checkout, use `npx skills add .` from this directory.
- **ChatGPT:** Use the OpenAI plugin ZIP from Releases or generate it locally. Import or submit it where plugin upload is available. Connect Google Drive in ChatGPT and use a surface that exposes the document actions you need. A GitHub release by itself does not install the plugin into ChatGPT.

Google Docs read, write, and sharing require the corresponding connector actions and Google permissions. Availability varies by account and client. Mobile and live connector behavior have not been verified for this pilot.

## Shared Drive files

New Google Drive topics use `CarryChapter/<English Topic Name>/`, with a `Shared Context` Google Doc and a `Files` subfolder. Only the topic folder is shared with the named participants; the top-level `CarryChapter` folder stays private. All newly created Drive folder names, document titles, and uploaded filenames are English, while conversation and shared content can remain in the user's language.

The skill uploads topic-relevant originals, verifies their placement and applicable permissions, and records stable Drive links and descriptions in the context Doc. Images embedded in Docs are optional previews, not substitutes for originals. Another agent opens the relevant original through its authenticated Drive tools. Participants must connect a Google account with access to the topic; storage support does not imply that every client can inspect every file format.

Missing upload/download/sharing tools, host approvals, quota limits, and unavailable source bytes are reported explicitly. Partial uploads or Doc updates remain pending without duplicate uploads or public sharing. Existing documents and document-only sharing restrictions are preserved.

## Use

1. Start a topic: “Share this CarryChapter conversation with b_user@gmail.com. We’re spending three days in İstanbul, arriving by train and staying downtown. Prepare an itinerary.” The agent creates and saves the draft, invites the named recipient when sharing tools are available, and returns the link.
2. In another chat, join with the link: “Join this CarryChapter topic: https://… Bring me up to date.”
3. Continue talking normally: “Add the most important museums,” “Suggest another dinner place for day one,” or “The new place looks good.” Each relevant turn reads the latest shared state. Requested edits and clear acceptances are saved automatically; alternatives remain pending until selected.

Setup authorizes ongoing synchronization of that topic. No separate fetch, publish, or save commands are required. Unrelated chat content stays private. Relevant changes from other participants are mentioned naturally when they affect the answer.

Use Google sharing permissions or your repository's existing access controls. The public CarryChapter repository holds the skill itself, not your shared state. A sharing link does not grant access by itself.

## Shared state and limits

New artifacts use compact structured YAML for constraints, the current plan, pending proposals, unresolved questions, and a short change history. This is working memory for agents; responses to users remain normal conversation. Existing documents remain usable without migration.

CarryChapter is a skill, not a background service. It synchronizes on relevant user turns when the host loads the skill and exposes the necessary tools. It cannot guarantee that every client will retain or automatically invoke its instructions. A disconnected or read-only client reports the limitation instead of claiming a successful update. Conditional writes protect concurrent changes only when the connector supports them; unsafe whole-document replacement is left pending.

## Pilot check

Run the two-chat İstanbul flow in [the behavioral scenarios](tests/behavioral-scenarios.md), using a private test document. Check both the users’ replies and the stored state after each turn. Include an intervening edit before acceptance to check conflict handling. These are live behavioral acceptance checks, not a claim that connector behavior has been verified.

Build upload packages with `python3 scripts/package.py`. Reinstall or update the skill/plugin in each test client to use the new instructions; an already installed copy does not change when this repository changes.

The behavior contract is in [tests/spec.md](tests/spec.md). Tests check stored outcomes and the order/evidence of tool actions; packaging validation is not a live cross-client test. The update applies concise steps, explicit recovery, and failure-based evaluation from [Uber's skill optimization article](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/), without adopting its internal infrastructure.
