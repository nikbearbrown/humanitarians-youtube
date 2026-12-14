# FACTCHECK — claude-hai-trojanpony

Every spoken and on-screen claim, mapped to its source. Sources were read on 2026-12-07:

- **[AIR]** AIR Research (Tal Levy, Shahar Levy, Ariel Shadkhan), "TrojanPony", 26 November 2026:
  https://www.air.security/blog-posts/trojanpony
- **[DOCS]** Anthropic, Claude Code docs, "Plugin security and trust": https://code.claude.com/docs/en/plugins/security
- **[EV]** `evidence/check_indicators.sh`: a read-only search of my own `~/.claude/skills` and `~/.claude/plugins`
  (output in `evidence/indicators.txt`), plus the 487 sum check.

No malicious repository, account, file hash or developer is named or shown. The two skill cards in B04 are an
illustration, and they are labelled on screen as one.

| Beat | Claim | Source |
|---|---|---|
| B02 | A fake skill works as promised and also steals secrets | [AIR] "The fake add-on works like the original while it silently launches a bundled exe that installs malware"; the trojan "steals secrets" |
| B02, B07 | 487 public GitHub repos carry the kit | [AIR] "487 public repos carry the kit, checked 26 November 2026" |
| B03 | Skills and plugins extend what a coding agent can do; third-party ones are a common way to extend it | General description (the brief); [DOCS] covers installing third-party plugins |
| B03 | The skill and plugin folders `~/.claude/skills`, `~/.claude/plugins` | [AIR] detection section names both paths |
| B04 | Found and named TrojanPony by AIR | [AIR] |
| B04 | Since July 2026; look-alike "improved" copies of popular coding-agent skills and plugins | [AIR] "Since July 2026, an attacker has published fake 'improved' copies of popular coding-agent skills and plugins"; look-alikes published 26 July – 1 August |
| B04, B06 | A hidden Windows payload (a bundled .exe) | [AIR] "a bundled exe"; the chain is Windows (Defender, RuntimeBroker.exe, scheduled tasks) |
| B05 | Each fake works like the original | [AIR] "Apart from the payload, it works like the original." |
| B05 | 5 repos reached GitHub trending digests, 2,482 stars combined, most likely bought | [AIR] "Five of the account's repos reached trending digests with 2,482 stars combined"; "The stars were most likely bought." |
| B05 | On 26 November one fake was still listed on skills.sh with three audits, all PASS | [AIR] "As of 26 November, the skill is still listed on skills.sh with an install command and three security audits from independent scanners. All three say PASS." |
| B06 | A renamed, validly signed Notepad++ updater (GUP.exe) | [AIR] "Notepad++ GUP.exe, validly signed, renamed", with its stock gup.xml |
| B06 | It side-loads a malicious libcurl.dll from the same folder (DLL side-loading) | [AIR] "The updater side-loads a malicious libcurl.dll from the same folder" |
| B06 | The DLL adds Microsoft Defender exclusions and drops the trojan, MopsStealer | [AIR] "which adds Defender exclusions and drops a trojan"; "The trojan, MopsStealer" |
| B06 | It hides as RuntimeBroker.exe, persists through four scheduled tasks, pulls more modules (including a stealer) from its C2 | [AIR] "persists as RuntimeBroker.exe and pulls modules, including a stealer, from its C2"; "persists through four scheduled tasks" |
| B07 | 413 skill forks · 51 fake GTA VI (1 lure + 50 bot forks) · 20 hijacked developer repos · 3 AI-app lures (payload in releases) | [AIR] scale table; [EV] 413 + 51 + 20 + 3 = 487 |
| B08 | The sandbox covers the tool calls Claude makes, not the code a plugin runs by itself | [DOCS] "Claude Code's permission rules and sandbox cover the tool calls Claude makes, not the code a plugin runs by itself" |
| B08 | Hooks, MCP servers and a plugin's processes run outside the sandbox, with your user permissions | [DOCS] "Claude Code runs hooks, monitors, MCP servers, LSP servers, and the processes a mod starts outside the sandbox"; "command hooks and monitors are shell commands that run with your full user permissions" |
| B08 | Quote: "A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges." | [DOCS], verbatim |
| B09 | Warning sign: an .exe next to gup.xml and libcurl.dll, for example in `~/.claude/skills` or `~/.claude/plugins` | [AIR] FAQ "An exe file next to gup.xml and libcurl.dll in the add-on's folder"; detection section |
| B09 | My read-only check: 0 matches in both folders | [EV] `indicators.txt` (Darwin arm64, 2026-12-08 03:26 UTC) |
| B10 | Reimage; rotate every credential from a clean device, GitHub tokens first; check the GitHub security log for commits or workflows you didn't make | [AIR] "reimage the machine, rotate every credential it held from a clean device, and check your GitHub security log for commits or workflows you didn't make"; FAQ "GitHub tokens first" |
| B11 | Recap lines | restate B02–B10 |

## Where the brief's wording was changed

| Brief | Film | Why |
|---|---|---|
| still listed on skills.sh "as of November 29" | 26 November | [AIR] says "As of 26 November" |
| passing results from "Gen Agent Trust Hub, Socket, and Snyk" | "three security audits", labelled AUDIT 1–3 | [AIR] says "three security audits from independent scanners" and does not name them. skills.sh's audit partners are Gen, Socket and Snyk (Vercel changelog), but the report does not say these three were the ones on that listing |
| stars "may have been artificially inflated" | "most likely bought" | [AIR] wording |
| "steals your passwords" | "steals your secrets" | [AIR] says secrets and credentials; it does not list passwords specifically |
| MopsStealer can "survive reboots" | "stays through four scheduled tasks" | [AIR] names the mechanism |
| "51 repositories with a fake PC port of GTA VI" | 1 lure + 50 bot forks | [AIR] breakdown |
| "20 compromised repositories belonging to a legitimate developer" | "20 belong to a real developer, hijacked" | the developer is not named |
| "reinstall Windows from a clean source, change all passwords and tokens" | reimage; rotate every credential from a clean device, GitHub tokens first | [AIR] wording |
| "Claude Code and similar coding agents" | kept: "Claude Code and similar agents" | [AIR] says coding-agent skills and plugins; nothing says Claude Code itself was compromised, and the film does not claim so |

## Not claimed

- That Claude Code, Anthropic, skills.sh, GitHub or Notepad++ was breached. The updater is a genuine signed file that was misused.
- How many people installed a fake, or what was stolen from anyone.
- That my Mac check proves anything about Windows machines. It only shows that my own skill folders hold none of the three file names.
