# Writing promptpipe plugins

A plugin is a folder with a `plugin.json` and its files. The app itself is plugins too (the ones
tagged `runtime`), so everything here is what the app's own code uses. Install yours from a link
(a GitHub folder, a `plugin.json`, a `.zip`), from an AI's answer, or put it in your plugins
folder; the catalogue only lists signed plugins.

> **Put your plugin in the profile.** A plugin that adds to what's sent is a block of a profile,
> so its buttons go there too: on its block's page (`place: "Block"`), or in its own panel on the
> profile page, closed until opened (`place: "Profile"`). The chat's sheet, a reply's sheet and
> Settings (`"Chat"`, `"Reply"`, `"Settings › <section>"`) are for plugins that change the whole
> app, such as Sub-chats. The app doesn't enforce it: it's how people find a profile's things.

## plugin.json

```json
{
  "id": "word-count",
  "name": "Word count",
  "version": "1.0.0",
  "description": "Notes how many words each reply has.",
  "tags": [],
  "pp": 1,
  "min_app": "0.9.0",
  "files": ["main.js", "GUIDE.md"],
  "guide": "GUIDE.md",
  "settings": [
    { "key": "minimum", "type": "number", "label": "Only note replies longer than", "default": 0 }
  ]
}
```

- `tags` say what it is: none (a **block** plugin: it goes into a profile and has a toggle),
  `provider` with `web` or `api`, `theme` (an Iske style only), `passive` (commands only, no block),
  `runtime` (part of the app; `ui` too for the screen).
- `pp` is the version of `PP` it was written for; `min_app` the oldest app it runs in.
- `files` load in order: `.js` runs in its own scope, `.css` joins the screen, anything else is
  content you read with `PP.content_read(id, file)`. A provider's `content_script` files are
  handed to the site's page instead (below).
- `default_place: "message"`: when the profile has no block of your plugin, your `block_text` still
  runs, and its text goes right above the message (the Character card plugin does this, D37).
- `details`: a list of `{ key, name }`, the details your `block_text` gives. A reminder of your block
  (the Reminders plugin) offers a sub-reminder for each.
- `settings` are `Setting_Def`s: `key`, `type` (`toggle`, `choice` with `choices: [{ value,
  label }]`, `number`, `text`, `list`), `label`, `description`, `default`, and `old_keys` when you
  rename one. A block plugin's settings are kept per profile, a provider's per provider.

## main.js

```js
"use strict";
const ID = "word-count";

const reply_after = (reply, context) => {
  const words = reply.split(/\s+/).filter(Boolean).length;
  const minimum = PP.plugin_setting_get(PP.state_get(), context.chat, ID, "minimum");
  if (words > minimum) context.notes.push(`Word count: ${words}`);
  return reply;
};

PP.plugin_set({ hooks: { reply_after } });
```

`PP.plugin_set` takes any of:

- `hooks`: functions the app calls (below);
- `commands`: `[{ id, label, place, key, run(state, data) }]`, listed in Find, help and the keys.
  `place` puts them on a page (see the box at the top): `"Block"` (the block's page: Edit profile ›
  the block; `data` is `{ chat, profile, block }`), `"Profile"` (your plugin's panel on the
  profile page; `data` is `{ chat, profile }`), `"Chat"` (the chat's sheet; `data` is `{ chat }`,
  the chat's id), `"Reply"` (a reply's ⋯ sheet; `data` is `{ turn }`; from Find, the open chat's
  newest reply), `"Settings › <section>"`.
  Run from Find or your plugin's page, a `"Block"` or `"Profile"` command gets the open chat's
  profile (no `block`). A command only a dialog runs (its `command`) takes `place: ""`, so it
  stays out of the menus; so do the taps of your own screen: those are `screen.functions`, not
  commands. A command with `slash: "<word>"` is also in the message box's command list: type
  `/` and the list shows the commands that start with what you typed; tap one, write after the
  word and send. The message is not sent to the AI: `run` gets `{ text, attachments }` (the text
  after the word, D51);
- `screen`: `{ data, functions }` for your own screens (below);
- `functions`: shared with other plugins as `PP.<name>`;
- `events`: `{ event_name: handler }` (`http_received`, `share_received`, `page_changed`,
  `reply_changed`, `job_changed`).

## Hooks

The ones marked *send* run only for plugins whose block is on in the chat's profile, in the
profile's order, each one's output feeding the next.

| Hook | Called with | Returns |
|---|---|---|
| `block_text` *send* | `context`: `chat` (the chat's record, its id is `chat.id`; `null` for a chat not made yet), `profile`, `block` (your block), `message` (your text, a string), `count`, `first` (true for a chat's first message), `depth` (the "at depth N" texts of all blocks), `built` (each block's text and details so far, by block id), `room` (the characters your text may have under the context limit; `Infinity` with no limit), `note(text)` | the block's text, or `{ text, depth, details, depth_used }`: `depth` a list of `{ number, text, name }` that go N messages up from the newest; `details` a list of `{ key, name, text, on }` that a reminder can send at their own time (list their keys in the manifest's `details`); `depth_used` when you placed the depth texts yourself |
| `send_before` *send* | the text, `context` (+ `pick: { i, n }` when set to "only the blocks I pick") | the changed text |
| `reply_after` *send* | the reply (Markdown), `{ chat, notes }` | the reply as shown (push to `notes` to explain) |
| `chat_route` *send* | `null`, `{ chat, message }` | `{ url: "new" \| <site chat>, provider, profile }` or nothing |
| `turn_render` | the turn, `{ chat, turns, index }` | `{ before, after }`: screen parts around it |
| `chat_section_format` | `[]`, `{ chat }` | `[{ plugin, title, text }]`: a folded section of the chat file |
| `chat_section_parse` | the section's text as edited, your data | your new data |
| `chat_send` (api providers) | the text, `context` + `progress({ reply, thinking })` | `{ reply, thinking, model }` |
| `model_list` (api providers) | `state`, `chat` | `{ models, model, options }` |
| `limit_get` | `{}`, `{ chat }` | `{ max }`: the context limit, in characters (the Context limit plugin answers it, D43) |
| `character_get` | `null`, `{ chat }` | `{ name, picture, opening, sent }`: who speaks for the AI side of the chat (a card's character, D35). The screen puts the picture and name before each reply, and the opening as the first message ("not sent yet" while `sent` is false) |
| `persona_get` | `null`, `{ chat }` | `{ name, picture }`: who you are in the chat (a persona, D47). The screen puts the picture and name beside your messages (D50) |
| `app_start` | — | — (once, after the app has loaded) |

## What PP gives you

- **The State**: `PP.state_get()`; never change it in place. Records change through
  `PP.apply_try((state) => PP.record_set(state, { collection, id, fields }), "commit message")`
  (also `record_create`, `record_move`, `record_copy`, `record_delete`), which saves the files
  and commits.
- **Values that apply**: `PP.setting_get(state, key)`, `PP.plugin_setting_get(state, chat, id,
  key)`, `PP.profile_get(state, chat)`, `PP.provider_get(state, chat)`, `PP.model_get(state,
  chat)`.
- **Your data per chat** (a JSON file beside the chat's): `PP.chat_data_get(state, chat_id, id)`,
  and `PP.chat_data_set(state, chat_id, id, data)` inside `PP.apply_try`.
- **Asking the AI on the side**: `await PP.message_send({ message, profile, plain })` sends to a
  fresh, unsaved site chat and gives back `{ reply, thinking }`; `plain` leaves out the profile's
  blocks.
- **Calls** to the app and the platform: `await PP.call_send(name, data)`, e.g. `http_fetch`
  (`url`, `method`, `headers`, `body`, `credential`: the name of a credential the platform adds
  for its hosts; you never see its value; `stream: true` with an `id` sends each line as
  `http_received`), `clipboard_write` (`{ text }`), `picker_open`, `content_export`.
- **The screen**: `PP.toast(text, error)`, `PP.dialog_open({ title, value, ok, choices, command, data })` (its
  command runs with `data` plus `value`, the text typed, and `choice`, the button),
  `PP.sheet_open(group, data)`, `PP.sheet_top_get(state)` (the sheet on top: `{ name, data }`),
  `PP.sheet_close()`, `PP.command_run(id, data)`, `PP.busy_run(name, work)` (the loading bar
  while the promise `work` runs over 0.3 s, and a message if it fails, D54; your screen's taps
  already get this).
- **The chat open now**: `PP.chat_get(state)` (its record, or `null`).
- **Your plugin's page** (Settings › Plugins › your plugin) shows its settings (plugin.json) and
  its commands that have a `place`, so everything it adds is in one place. A block plugin's
  settings are per profile (the chat's profile's values). Installing restarts the app, so a new
  plugin shows at once.
- `PP.id_create()`, `PP.time_get()`, `PP.pause(ms)`, `PP.content_read(id, file)`.

## Providers

A web provider is mostly data: where the site is and how to find its parts.

```json
"tags": ["provider", "web"],
"files": ["site.js"],
"content_script": "site.js",
"provider": {
  "url": "https://chat.example.com/",
  "selectors": {
    "input": ["textarea"], "send": ["button[type=submit]"], "stop": [".stop"],
    "reply": [".answer"], "user": [".question"], "thinking": [".thoughts"],
    "strip": [".citation"], "model": [".model-name"], "chat_links": ["a[href*='/c/']"]
  },
  "model_picker": { "open": [".model-name"], "items": ["[role=option]"] },
  "options": [{ "name": "Search", "selector": "button", "text": "Search" }],
  "accepts": { "types": [], "max": 0 },
  "settle_ms": 2000
}
```

A block plugin that adds to what's sent can also take its part off again with a `sent_unwrap`
hook (text in, text out): adding a site's messages to a chat uses it to show your own text.

Versions of a message (branches): a provider names, as selectors found inside a reply,
`regenerate` (its Regenerate button: Send again uses it), and `version_prev` / `version_next` (its
version arrows: the app sets the site to the version it shows before the next message). A
reply is found by its reference on the page (the id around it), kept with each message.

A provider that takes files names its upload input in `selectors.upload` (and, if the site shows
one while files upload, `selectors.uploading`): the default routine puts the files there before
typing.

`accepts` says which attachments the plugin really sends (MIME patterns like `image/*`, and how
many). Leave `max` at 0 until your `site_send` (or `chat_send`) uploads them: the app then tells
the user at once that this provider can't take attachments, instead of sending without them.

Each selector list is tried in order. The app's own routine (`runtime-site`) types, sends, waits
and reads the reply as Markdown; a content script replaces only what the site needs. It runs in
the site's page and returns stages:

```js
// site.js: runs in the page, never in the app's screen; it can't see credentials.
const error_find = () => {
  const alert = document.querySelector("[role=alert]");
  return alert && alert.textContent.includes("limit") ? { el: alert, text: alert.textContent } : null;
};
const site_send = async (data, provider) => {
  document.querySelector(".popup-close")?.click(); // the site's own quirk
  return PP.defaults.site_send(data, provider); // then the usual way
};
return { error_find, site_send };
```

Stages: `site_send`, `site_read`, `site_model_list`, `site_model_set`, `site_chat_list`,
`error_find` (a refusal or a human check: text, or `{ el, text }`), `report_build` (your own page
report), `site_shown` (the site view shows or hides your page, `{ shown }`, told before it's shown:
close what you opened over the chat), `site_back` (Back in the site view: close a panel of the
site's that's open over the chat and answer `{ closed: true }`, else the site view closes).
`PP.view_shown()` says whether you're being looked at: never open anything over the chat then. `PP.defaults` holds the stages as they were before your script, `PP.stages` as they are
now; `PP.pause(ms)` waits. When a site changes, **Copy page report** (the provider's sheet) gives
whoever fixes the plugin an outline of the page.

An `api` provider has no page: its `chat_send` and `model_list` hooks talk to the service through
`http_fetch` (see the OpenAI-style API plugin).

## Your own screens

The whole screen is drawn by Iske, a short layout language (its reference:
https://github.com/Zieviox/Iske/blob/main/spec/REFERENCE.md). A plugin's screens are Iske too: a
`.layout` file listed in the manifest's `files`, and `screen` in `PP.plugin_set`.

```
# Word stats
## @WS.TOTAL T_hint
## @WS.CHATS L
### @NAME @ws_chat_open
#### @TEXT T
## Back <
```

```js
const screen_data = (state) => {
  const top = PP.sheet_top_get(state);
  if (!top || top.name !== "Word stats") return {};
  return { WS: { TOTAL: `${state.chats.length} chats`, CHATS: state.chats.map((c) => ({ ID: c.id, NAME: c.name, TEXT: c.file })) } };
};
const ws_chat_open = (state, item) => PP.chat_open(item.ID);

PP.plugin_set({
  screen: { data: screen_data, functions: { ws_chat_open } },
  commands: [{ id: "ws", label: "Word stats", place: "Chat", run: () => PP.sheet_open("Word stats") }],
});
```

- Each `# Group` is a screen or a sheet; `PP.sheet_open("Word stats", data)` opens it, and
  `PP.sheet_top_get(state).data` gives that `data` back.
- `screen.data(state)` gives the `@CAPS` data your lines read. Keep it under one name of your
  own (`WS` here), and return `{}` while your sheet isn't open.
- `screen.functions` are the `@lowercase` taps: `(state, item)`, where `item` is the list item
  tapped (its `@CAPS` fields). Give them names no other plugin uses.
- Text boxes and toggles don't write into your data: use a tap that opens a dialog
  (`PP.dialog_open`) and save in its command.
- A group with the name of one of the app's own replaces it. With `-- ad` on its line,
  `# Chat sheet -- ad`, your lines are added to the end of it instead. The last plugin loaded
  wins.
- A `.style` file (other than a theme's `theme.style`) is laid over the screen's style.
- Safe mode loads only the app's own plugins, so only their layouts. If your layout or
  `screen.data` breaks the screen, the app restarts in safe mode and names your plugin.

## Themes

A theme is an Iske style file, `theme.style`, listed in the manifest's `files`. The screen lays it
over its own style (`runtime-screen/screen.style`), so it sets Iske's colour roles: one line per
role, the light colour then the dark one.

```
%primary #3f51c9 #aab6ff
%surface #f6f4ef #15161a
%on-surface #1f2024 #ece9e4
```

The roles: `primary`, `on-primary`, `secondary-container`, `on-secondary-container`, `surface`,
`surface-container-low`, `surface-container`, `surface-container-high`,
`surface-container-highest`, `on-surface`, `on-surface-variant`, `outline`, `outline-variant`,
`error`, `on-error`, `toggle-on`, `toggle-knob`. A role you leave out keeps the screen's colour.
Give the same colour twice for a theme with one look in both modes (Ember, Paper). Text and its
background should reach 4.5:1 (WCAG AA). The system bars take `surface`. With a theme on, its
`primary` is the accent.

## Publishing a catalogue

To offer your plugins as a source others can add: put each plugin in its own folder in a GitHub
repository, copy `scripts/catalogue_build.py` and `scripts/catalogue_sign.py` from
promptpipe-plugins, run `catalogue_sign.py --new-key` once (it writes `catalogue.pub`; keep the
private keys it prints), then `catalogue_build.py` and `catalogue_sign.py` after each change, and
commit `catalogue.json`, `catalogue.json.sig` and `catalogue.pub`. People add the repository in
Plugins › Catalogue › Sources and accept your key once.
