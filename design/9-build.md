# 9. Build notes (stage 9)

One note per layer as it's built on the `rewrite` branch (both repositories), with its size
against the budget, its checks, and where it differs from the function list.

## The application layer (runtime plugins), 2026-11-21

In `promptpipe-plugins`, branch `rewrite`: `runtime-records`, `runtime-chats`,
`runtime-profiles`, `runtime-send`, `runtime-plugins`, `runtime-storage`, and `test/` (Node's
test runner with stand-in calls: `npm test`).

**Checks**: 26 tests pass without a phone; terms-check 0; every line within 100 characters
(Prettier 3.3.3, run from a temporary download, nothing added to the project).

**Size**: 1,340 lines against a budget of 700 (see `8-functions.md`, "Measured in the build").

**Re-estimate** (decided 2026-11-21: from real numbers): the application came out at 1.9 times its
budget. If the other layers overrun the same way, the app is about 6,700 lines; adapters are
thinner than deciding code, so the expected range is **5,000–6,000** lines, every feature kept,
against today's 9,226. Each layer's note updates this.

**Where it differs from the function list** (each also written into the design files):

- Flat records: every collection is one list and a child names its parent (`3-terms.md`).
- `value_get` became small getters (`setting_get`, `provider_get`, `profile_get`, `model_get`,
  `options_get`, `block_on_get`, `plugin_setting_get`): one per question, simpler to read.
- `record_apply` applies an operation to the State as it is now, saves what it touched and
  commits it (D2), so saving and committing happen in one place.
- Tags: `chat_tag_build`, `turn_tag_build`, `turn_tags_build` (pure) instead of `tag_add` and
  `tag_remove` (records do the rest).
- `query_parse` lives in `runtime-chats` and the screen uses it too (it was listed twice).
- `chat_load` (a chat's turns into the State once), `chat_files_build` (a chat's files for
  saving), `chat_file_build` (a safe, unique file name) were missing from the list.
- The chats folder's place is the setting `storage.chats_folder`; copying a folder is `file_move`
  with `copy` (`4-ports.md`).
- Counter tags' numbers are saved as `counters.json` with the chats (the State's `counters`).
- The State counts the pages being opened (`opening`), so two sends can't both open the last page.
- A side request's answer is what `message_send` returns; nothing else carries it.
- `plugin_write` also goes back to the previous copy (`previous`) and writes your copy of a
  built-in plugin (`copy: "yours"`) (`4-ports.md`).

**Carried over as content, not code** (X6): the eight template texts, word for word, as Markdown
files in `runtime-profiles/templates/`.

**Libraries**: fflate 0.8.3 in `runtime-plugins/vendor/` (with its licence), not counted.


## The core (Odin), 2026-11-21

In `promptpipe`, branch `rewrite`, folder `core/`: `main`, `server`, `router`, `files`,
`plugins`, `api`, and the JSON adapter `json`; `core/test/test_core.py` runs the built core
against real HTTP.

**Checks**: compiles with `odin check -vet -strict-style` (dev-2026-11); the 17 checks of
`test_core.py` pass against the running program (the key, the challenge, writes and outside
changes, paths that can't leave their root, the phone's storage rules, search, pattern reads,
copies, plugin hashes, which copy runs and is served, the catalogue's signature, the token, and a
local API job answered by a stand-in screen); every line within 100 characters (wrapped by hand
and by a small script: Odin's formatter isn't installed here).

**Size**: 1,185 lines against 580 (2.0×): api 241, files 313, json 52, main 62, plugins 247,
router 116, server 154. Wrapping long JSON templates and conditions to 100 characters took about
200 of them.

**Re-estimate**: both layers built so far came out at about twice their budgets. If that holds,
the app is about **6,500–7,000** lines, every feature kept (today: 9,226). The adapters still to
come (platform, loader, page side, screen) decide where it lands.

**Where it differs from the function list** (written into the design files):

- The platform's check (S2) is `/challenge?nonce=…`: the core answers HMAC-SHA256 of the nonce
  with the key, so the key is never sent.
- The port over HTTP is `POST /call` (an envelope in, an envelope out) and `POST /event` (the
  app's `job_changed`); `GET /events` is the event stream (server-sent events, the last 200 kept
  for a reconnect).
- The phone's storage (`device`) is read and listed; the only write is a `.nomedia` marker and the
  only delete a folder named `PromptPipe` (the old app's, X5).
- `file_read` takes a `pattern` (`*` for one path part) to read every chat's `meta.json` at once.
- A job the caller leaves is cancelled with `job_received` and `request: "cancel"`; the runtime
  stops its send.
- The catalogue's two public keys are placeholders until the key is made on the phone (S8); until
  then no catalogue is accepted (safe by default).
- Plugin copies: built-in in the APK's `plugins/`, updates in app-private `plugins/`, yours in the
  app folder's `.promptpipe/plugins/`, each with a `-previous` folder for going back.

**Not reused**: nothing from the old core; only the Odin library's own API was looked up.

**Next layer**: the platform (Kotlin), which can't be compiled here: you build it on the phone.

## The platform (Kotlin), 2026-11-21

In `promptpipe`, branch `rewrite`: `app/` (Gradle files, the manifest, the launcher icons carried
over as part of the look) and `app/src/main/java/dev/zieviox/promptpipe/`: `App`, `Core` (the app
folder, starting and checking the core, R1, R8, S2), `Port` (the envelope over the extension's
port; the platform's calls; `site_*` passed on to pages), `Pages` (sessions, page scripts,
recovery, pop-ups, `page_changed`), `MainActivity` (the views, the region, Back, Alt+S, sharing in,
the picker), `Repo` (JGit), `Credentials` (Keystore, `http_fetch`), `Services`, `KeepAlive`;
`core/android/shim.c`; `scripts/build.sh`, `scripts/plugins_copy.py`.

**Checks**: none possible here (no Android build environment, as agreed): it's compiled on the
phone. Written against the APIs the old app already builds with (GeckoView 144, JGit 5.13).

**Size**: 959 lines against 520 (1.8×).

**Where it differs or needs your decision**:

- **The app folder is `Documents/PromptPipe`** (or the app's own external folder without
  all-files access), not `/sdcard/PromptPipe`: that's the old app's, which the new one only
  imports (X5). Documents is Android's standard place for documents you make.
- Alt+S while a page has the focus reaches the screen as `back_pressed` with `key: "Alt+S"`.
- The application names the chats folder, the author and the remote in each git call.

**Reused because there's no other way** (reported, X1): the Bionic shim's three no-op pthread
calls and its 64-aligned thread-local, and the build steps for linking Odin against the NDK.

## The loader and the page side, 2026-11-21

**Loader** (`promptpipe` `rewrite`: `app/src/main/assets/ui/index.html`, `loader.js`): routes each
call (the application's in this page, the core's over `POST /call`, the platform's and `site_*`
over the relay), carries events (the core's `/events` stream, the port's events; `job_changed`
goes to the core's `POST /event`), holds the one `State` (`state_get`, `state_set(change)` then a
redraw through `redraw_set`), loads plugins (runtime first by `order`; safe mode: built-in copies
only; a failing runtime plugin of yours restarts in safe mode naming it; `.css` joins the page,
`.js` runs in its own scope with its own `PP`, everything else and the `content_script` files are
content for `content_read`), runs hooks (`chat_route`, `block_text`, `send_before`, `reply_after`
for the plugins with a live block in the chat's profile; the rest for every plugin), and starts:
`app_get` → plugins → `state_load` → `app_start_run` → draw. 197 lines (budget 180).

Plugins register with `PP.plugin_set({ functions, calls, events, hooks })`: functions join `PP`
under their names, calls join the application's part of the call table, events and hooks are
listened to.

**Page side**: in the APK, `ppext/` (manifest; `relay.js` on the app's own screen;
`page.js` in site pages: joins the port, says hello, runs the scripts the app hands it with
`script_run` (each returns stages; `PP.stages` live, `PP.defaults` the ones before it), answers
`site_*`, reports `page_changed` with `ready` when the chat box shows); 70 lines (budget 40). In
the plugins repo, `runtime-site` (the default routine as a content script, with Turndown 7.2.5 and
turndown-plugin-gfm 1.0.2 in `vendor/`): `site_send`, `reply_read`, `reply_format`, `site_read`,
`site_model_list`, `site_model_set`, `site_chat_list`, `site_report_build`, `ready_get`; the
runtime's `provider_build` hands it (then the provider's own script) to each page. Tested in
Chromium against a stand-in site (sending, streaming, a table read as GFM, a refusal, every turn).
503 lines (budget 160): Prettier spreads its long object literals.

**Running total so far** (lines of code): runtime 1,424, site 503, core 1,185, platform 959,
loader 197, page script 70 = **4,338**, before the screen (budget 1,360).

**Still to build** at that point: the screen, the optional plugins, the old-content import, the
catalogue, and this note (all below).

## The screen, 2026-11-21

`runtime-screen` (tags `runtime`, `ui`; order 90) in the plugins repo. Preact 10.29.8 and htm
3.1.1 draw the screen from the `State`: every component is a plain function of its inputs with no
state of its own, so the State is the only state. markdown-it 15.0.3 shows replies, with HTML
escaped (S10), tables (D5) and a Copy button on code. SortableJS 1.15.7 reorders lists: a drop is
undone on the page and sent as a record move, so Preact stays the only thing changing the page.
All four are pinned in `vendor/` behind `view.js`, the adapter.

- `commands.js`: the command table (strategy 2) that the menus, keys, Find, help mode and guides
  read. `RUNS` holds what a dialog's OK or a sheet's item runs with data; those aren't listed in
  Find.
- `chat.js`: the header with the provider, model and status dot, and the provider menu. The turns:
  long messages folded, thinking folded, reply actions, swipe right to quote and left to copy.
  Sends on their way, queued (Move up, Edit, Remove) and failed (Check, Retry, Edit, Dismiss, Open
  the site, Copy page report). "↓ 1 new", and the message box (Enter or Ctrl+Enter, ↑ edits the
  last message, bigger box, Stop).
- `lists.js`: the chats list (pinned, your order of folders and chats, empty folders as `Folder`
  records, search, tag chips, select, drag), the site view's bar (tabs, address bar, linked chat),
  and Find (chats, functions, messages; ranked; snippets with the matches marked).
- `sheets.js`: Settings drawn from the schemas, with each section's extra rows and any plugin
  command placed in that section. The chat sheet, moving chats, model and options, Quick edit,
  profiles and blocks, adding a block, the preview, the prompt library, plugins with the catalogue
  and installing, plugin settings, credentials, the storage check, history, the core log, help,
  quick start, guides, site chats, a turn's details, and the outside-change dialog (D7). What a
  sheet reads when it opens (models, history, log) is read once per opening, into `ui.loads`.
- `actions.js`: linking a chat to the page, importing from it, export and import, chat and message
  tags, renaming, deleting chats (they stay in the history), folders, text files, attachments,
  another page, the page report, credentials.
- `screen.js`: the root draw (one frame at most), the theme (mode, accent, theme plugin, scale,
  text size; the system bars follow), staying at the bottom, marking finished replies as new, keys
  and Back (Escape closes what's on top first; `back_pressed` is answered here), shared text and
  files, help mode, and the guides (the welcome guide on a first start).

**Checks**: `test/test_screen.js` runs the real loader and every runtime plugin in Chromium
against a stand-in core. It covers the welcome guide, the chats list, Settings and its sections,
the plugins sheet, Find by key, a first message making a new chat whose files are saved, and no
page errors. Screenshots were checked in light and dark.

**Size**: 3,011 lines with its CSS (budget 600). Most of it is the sheets: Prettier puts each
item's fields on their own lines.

## The optional plugins, the old app's import and the catalogue, 2026-11-21

- **Memory** (UC43): pinned facts, then the earlier chat; below the maximum everything in full.
  Above it, recent turns stay word for word and older ones go in as summaries, coarser the older
  they are, each made once in the background by a side request. Your side and the AI's go apart
  or together. "Only what this site chat hasn't seen", the AI named per line when the chat used
  more than one site, and the profile's "at depth N" prompts go among the messages. Text from the
  chat can't pose as memory's own structure. The summaries are chat data (D6), shown and edited as
  the chat file's folded "Memory" section. Its labels, request and sent text are the old app's
  words (X6).
- **Sub-chats** (UC44): a run of turns with one site chat is a sub-chat (the turn's `page_url`).
  `chat_route` sends the next message to a new site chat on the provider you pick, back to an
  earlier one, or where it was. "New sub-chat here" under a reply branches: the branch sees the
  chat up to that reply, then only its own turns (Memory asks `sub_chat_turns_get`). Dividers and
  a "Next message" note are drawn through the `turn_render` hook.
- **Base64** (UC45): encoding, the instruction word for word, lenient or strict decoding that says
  what it fixed, and "Decode base64" under every reply even when the plugin is off.
- **OpenAI-style API** (an `api` provider): the address, a credential name (the platform adds the
  key for its hosts only), real streaming, and the service's model list.
- **DeepSeek** and **Qwen Chat**: selectors and options as data, plus small content scripts
  (DeepSeek: refusals and the human check; Qwen: refusals, the model list that opens by itself,
  the folded thinking card). **Ember** and **Paper**: colour tokens only.
- **Page report**: there's no separate plugin. The generic report is `runtime-site`'s
  `site_report_build` (a provider's own `report_build` wins), and the screen copies it from the
  provider sheet and from a failed send.
- **The old app's import** (`old-app-import`, removable, X5): on the first start it marks
  `/sdcard/PromptPipe` and the old app's own folder with `.nomedia`, zips each whole (git history
  included) into `.promptpipe/backups/`, then imports:
  - config.json: settings, profiles in every earlier shape (blocks, `pipe.rows`, the plugins that
    were on, the System prompt plugin's stack as linked blocks), plugin settings under their new
    keys through `old_keys`, and provider settings;
  - the prompt library (both file names);
  - every chat file with all its fields;
  - Memory's summary files.

  Chats already here are skipped, so an import that stops part way picks up again at the next
  start. Settings › Chats and storage gets "Delete the old app's folders" (asks first; the core
  deletes only folders named PromptPipe there) and "Import again".
- **Catalogue**: `catalogue.json` lists every plugin with its version, path, built-in flag and the
  SHA-256 of each file. `scripts/catalogue_build.py` writes it. `scripts/catalogue_sign.py
  --new-key` makes the ed25519 key on the phone: the private key goes to
  `~/.promptpipe/catalogue.key`, you copy it to your password manager, and the public key is
  printed for `PUBLIC_KEYS` in `core/plugins.odin`. `scripts/catalogue_sign.py` then writes
  `catalogue.json.sig`. Checked against the core's `catalogue_verify` with a throwaway key: signed
  is accepted, changed is refused.

**Refinements to the earlier layers made while building these** (reuse rather than additions):

- The loader applies an application call's `{ state, targets }` answer through `record_apply`, so
  calls that change records are saved wherever they're called from. `plugin_set` also takes
  `commands` and `sheets`.
- `record_export` and `record_import` are built (`runtime-records/export.js`), and so is the
  shared `repo_commit`.
- Each chat's plugin data is loaded with the chat (`chat_data_get`, `chat_data_set`). An edited
  section goes back to its plugin through `chat_section_parse`.
- A side request can go out `plain` (without the profile's blocks), and a route can lend only a
  provider.
- Three hooks were added: `turn_render`, `model_list` (API providers) and `app_start`.
- The core's `file_list` can include hidden entries.

**Checks**:
- 35 tests pass (`npm test`, the screen's and the page side's in Chromium).
- 17 core checks pass, plus the catalogue's signature check.
- The call contract: 74 calls (73, plus `chats_folder_get` from the duplicate check) and 7 events, names checked.
- The terms check is clean (only the vendored libraries' own words).

**Measured** (lines of code, comments and blank lines not counted; Prettier at width 100 for JS):

| Part | Lines | Budget |
|---|---|---|
| runtime (records, chats, profiles, send, plugins, storage) | 1,608 | 700 |
| runtime-site | 503 | 160 |
| runtime-screen | 3,011 | 600 |
| core | 1,190 | 580 |
| platform | 963 | 520 |
| loader | 242 | 180 |
| page script | 70 | 40 |
| optional plugins | 608 | 550 |
| **the app** | **8,195** | **3,540** |
| old app import (removable) | 421 | — |
| scripts (catalogue, plugins copy) | 106 | — |

That is 2.3 times the budget and above the re-estimate of 6,500–7,000. The screen alone is 2,400
over. No features were cut and nothing was packed (decided G).

## What needs the phone

1. **Build it**: `python3 scripts/plugins_copy.py` (it reads the plugins repo's catalogue), then
   the Gradle build. The Kotlin platform has never been compiled; expect a round of compile
   errors.
2. **Make the keys, once**: `sh scripts/keys_make.sh` (on the phone or computer you build on). It
   makes the APK's release key, which by default is your `debug.keystore`'s key under a new
   password, so the new app installs over the old one with nothing uninstalled. It also makes the
   catalogue's keys 1 (everyday) and 2 (backup), puts both public keys into `core/plugins.odin`
   and key 1's into the plugins repo's `catalogue.pub`, and prints what goes into your password
   manager. Then commit both, sign with `scripts/catalogue_sign.py`, and build with
   `sh scripts/build.sh <name> <code> release`. Until the keys are made no catalogue is
   accepted; the built-in plugins and installing from a link, zip or AI answer work anyway.
3. **Stage 10, parity**: walk the old app's behaviour (2b) on the phone. Also try DeepSeek and Qwen
   on the real sites (their selectors are from November's page reports) and the old app's import
   on your real data. The import only reads the old folders, apart from the marker.

## Decisions to confirm

- The app folder is `Documents/PromptPipe` (the old `/sdcard/PromptPipe` is only imported).
- Preact 10.29.8, not 11: 11 ships no file that works without a bundler.
- Every plugin is built in, providers included, so a fresh install works before the catalogue is
  signed.
- Sub-chats picks a provider for a new sub-chat, not a profile: profiles no longer hold the site.
- Memory's "summary request carries" is the old switch "Run the profile's plugins on the summary
  request". "Prompts picked for summaries" isn't built.
- Renaming a chat keeps its file's name.
- Attachments added before a chat's first message are kept under `new/`.
- The old app's folder order and pins aren't imported (its order file wasn't found in the old
  code).
- Icons are text glyphs for now, not drawn to match the screenshots.

**Other sources** (added after the note above): another repository's catalogue is checked against
its own key, which it publishes as `catalogue.pub`. You see the key and accept it once when you
add the source in Plugins › Catalogue › Sources; from then on that source must be signed with that
key. The official source uses the keys built into the app.

**Reused from the old code** (reported, X1): the Bionic shim and NDK steps (above), and data rather
than code: the DeepSeek and Qwen selectors, Ember's and Paper's colours, Memory's and Base64's
wording (X6), and the old file shapes the import reads.

## The duplicate check and its merges, 2026-11-21

The clone-detection skill on the remake (vendored libraries and tests left out): 8,632 lines, 0.42%
duplicated (JS 0.29%, Odin 0.51%, Kotlin 1.08%, its import lists). Merged:

- **Opening a site page**: one `page_add` in `runtime-send` (the pool): within "Pages at once",
  counting pages being opened, tracked. Model and options, the first start and the site view's ＋
  use it. Fixed: Model and options opened an untracked page past the limit.
- **Creating a chat**: one `chat_create` in `runtime-chats`, used by the screen, the local API's
  jobs and site chats. Fixed: chats from other apps had no creation time.
- **Adding profiles with new ids**: the old app's import goes through the profile import
  (`record_import`, one clash rule: "Name (2)"), which now also says which new id each profile and
  block got, so imported chats keep their toggles.
- **Comparing site chat links** (`url_same`) and **a site's short name** (`site_name_get`):
  `runtime-chats` owns them; Sub-chats and Memory use them.
- **Base64 to bytes and back**: `PP.base64_decode` and `PP.base64_encode` in the loader.
- **Visibility and an element's text in site pages**: `runtime-site` exposes `visible` and
  `text_get` to providers' scripts (DeepSeek keeps its stricter check on purpose).
- **The default chats folder**: the core owns it and answers `chats_folder_get`.

Left as they are (in the skill's `accepted.md`): the core's JSON readers, the phone-path write and
delete rules, the HTTP read loops, the send queue's loops, the record lookups, sheets that look
alike, Kotlin import lists. 37 tests and the core's checks pass.

## The first run on the phone, 2026-11-22

Built and installed on the phone (Android 16, a Samsung A15). What it found, and the fixes:

- **Install refused** ("problem parsing the package"): the phone had 336 MB free. Not the APK.
- **Crash at start**: the screen's link check waited on GeckoView's main thread
  (`GeckoResult.poll`), which GeckoView forbids. It now answers at once. A crash is now written to
  `Download/promptpipe-crash.txt`.
- **The site view never showed**: the screen sent its place in pixels, the platform read
  fractions. The contract's `view_set` row now names the fields (`l`, `t`, `r`, `b`, fractions).
- **Pages never updated** (no address, title or ready state; closed tabs stayed): nothing listened
  to `page_changed`. The pool keeps its pages from it now, and a closed page is reported.
- **The old chats didn't come in**: the backup read the whole old folder (git history included)
  into the screen and sent it as one zip; the core refuses a request over 64 MB, so the import
  stopped each time. Now the core copies the folder itself, file by file in 1 MB pieces, into
  `.promptpipe/backups/old-app-shared` (a folder, not a zip: deviation from X5's "zipped", since
  copying needs no zip writer in the core and goes on where it stopped), only when the phone has
  room for it plus 500 MB; otherwise the import goes ahead without a backup and says why. The
  import shows a report of what it brought in. A chat file written by the old app's own code is
  now a test fixture (`test/fixtures/old-chat.md`).
- Gradle could not find the pinned GeckoView (a version from memory): the build uses the cached
  one, as the old build did.
- **The screen is watered down**: paused at your request; the parity walk comes next.

Every message between the layers was checked against the contract (app to platform, app to core,
app to page): the two above were the only mismatches.

## The screen against the spec and the wireframe, 2026-11-22

After the first phone run showed a watered-down screen, the screen was rebuilt in four steps
against `ux/SPEC.md` and `ux/wireframe.html` (`ux/spec-diff.md` has the list and what's still
open). Each step: build, test in Chromium with the stand-in core, screenshot with
`scripts/screens.js`, compare side by side with the wireframe's own screenshots, fix the gaps.

- Help mode keeps one line per command in the command table (`HELP` in `commands.js`); controls
  that aren't commands carry `data-help`, icon buttons name their command with `data-command`.
- "Show the page" opens the chat's provider page when none is open (it used to say "Get a
  provider first" with a provider set, one reason the site view seemed missing on the phone).
- The site view's layout follows the wireframe; the native page sits under the site bar
  (`region_get`), over the screen's placeholder card.
- Checks: 42 plugin tests pass (help mode added), the core's checks pass, the terms check's
  remaining hits are in the skills' own lists of old words and `build.sh` ("tool").
- Not run: anything on the phone since the first run. The next build is the check.


## Later: asked for, not now (2026-11-22)

- **An unanswered "Changed outside the app" survives closing the app** (Gtex: "I prefer if it
  saves across closing but it's not a priority"). Today the open questions live only in the
  State; they'd be saved with the app's files and asked again at the next start.
- **Attachments sent to the sites**: no provider plugin uploads them yet. Until one does, the app
  reports it (provider.accepts) instead of sending without them.
- **A backup option** (Gtex, 2026-11-23): everything the app keeps, saved to one file and
  restored from it.
- **The look**: every screen against the wireframe, with before and after pictures.
- **The guides' overhaul** (quick start, log-in help), and **versions and branches** (after the
  release).
- What `ux/spec-diff.md` still lists as open.

## Chat screen conventions, from a UI/UX search (2026-11-23)

Agreed with Gtex, to follow from now on (sources in the conversation: web.dev, Apple HIG, SAP
Fiori, TanStack, Smashing Magazine):

1. Text selection is Android's own: no custom gestures on text (no double tap, no swipes on
   replies); long press stays the platform's.
2. While text is selected, nothing scrolls or redraws under it; the chat follows the bottom only
   when you're already there and never pulls you back.
3. The message box changes size only when its text changes (never on every redraw), so the
   conversation doesn't jump.
4. Buttons (Undo, Redo) stay out of areas that announce changes.

Not taken (Gtex): a visually hidden status for screen readers. Hidden UI is worse UX here;
whatever is announced is also shown.

Done 2026-11-23 (Gtex: "Go, do all"): 1, 2 (a lock left by a save cut short is removed; the cause
is told in Logs), 3 (Settings › Chats and storage), 5, 6, 8, 10, 11. Untried on the phone.

Was to do when the fixing resumed, in this order:

1. The four conventions above, in the screen.
2. "Saved, but not added to the history: Exception caught during execution of add command" still
   shows on the phone after the fix that stopped walking the folder: show JGit's underlying cause
   in the message, then fix from it (suspected: the chats folder on shared storage refusing the
   index lock's rename).
3. The imported copies of the old app's nested history folders still sit in the chats folder
   (paths longer than Android allows): offer to remove them.
4. (Settled: no chat was affected; the chats loaded back. A backup option goes to Later.)
5. Remove the Select text button under replies (Gtex: yes).
6. Quick edit shows Edit twice (the "Edit profile" pill and Edit beside the profile dropdown).
7. (Settled: no permanent Undo button for now; the toasts and Find, as now.)
8. Qwen, from Gtex's page reports (2026-11-23): Stop is `button.stop-button` (aria-label Stop;
   the plugin's `#stop-message-button` is gone, so Stop was never seen); your messages are
   `p.user-message-content` (long ones folded with an Expand button, full text on the page);
   in the reply only a status card shows the current step's title
   (`.qwen-chat-thinking-status-card-title-text`, "Thinking completed" at the end); the thinking
   text itself is only in the drawer the card opens (`.ant-drawer`, half height, with
   `button.ant-drawer-close[aria-label=Close]`): `.qwen-chat-thinking-and-sources-content-
   thinking-container`, one `.qwen-chat-thinking-status-card` per step with its
   `.qwen-markdown`. To do: the Stop selector; live step titles; and the full thinking live
   (Gtex chose b): the plugin opens the drawer only while the site view isn't showing that page,
   closes it with its Close button the moment the site view opens (the screen tells the page),
   and never opens it while you're looking; read at the end the same way.
9. (Later: the look, screen by screen against the wireframe, with before and after pictures.)
10. Notices (errors and toasts) close with a tap instead of waiting out their time; one with a
    button (Undo, Redo, Reply ready) closes when its button or the rest of it is tapped.
11. One place for all logs (Gtex: "a global place for all logs"), one list, newest first, each
    entry with its time, kind and details, filterable by kind, with Copy and Clear, kept across
    closing the app: the notices shown (errors marked; a missed one can be read later), failed
    sends and their reasons, history (git) errors, imports' reports, the site pages' events
    (reloaded, crashed, not ready), the core's log (logs/core.log) and the platform's crash
    record (Download/promptpipe-crash.txt). Reached from Find and Settings › Advanced (where the
    core log used to be); an unread error puts a dot on the drawer's Settings button. No new
    buttons (Gtex wary of clutter).

Later (asked for, not now): see "Later: asked for, not now" above.

## Proposal: branches that match the site (2026-11-23, for Gtex's approval)

Gtex: "I need the branching on the app to match the source site." Today an edit replaces a
message in the app and sends a new one on the site, so the two drift apart. As the spec described
for later (ux/SPEC.md: reply versions "< 2/3 >", branches on Edit, Memory on the shown path):

- **The model.** Each message keeps its `parent` (the message it follows), so a chat is a tree;
  the chat keeps which version is shown at each fork. Nothing is replaced or lost: an edit is a
  new version next to the old one, "Send again" a new reply version.
- **On screen.** A message or reply with versions shows "‹ 2/3 ›"; switching shows that version and
  what follows it. Everything else (Memory, exports, the chat file) uses the shown path; the chat
  file keeps the other versions too.
- **On the site, kept in step.** Editing in the app edits that message on the site (Qwen's own
  edit, which makes the same branch there); Send again uses the site's Regenerate; switching
  versions in the app switches them on the site before the next send, so the site continues the
  same branch. Messages are matched by their site references (a reply's id is kept since today;
  your messages' ids need a look at Qwen's page).
- **Adding the site's messages** reads the version the site shows; switching versions brings in
  others as they're shown.

Built 2026-11-23 (Gtex sent the report, taken as approval; Send again = the site's Regenerate):
the tree, the path shown, "‹ n/m ›", Send again by Regenerate, the site switched to the shown
versions before a message. Still to do: edits on the site itself (Qwen's own edit), when a page
report shows its controls; until then an edit goes there as a new message.

Was needed first: a page report from a Qwen chat where a message was edited (it shows "< 1/2 >"), to
see Qwen's edit, version and regenerate controls. Questions for Gtex: see the conversation.

## The phone fixes and the design brought back in line, 2026-11-23 to 24

What changed, why, and the checks (the decisions themselves are in `2-requirements.md`, "Decided on
the phone"):

- **The message box** (UC7): GeckoView 160 or newer (`build.sh` picks it); the box is the engine's
  own (typing isn't written back, a quiet `state_set` for keystrokes); no size change on a tap; the
  buttons go under the text once it needs a second line (measured beside them, so it doesn't flip);
  a container scrolls the box, so a selection handle scrolled out isn't drawn over the chat; no
  press in the message area takes the cursor away; selections reach the keyboard start first
  (`keyboard_set`, `Keyboard.kt`, the setting `appearance.selection_ordered`); no state kept in the module.
- **Thinking** (UC1.3): the new reply's (Qwen opens its drawer only from the new reply's card; the
  page reader leaves out thinking that was there before sending); one block before and after the
  reply, open while it streams, folded once saved; how long it thought is measured by the app.
- **Plugins**: one "make it with an AI" section (copy first, Claude recommended, the guide folded);
  the chats list keeps Settings at the bottom.
- **The design brought back in line** (Gtex, 2026-11-24): `design/` now lives beside the code
  (text only; the screenshots stay on the design branch); the decisions from the phone written into
  the requirements; `terms-check.py` checks every name against `3-terms.md` (names waiting for a
  decision in `terms-pending.md`); retired words reworded with the design's own terms; the screen's
  words as decided (Catalogue, Runtime plugins, Plugin Sources, the filter chips, Title Case for named
  features); Prettier 3.3.3 over the plugins; the `Turn` and `Send` fields of decided features
  recorded in `3-terms.md`.

**Checks**: 77 plugin tests; the core's checks; Prettier clean; terms-check: 0 new strays, 230 names
waiting, 1 old word (the contract's `part`). **Not run**: anything on the phone since build 1028;
the Kotlin (`Keyboard.kt`, the popup rename) has never been compiled.

## One reply from Send to saved, and the decision list, 2026-12-11

Gtex, testing 0.9.0-alpha2: "It still feels like 2 different screens swapping rather than one
system that can load", and "Thinking block is nowhere to be seen". The cause: a reply on its way was
a separate item built from the `Send` (its own id, no tags, no versions, Send again and More
hidden), and at save the saved `Turn` took its place; a new version (Send again, an edit) showed
under the old one and jumped into its place at save; the saved turn kept only the thinking the
site's last read had, so thinking seen while it came could vanish.

- **One reply** (D11 to D13): `send_turns_add` (runtime-send) gives the screen the chat as it will
  be: each send already the `Turn` it fills (`send_turn_get`, the same `turn_build` that
  `turn_save` uses: its id `Send.turn`, the chat's tags, its place on the path, a new version shown
  in place of the one it replaces). The screen draws turns only; a send adds loading (the busy
  dot), Send now and Remove, Retry, Edit and Dismiss. Send again, More, the version arrows and Add
  tag are there from the first moment, off (Iske `-- of@SAVED-`, M3 disabled, Prism's e19c6c8) until
  saved.
- **Thinking kept** (D12): the saved turn keeps the thinking that came while the reply was written
  when the site's last read has none.
- **The decision list** (`DECISIONS.md`): the one list of what Gtex agreed, from the app as on main
  today (the newest decision wins), each decision with a check in the plugins' tests (`D` and its
  number in the test's name, most in `test/test_decisions.js`): the screen drawn at 412 x 915 dp,
  UI scale 70, and measured. `iske_update.py` keeps a new Iske only when they pass. Gtex's answers
  on the older decisions are in its Parked part (D30 to D33).

**Checks**: see the commit. **Not run**: anything on the phone. A folder's ✎ is under 48 dp (the
drawer's D26 check runs as a todo, parked with D30).


## The parked decisions built (D30 to D33), 2026-12-11

Gtex: "Do the parked". Each has its check in the plugins' `test/test_decisions.js`; Iske's parts
are Prism's (8d16fe5, 29cf3e0, cfe9ca1), pulled with `iske_update.py` (the checks passed).

- **D33, one item per turn**: the chat's list had two items per turn (your message, the reply), and
  Iske's "N new" counts items, so a new reply counted twice. A turn is now one item (your
  message's group, then the reply's); Iske puts 16 dp between an item's top-level groups in a
  `pl` list, as between items (measured: 11.2 px at UI scale 70, as before).
- **D31, thinking open while it thinks**: found in git: on 2026-11-24 (df2c754) the block was
  open by your tap, else while "thinking and no reply yet", and folded once the reply's text
  started; lost when the screen moved to Iske (the layout said `ec`, closed). Now `e@THINK_OPEN`
  (open while the send thinks with no reply text yet); a tap's choice stays (Iske keeps it).
- **D32, Pause and Resume**: the line over a chat's first waiting message ("1 message waiting",
  why it holds, Pause or Resume), as `queue_bar_render` had it before e15a9c5 (2026-11-29). The
  queue itself (`queue_pause`, `hold_get`) never lost it.
- **D30, picking folders and ✎**: a folder's ✎ did nothing because the header's own target lay
  over it (Iske 29cf3e0 fixes it). A hold on a folder picks it (`Ui.selection.folders`, a hold
  again unpicks it); a picked chat or folder shows ✎ (a chat's in place of its time); a chat's
  opens it with its Chat sheet (the sheet edits the open chat), a folder's its menu; editing ends
  picking unless several are picked. Pin, Move and Delete act on the picked chats, off when none
  is (M3 disabled). The folder piece takes `$picked` (Iske cfe9ca1: params as modifier sources).

**Checks**: see the commit. **Not run**: anything on the phone.

## Character cards, reminders and the context limit (2026-12-12, D34 to D45)

Gtex's go 06:15 ("Other than that: go"), from Herald's list and Gtex's changes of 12-12.

- **Two passes in `message_build`**: the first measures each block's text; the plugin that answers
  `limit_get` gives the limit; the second gives each plugin block its `room` (the limit less the
  others) and all blocks' depth texts and `built` details. The turn keeps `limit`; "Sent with"
  says how much was made shorter or is over, ⊕ gets a dot, Quick edit's Context limit line shows
  the numbers. Nothing of a card is cut (Gtex: "no dropping"); card mips come in the next update.
- **Reminders plugin**: "every N" and "at depth N" left System prompts (they send every message,
  first only, or off). Old prompts with them, and the Roleplay template's Reminder, become
  reminders blocks when the app loads (`storage.js` `blocks_migrate`). A reminder sends its own
  text, or another block's (`reminds`), with a sub-reminder for each detail (`details`).
- **Context limit plugin**: split out of Memory (Memory 5.0.0 fills its `room`); `memory.budget`
  becomes `context-limit.max`.
- **Character card 2.0.0**: the Library's Characters and Lorebooks sections; the card page; the
  preview; export as PNG (tEXt `chara` and `ccv3`, CRC-32; the PNG's own picture kept at
  `cards/<id>.png`) or JSON; a chat's card in Quick edit with toggles the chat keeps once changed;
  no card block = right above your message (`default_place`); the opening as the character's
  first message, "not sent yet" until your first message; the picture and name before each reply
  and on ⊕ (`character_get`); post-history instructions at depth 0; World Info import and export;
  a lorebook you keep goes into a chat from Quick edit (Add a lorebook); Chub in the site view with
  "Import to PP" (`card-sites-page.js`, handed like a provider's scripts).
- **Iske** 619f06d (an empty `i@` value draws no icon) and 9ff3f82 (a toggle with a function is
  usable on its switch), both from Prism for this.

**Checks**: 181 of 181 (card flow 5, card decisions 9, card unit 16), terms check back to the 15
names that broke the list before. **Not run**: anything on the phone; card sites (the cloud
cannot reach Chub).

## Gtex's card sites update (2026-12-12, D44)

Gtex tested 0.9.0-alpha4 on the phone and sent his own update: Character card 2.1.0 and a new
plugin, Card sites 1.1.0 (`card-sites`). Merged as cards 2.1.1 and card-sites 1.1.1.

- **What the phone showed**: api.chub.ai answers the app's own request with 403, and the page's
  request to api.chub.ai fails with "NetworkError". Chub's page crashed in the site view on a
  bad saved value (`CHUBEVENTSOBJ` with no `active` list).
- **Gtex's update**: the card sites code is its own plugin, which needs the Character card plugin
  (it calls `card_link_read`, `card_bytes_read`, `card_node_read`, `card_preview_open`). The page
  reads the card itself: the addresses Chub's own page asked for, the card picture on
  avatars.charhub.io, the public data on gateway.chub.ai then api.chub.ai, then Chub's download.
  The page script removes the bad saved value and loads the page again once.
- **Changed on merge**: `card_node_read` reads Chub's field names (card-fetcher's map, MIT):
  Chub's `first_message` is the opening, its `description` the creator notes, and so on; before,
  a card from Chub's data had no opening. 14 names renamed to the term list. `"order": 60`, so
  Card sites loads after the Character card plugin and its Library section comes last. The
  export toasts give the full path (Gtex could not find the export folder).
- **Gtex's choice (13:06)**: the app's second try sent Chub's own Origin and Referer after Chub
  refused the app, against "no bot-protection bypass". Gtex chose "Only the page reads": removed
  in Card sites 1.2.1.

**Checks**: 188 of 188 (Card sites unit 6, D44 check on the real app). **Not run**: anything on
the phone; the sites (the cloud cannot reach them).

**Then, the other card sites (Card sites 1.2.0, Character card 2.2.0)**, from card-fetcher v1.0.77
(Gtex: "Why not get it from there?"; its source came from the Go module mirror, MIT): Character
Tavern, WyvernChat, PepHop, NyaiMe and AI Character Cards, the sites with no login. As with Chub,
the page reads: `SITE_READS` in the page script asks the site for the card's data and its card
picture; `card_site_build` (cards-sites-build.js, with card-fetcher's licence) puts the site's
fields over the picture's card (a blank site field keeps the card's). A picture the page cannot
get, the app gets with an ordinary request. Chub's pattern takes any subdomain (venus.chub.ai).
`wyvern` joins the term list; the terms check allows the licence's "WARRANTY OF ANY KIND".
**Checks**: 197 of 197 (new: 5 unit, 4 page-script checks in Chromium on stand-in pages with
every request answered by the test). **Not run**: the real sites, the phone.

**Gtex's notes (14:01): profiles, card sites, titles (Card sites 1.3.0, the screen 1.13.0 and
1.14.0)**. "Changing profile should happen in the quick menu directly (drop down)": Quick edit's
profile line was already a `cd`; Iske dcf8060 (Prism) makes `cd` an M3 exposed dropdown menu, and
a line with its own tap under it is a menu action after a divider. "We have no way of making a new
profile": `profile_add` makes a profile from the Plain template with a free name ("New profile",
"New profile 2", …) and opens its page; from Quick edit's menu it also becomes the chat's profile.
It is on the Profiles page, in Quick edit's profile menu and in the Edit profile page's menu.
"Sites should be on the same page": the card sites are lines in the Library's Card sites section
(D44). "Titles need to look cleaner instead of like a button": Iske dcf8060 gives section headers
no filled box. **Checks**: 197 of 197; the menu in Chromium (pick a profile; New profile from the
menu makes it the chat's profile and opens its page). **Not run**: the phone.

**The site view's menu (D46; the screen 1.15.0, Card sites 1.4.0)**. Gtex (14:39): "Gimme a
"copy page report" option in the browser burger plz / Also give me the ability to close it".
The ⋯ beside the address (it copied the report at once, with no menu) is now ⋮ with a menu: Copy
page report, Close this page, Close the site view. Each closes the menu first. Close this page
is for pages with no ✕ on their tab (card site pages are never linked to a chat). The site page
is the platform's view over the screen, so it would cover the menu: the page now hides while a
sheet, a menu, the drawer or a dialog is open over the site view (`view_page_get`), and shows
again when it closes. Card site pages had no `site_report_build`; card-sites-page.js now gives
one: the site, card page yes or no, each request of the last read with its answer (query values
removed), and the site's own fetch and XHR requests. The stand-in platform got `view_set`.
**Checks**: 199 of 199 (new: D46 in Chromium, the page report on a stand-in PepHop page).
**Not run**: the phone, the real sites.

**Card sites 1.5.0: the page's own fetch**. Gtex's phone test (14:36-14:41): Chub, WyvernChat,
PepHop and NyaiMe all failed with "NetworkError"; Character Tavern (same host as its page) got a
real answer (404). Cause: the page script runs as a content script (ppext page.js, MV2, no host
permissions), and its plain fetch is not the page's own, so the API hosts on other domains block
it. Now every request goes with Firefox's `content.fetch` (the page's own, with its origin and
cookies), the options copied in with `cloneInto`; answers are read as text. Gtex: "Can you do the
plugin fixes so I can test them?" **Checks**: 70 of 70 card and decision checks; the stand-in
pages give a `content.fetch` and the checks count that every request went through it. **Not
run**: the phone, the real sites. Character Tavern's 404 and AI Character Cards' missing button
wait for page reports.

**Card sites 1.6.0: Gtex's page reports (15:41)**. Character Tavern's `/api/character/` answers
404: the site (SvelteKit) now gives the card in its own page data,
`/character/<path>/__data.json` ("devalue" format: a flat list, values named by index), read by
`page_data_read`; a failed data read no longer stops the card picture, and the message gives the
page's note. AI Character Cards moved to `/cards/<number>` with an API
(`api.aicharactercards.com/api/cards/<n>/versions/<v>/fields`); the version comes from the
page's own requests, else from the card's data. Its field names are NOT KNOWN (no answer seen):
each card field takes the first of a list of possible names, and the page report now lists each
JSON answer's keys, so the next report shows them. Report addresses are cut with plain text work
(on the phone the URL object let the query values through). The request list is on the page's
window (the app hands the script again at each hello: the report saw an empty list). Nouns
`tavern`, `aicc` added (card-fetcher's names). **Checks**: 75 of 75 card, decision and name
checks (new: Tavern page data, Tavern picture after a failed data read, AICC fields, AICC field
names, the page's note in the message). **Not run**: the real sites, the phone.

**One reply from Send to saved, part 2 (Gtex 2026-12-12 16:40-16:48)**. Gtex on alpha6: "Why
does it gray out the options?", "yes I want the options because I don't always want to regen just
to retrieve a reply that didn't come through", "The reply is clearly using 2 screens. The text is
completely off between the loading and final", "Stop trying to cherry pick details". Cause: a
reply on its way and a saved reply were 2 records filled by 2 reads. On the page, the live update
took the element's plain text (with the thinking in it) while the final read made Markdown; the
live update had no model. In the app, the send's view took the chat's model, no message blocks
or notes, and the chat's tags only. Now (runtime-site 1.1.0, runtime-send 1.3.0, runtime-screen
1.16.0): the page reads the live reply with `reply_format` (the one text path, `markdown_get`,
which no longer falls back to the whole element) and sends the model it shows; the send keeps
what its message carried (`built_get`) at once, and the send's view and the saved turn take the
model, tags and blocks from the same functions (`reply_model_get`, `reply_tags_build`). Every
action works while the reply is written: Send again stops the page's wait and sends again
(`version_send`), Add tag keeps the tag with the send (`send_tag_add`), More opens the reply's
sheet (Check takes the page's reply while it's written and ends the wait; nothing found leaves
it). Only the version arrows wait for the saved reply. Reply plugins (`reply_after`, such as
Base64 decode) still run only at save, so their change shows then. **Checks**: 205 of 205; new:
D11 on a site (the reply while written and the saved reply, part by part, with a model the page
shows and a tag added while written; it fails on the old send code), test_live "the live reply
is read as the saved one" (fails on the old page code). **Not run**: the phone, the real sites.

**Save page code, Character Tavern's JSON lines, the preview's missing picture (Gtex
2026-12-12 17:06-17:10)**. Gtex: "How about you give a page code option?" The site view's menu
has Save page code (runtime-screen 1.17.0, D46): the page report call (`site_report_build`) takes
`whole` and gives the page's own HTML, saved in the app folder's export/pages/<provider>-<time>.html
(a file: a page is often bigger than a phone's clipboard takes). Character Tavern (Card sites
1.7.0): the page data came as JSON lines ("unexpected non-whitespace character after JSON data at
line 2"): SvelteKit puts each promise's value on a later line; `page_data_parse` reads them and
`page_data_read` puts each value in place of its promise. The download address answered 404: a
picture address in the card's data, then a picture on the page that names the card, is tried; the
report lists the card's keys. AI Character Cards imported with no picture in the preview: the
picture could not be made on the phone, and `bytes_read` hid why (`catch(() => "")`). Firefox
reads a picture's type from its bytes (gecko ImageBitmap.cpp, `GetMimeTypeFromContent`), so a
Blob without a type is not the cause. Now the preview says "No picture: <reason>." (Character
card 2.2.1); the cause waits for that line. **Checks**: D46 (Save page code writes the page's
HTML under export/pages), Tavern JSON lines with the picture from the data, a card with a broken
image still comes in and the preview says why. **Not run**: the phone, the real sites.

**Chat messages through the phone's page script on a Qwen-like page (Gtex 2026-12-12 18:24:
"Test sending messages and stuff too")**. A new check runs a chat message from Send to the saved
reply through the phone's own page script (ppext page.js, with a stand-in of the platform's port)
on a stand-in Qwen page (test/fixtures/qwen-page.html, as Gtex's page code of 18:32 shows a phone:
while Qwen thinks, the reply holds only a status card with the title of what it thinks about,
beside Skip; the thinking card and the answer come after). It found: (1) after any Stop, Send
again and Check failed at once with "Stopped": page.js kept the stop until the next new message.
Now a stop ends only the waits that run when it comes (`stage_run`; app change, needs a build).
(2) Send again while Qwen still writes found no Regenerate (Qwen shows it only on a finished
reply): the site's Stop is pressed first, then Regenerate is waited for (`regenerate_find`,
runtime-site 1.2.0). (3) On a phone the live thinking was empty: the plugin read only the
desktop's thinking. The status title is now read as the live thinking, and dropped at save when
the drawer gives the whole thinking (qwen-chat 3.6.0). (4) Check while the reply is written
waited for the page (up to 30 s with Stop still on) and dropped the message's notes: it now takes
what the page shows at once and keeps the notes (runtime-send 1.3.1). **Checks**: 211 of 211;
new: D11/D12 on the Qwen-like page (thinking while it thinks, one reply, Skip never tapped),
Send again while it writes (the site's Stop pressed once, 2 versions, 2/2), Check while it writes
(at once, the notes kept). Each fails on the old code. **Not run**: the phone, the real Qwen.

**Personas in the Library and the "/" command list (Gtex 2026-12-12 18:50 to 18:56: "Can we have
a section in the library called personas?", "have another panel above the card for persona
instead of a block", "For now 1 + import support", "Also command list if it's not big")**. The
persona lives in the Character card plugin (2.3.0), next to the card it sits above: the Library's
Personas section, a page for each persona, "You are: ‹persona›" on top of Settings (it replaces
"Your name", D23), the chat's persona panel above the card's panel in Quick edit, and its text
right above the card's text in the same block (D47, D48). SillyTavern personas files come in with
their pictures (matched by file name) and go out the same way (D49). The screen asks the new
`persona_get` hook who you are, and puts the name beside your messages (D50; Iske 9880f27 shows
a bubble's caption in the `pl` look when its line has a picture or letter, screen 1.18.1). Commands with `slash` show in
a list when the message box starts with "/" (runtime-screen 1.18.0); /character and /persona
(Character card) and /plugin (Plugins 1.3.0, with the plugin guide) send a request in a new chat
with the profile off, and a reply that holds the thing gets a line under it that opens a preview
or installs the plugin (D51). `user.name` stays as a hidden setting for the name set before.
**Checks**: decision checks 47 of 47; new: persona_library (D47), persona_chat (D48),
persona_caption (D50), persona_import (D49), persona_command (D51); D23 and D34 updated with Gtex's words. **Not run**:
the full suite after the Iske pin (Gtex 19:30: "Test later"), the phone.

**Phone notes of 2026-12-13 (Gtex 07:42 to 07:47; "They all look good" to Spec Ops' proposals)**.
(1) Qwen kept showing Update and nothing changed. Most likely cause: a copy of Qwen Chat of your
own. Your own copy runs first (core `copy_running`), so the update went into a copy that never
runs, and nothing said so. Now Update leaves your own copy alone and names it in a dialog,
"Replace your copy?"; yes removes it and installs the update (D53, runtime-plugins 1.4.0, screen).
(2) The AI's plugin or card came back, but nothing installed it. Cause: Turndown fences only
`<pre><code>`; the sites draw code otherwise (DeepSeek: a `<pre>` of spans; Qwen loads a code
editor, Monaco, whose lines are placed by `top` and spaced with no-break spaces). So the reply's
JSON became escaped plain text. Now any `<pre>` and any Monaco editor come in as a fence, as the
site wrote it (`code_read`, runtime-site 1.3.0). The Qwen shape is from Monaco's own structure,
not yet from a Qwen page code. Every reply's ⋮ menu also has Install as a plugin, Add to
Characters and Add to Personas, which say why when the reply holds none (D52; from Find, the
open chat's newest reply). (3) A tap whose work runs over 0.3 s puts its name on `ui.busy`, and the
loading bar runs on the top-most open page (D54; Iske 53da742 `busy()`); a tap that fails now
says so in a message (it was only logged); `PP.busy_run` is there for plugins. (4) Text fields
grow to 8 lines, ⤢ shows one full screen and Back closes it first (D55, Iske 4d50676); code
blocks show their language and Copy, tables sit in a box that scrolls across (D56); the old
markdown-it fence override (a Copy button with no handler) is gone. Grids: Iske has them
(`L -- gr`, `gr2`, `ax`), the spelling waits for Gtex. **Checks**: D52 (the menu, its reasons, from Find), D53 (test_plugins: asks, then
replaces; fails on the old code), site code blocks (DeepSeek, Monaco and plain shapes; fails on
the old code), D54 (no bar under 0.3 s, the bar after, gone at the end, a failure said), D55
(grows, Back closes the full field first), D56 (language, Copy copies the code only, the table's
box); flow tests moved to the field's new element (textarea). **Not run**: the phone, the real
sites.
