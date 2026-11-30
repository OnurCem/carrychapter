# CarryChapter

Pick up where someone else left off. CarryChapter keeps a topic's shared context and files in sync across separate AI chats. Each person uses their own chat, while a Google Doc holds the current work, decisions, proposals, and open questions.

CarryChapter is an open-source skill that uses your AI client's existing tools. It requires no CarryChapter account, backend, custom MCP server, or model API key. You can also use a shared Markdown file with agents that can access it.

## Quick start

Both the topic owner and each participant need CarryChapter installed and enabled in their AI client. For Google Drive topics, each person must connect a Google account that has access to the shared topic.

1. **Install CarryChapter** using the instructions below and connect Google Drive/Docs.
2. **Owner: start and share a topic.** Paste this into your AI chat, replacing the email address:

   ```text
   Use CarryChapter to share the topic we are discussing with participant@example.com. Save the relevant context and files, and give me a ready-to-copy prompt for them to join from their own AI chat.
   ```

3. **Owner: forward the join prompt.** Your AI returns the shared document link and a copyable prompt containing that link. Check its reply for any unfinished sharing or upload steps.
4. **Participant: join from your own chat.** Paste the received prompt into a chat with CarryChapter enabled. Use the Google account that received access. Your AI reads the shared context and brings you up to date.
5. **Both: continue talking normally.** Relevant turns read the latest shared state and save topic-related changes automatically. Other people's changes become visible on your next relevant turn.

You can write in your preferred language. New Drive folder names, document titles, and uploaded filenames are English; shared content and replies use your language.

## Install

Download packages from [the latest release](https://github.com/OnurCem/carrychapter/releases/latest). Every participant needs their own installation and connected tools; installing CarryChapter for the owner does not install it for anyone else.

| Client | Installation |
| --- | --- |
| Claude | Download `carrychapter-claude.zip` and upload it through the client's Skills settings. Enable the skill and connect Google Workspace with the needed Docs/Drive actions. |
| ChatGPT | Download `carrychapter-openai.zip` and import it on a surface that supports plugin upload. Enable CarryChapter and connect Google Drive. Plugin upload availability depends on the surface/account; downloading the ZIP alone does not install it. |
| Codex, Claude Code, and other agents supporting skills | Run `npx skills add https://github.com/OnurCem/carrychapter` and select the target agent. Enable the host's Docs/Drive tools, or use a shared Markdown file accessible to that agent. |

The owner needs tools for creating, editing, and sharing the topic. Participants need read access to catch up and write access to contribute. File transfers additionally need upload/download tools. Available actions depend on the client, connector, and Google permissions; installing the skill does not add missing connector capabilities.

To update, install the new release in each client. Existing installations do not update just because the GitHub repository changed.

## How to use

### For the topic owner

Start in the chat that contains the work you want to share. Ask CarryChapter to share that topic and name the participants by email. You can include an initial task in the same request or start from an existing Google Doc by providing its link.

For a new Drive topic, your AI creates a topic folder, saves the shared context, and invites only the people you named. Collaborative topics default to editor access; request read-only access if that is what you want. The top-level CarryChapter folder stays private.

The reply includes a document link and a ready-to-copy join prompt in your language. Forward that prompt to the participant using your usual communication channel. A link or prompt does not grant access by itself: if the AI reports that the invitation is pending, complete sharing through Google Drive before the participant joins.

Share relevant work deliberately. You can say “Do not share this” to exclude something from the shared topic. Unrelated conversations and private chat transcripts are not copied into the shared document.

### For a participant

Install and enable CarryChapter, connect the Google account invited by the owner, and open your own AI chat. Paste the owner's join prompt. You do not need the owner's original chat.

If you only received the context document link, replace the placeholder below with that link:

```text
Use CarryChapter to join this shared topic: [context document link]. Read the latest shared context and bring me up to date on the current work, decisions, proposals, and open questions. Continue this topic with me and keep my topic-related changes synchronized.
```

Your AI reads the current topic before answering. If access is denied, check that your connected Google account matches the invited account and ask the owner to verify sharing. A document opening in your browser does not mean your AI is connected to the same account.

### Continuing together

Ask for changes, suggest alternatives, make decisions, or ask what changed. You do not need separate fetch, save, or publish commands after connecting the topic.

- Directly requested changes are saved to the shared work.
- Suggested alternatives remain proposals until selected.
- Clear acceptance updates the corresponding decision. If the choice is ambiguous or conflicts with another person's edit, the AI asks about that specific choice.
- A catch-up request reads the current state without adding a duplicate update.

Synchronization happens during relevant turns, when the client loads CarryChapter and exposes its tools. It does not run in the background or push messages into idle chats. To see another person's latest contribution, continue the topic or ask your AI to bring you up to date.

## Shared context and files

New Google Drive topics use this structure:

```text
CarryChapter/
  <English Topic Name>/
    CarryChapter - <English Topic Name> - Shared Context
    Files/
      CarryChapter - <English Topic Name> - <Descriptive Filename.ext>
```

Only the topic folder is shared with the named participants. New document titles and uploaded filenames include CarryChapter and the topic name so they remain recognizable in Docs recent files, search results, and downloads. Existing files keep their names unless you request a rename.

Topic-relevant generated or uploaded files are stored as originals in the topic's Files folder. The shared document records their stable Drive links and descriptions. An embedded preview is optional and does not replace the original. Each participant accesses files through their own authorized connection; support for storing a file does not guarantee that every client can analyze its format.

The shared document is working memory for the AI. It may use compact structured text; you can continue using normal language in your chat. Existing documents remain usable without a format migration.

For Markdown, give your agent the shared file path or authorized repository destination. All participants need access through their own tools. Drive folders and Google invitations are not created for a Markdown topic.

## If something does not work

- **Cannot read the topic:** check the connected account, document link, and sharing permissions.
- **Can read but cannot save:** check edit access and whether the client exposes a suitable write action. The AI should say which change remains unsaved.
- **A file is missing:** check whether the original upload completed and its link was registered. A chat-only attachment is not automatically available to other participants.
- **An update or invitation fails:** the AI reports the unfinished step and retains pending work for a later relevant turn. Do not assume success from a link alone.

CarryChapter preserves other contributors' changes using targeted edits and connector revision checks where supported. If the available tools cannot safely merge a change, it leaves that change pending. Client capabilities, organization policies, quotas, and file type support still apply.

Your shared content lives in your chosen Drive or Markdown destination. This public repository contains the skill, not your shared topics. Use the storage provider's sharing controls to manage access.

## Development and validation

Build both upload packages from the canonical skill:

```sh
python3 scripts/package.py
```

The ZIPs are written to `dist/`. For a local skill installation, run `npx skills add .` from this repository.

See the [behavior contract](tests/spec.md), [acceptance scenarios](tests/behavioral-scenarios.md), and [validation record](tests/evaluation.md) for testing and contribution details. Package checks verify local artifacts; live compatibility requires testing the relevant clients and connected tools.
