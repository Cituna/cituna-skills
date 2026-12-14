# Cituna skills for Claude

Five free skills that show a founder or marketer how their business appears in AI answers and on Google, and what to fix. Each one works on its own, with no account. Each one does more when [Cituna's MCP server](https://github.com/cituna/cituna-mcp) is connected.

| Skill | Ask Claude | What you get |
|---|---|---|
| [`cited`](#cited) | "Who does AI name for my business?" | Who each AI assistant names for your buyers' questions, and which sites it read |
| [`audit`](#audit) | "Check my site" | The faults on your own pages, and whether AI readers are shut out |
| [`clicks`](#clicks) | "Which pages get shown but not clicked?" | Pages Google shows that nobody clicks, with new titles |
| [`sources`](#sources) | "Which sites does AI read for my question?" | The sites behind the answers, whether you are on them, and how to get listed |
| [`rivals`](#rivals) | "Who does AI recommend instead of us?" | Who is named instead of you, what their pages have that yours lacks, and, with Cituna connected, a new page that answers back |

Four of the five only read. `rivals` can do one thing more, only with Cituna connected and only after you say yes to the page it shows you: ask Cituna to write that page and publish it where you told Cituna to. No skill sends a message or posts anything for you.

## What Cituna's MCP server is

[Cituna](https://cituna.com) asks your buyers' questions on seven AI assistants every day (ChatGPT, Perplexity, Gemini, Claude, Grok, Google AI Overviews and Google AI Mode) and keeps every answer: who was named, in what order, and which pages were read. It joins that with your Google Search Console data.

The MCP server puts that record inside Claude. Instead of opening a dashboard you ask, and Claude reads the answers, the sites and your search numbers directly. These skills use it when it is there:

| Skill | On its own | With Cituna connected |
|---|---|---|
| `cited` | Claude answers your questions with web search, then walks you through asking the other assistants and counts the results | Reads the stored daily answers from all seven assistants |
| `audit` | Reads your robots.txt, sitemap and a sample of pages | Orders the fixes by how many people see each page on Google, and adds pages Google never shows |
| `clicks` | Works from a Search Console export | Reads Search Console directly, with the exact searches behind each page and your brand-name searches set aside |
| `sources` | Opens the pages behind a few answers and checks each for your name | Uses the full list of sites the seven assistants read, each already checked |
| `rivals` | Counts who is named in a few answers and compares pages | Uses the daily record, finds rivals you are not yet watching, checks which lost questions your site has no page for, and has Cituna write one when you say yes |

## Connect Cituna's MCP server

The server is hosted. There is nothing to install.

```
https://mcp.cituna.com/mcp
```

**Claude on the web, desktop or phone**

1. Open **Customize**, then **Connectors**, click **Add**, then **Add custom connector**.
2. Name it Cituna and paste the address above.
3. Claude sends you to Cituna to sign in. Approve the connection.
4. In a chat, switch Cituna on from the **+** menu.

**Claude Code**

```bash
claude mcp add --transport http cituna https://mcp.cituna.com/mcp
```

Then type `/mcp`, pick **cituna** and choose **Authenticate**.

You need a Cituna plan or the 7-day free trial (no card), with at least one brand added. To let `rivals` queue a page, tick **Also allow changes** when you approve the connection. Current plans are at [cituna.com/pricing](https://cituna.com/pricing). Every other client, the API-key route and the full tool list are in the server's own README: [github.com/cituna/cituna-mcp](https://github.com/cituna/cituna-mcp).

## Install a skill

**In Claude Code**, run the line under the skill you want, then start a new session and type its name, for example `/cited yoursite.com`. The lines install release v1.2.0. If you already have a skill with the same name, it is moved to `~/.claude/skills-backup` first. To install all five:

```bash
d=$(mktemp -d) && curl -sL https://github.com/cituna/cituna-skills/archive/refs/tags/v1.2.0.tar.gz | tar -xz -C "$d" --strip-components=2 cituna-skills-1.2.0/skills && mkdir -p ~/.claude/skills ~/.claude/skills-backup && for s in "$d"/*; do n=$(basename "$s"); [ -e ~/.claude/skills/"$n" ] && mv ~/.claude/skills/"$n" ~/.claude/skills-backup/"$n"-$(date +%s); mv "$s" ~/.claude/skills/; done
```

**In the Claude apps** (web and desktop):

1. Download the skill's zip from the link under it.
2. In Claude open **Customize**, then **Skills**, click **+**, then **Create skill**, then **Upload a skill**, and choose the zip.
3. Skills run code, so **Code execution and file creation** must be on under **Settings**, then **Capabilities**.
4. Ask in plain words, for example "check who AI names for yoursite.com".

`audit`, `clicks`, `sources` and `rivals` open web pages from code. In the Claude apps that needs network access allowed for code execution, in the same Capabilities screen. Without it each skill falls back to Claude's own web tool, and says what it could not check.

The scripts need Python 3.8 or later and nothing else.

## cited

Asks your buyers' questions and shows, per question, which AI assistants name your business, who they name instead and which sites they read.

```bash
d=$(mktemp -d) && curl -sL https://github.com/cituna/cituna-skills/archive/refs/tags/v1.2.0.tar.gz | tar -xz -C "$d" --strip-components=2 cituna-skills-1.2.0/skills/cited && mkdir -p ~/.claude/skills ~/.claude/skills-backup && for s in "$d"/*; do n=$(basename "$s"); [ -e ~/.claude/skills/"$n" ] && mv ~/.claude/skills/"$n" ~/.claude/skills-backup/"$n"-$(date +%s); mv "$s" ~/.claude/skills/; done
```

Claude apps: [cited.zip](https://github.com/cituna/cituna-skills/raw/main/dist/cited.zip)

## audit

Checks your own pages (titles, descriptions, headings, canonical tags, the sitemap) and your robots.txt, including whether the readers ChatGPT, Perplexity, Claude and Google send are shut out.

```bash
d=$(mktemp -d) && curl -sL https://github.com/cituna/cituna-skills/archive/refs/tags/v1.2.0.tar.gz | tar -xz -C "$d" --strip-components=2 cituna-skills-1.2.0/skills/audit && mkdir -p ~/.claude/skills ~/.claude/skills-backup && for s in "$d"/*; do n=$(basename "$s"); [ -e ~/.claude/skills/"$n" ] && mv ~/.claude/skills/"$n" ~/.claude/skills-backup/"$n"-$(date +%s); mv "$s" ~/.claude/skills/; done
```

Claude apps: [audit.zip](https://github.com/cituna/cituna-skills/raw/main/dist/audit.zip)

## clicks

Finds the pages Google shows and nobody clicks, separates the ones a new title can fix from the ones it cannot, and writes the new title and description.

```bash
d=$(mktemp -d) && curl -sL https://github.com/cituna/cituna-skills/archive/refs/tags/v1.2.0.tar.gz | tar -xz -C "$d" --strip-components=2 cituna-skills-1.2.0/skills/clicks && mkdir -p ~/.claude/skills ~/.claude/skills-backup && for s in "$d"/*; do n=$(basename "$s"); [ -e ~/.claude/skills/"$n" ] && mv ~/.claude/skills/"$n" ~/.claude/skills-backup/"$n"-$(date +%s); mv "$s" ~/.claude/skills/; done
```

Claude apps: [clicks.zip](https://github.com/cituna/cituna-skills/raw/main/dist/clicks.zip)

## sources

Lists the sites AI assistants read for your question, checks each page for your name, and says how to get listed on the ones you are missing from.

```bash
d=$(mktemp -d) && curl -sL https://github.com/cituna/cituna-skills/archive/refs/tags/v1.2.0.tar.gz | tar -xz -C "$d" --strip-components=2 cituna-skills-1.2.0/skills/sources && mkdir -p ~/.claude/skills ~/.claude/skills-backup && for s in "$d"/*; do n=$(basename "$s"); [ -e ~/.claude/skills/"$n" ] && mv ~/.claude/skills/"$n" ~/.claude/skills-backup/"$n"-$(date +%s); mv "$s" ~/.claude/skills/; done
```

Claude apps: [sources.zip](https://github.com/cituna/cituna-skills/raw/main/dist/sources.zip)

## rivals

Shows who AI assistants name instead of you, and what their pages have that yours lacks. With Cituna connected it goes on: it picks a question you are losing and have no page for, shows you the page it would write, and queues it in Cituna when you say yes.

Three things decide when that page appears, all set once in the Cituna app under AutoSEO: **Write articles every day** is on, your website is connected, and whether you approve each page first or let it publish by itself. The skill tells you which of them is missing. Run it again later and it checks the page for you.

```bash
d=$(mktemp -d) && curl -sL https://github.com/cituna/cituna-skills/archive/refs/tags/v1.2.0.tar.gz | tar -xz -C "$d" --strip-components=2 cituna-skills-1.2.0/skills/rivals && mkdir -p ~/.claude/skills ~/.claude/skills-backup && for s in "$d"/*; do n=$(basename "$s"); [ -e ~/.claude/skills/"$n" ] && mv ~/.claude/skills/"$n" ~/.claude/skills-backup/"$n"-$(date +%s); mv "$s" ~/.claude/skills/; done
```

Claude apps: [rivals.zip](https://github.com/cituna/cituna-skills/raw/main/dist/rivals.zip)

## What is in this repository

- `skills/<name>/SKILL.md`: the instructions Claude follows. `scripts/` beside it holds the small Python scripts the skill runs.
- `dist/<name>.zip`: the same skill, packed for upload to the Claude apps. `bash build.sh` rebuilds them.
- [`TESTING.md`](TESTING.md): what each skill returned when run against a public website.

## Links

- Cituna: [cituna.com](https://cituna.com)
- The MCP server, with every client's setup and the full tool list: [github.com/cituna/cituna-mcp](https://github.com/cituna/cituna-mcp) and [cituna.com/mcp](https://cituna.com/mcp)
- Plans: [cituna.com/pricing](https://cituna.com/pricing)

## License

MIT. The skills are free to use and change. Cituna itself is a paid service.
