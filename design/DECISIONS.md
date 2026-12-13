# Decisions

The one list of what Gtex agreed about how promptpipe looks and behaves. A decision counts only
when it is here. The wireframe, `ux/SPEC.md`, Iske's SPEC Part A, BUGS.md and the project notes
are background: where they differ from this list, this list wins.

Rules (Gtex 2026-12-11):

1. **Newest wins.** The list started from the app as it was on main on 2026-12-11 (0.9.0-alpha2),
   not from older notes ("the newest decisions override some of the old... I don't want it broken
   by blindly following an outdated decision"). An older decision is never put back on its own.
2. **Every decision has a check** in promptpipe-plugins `test/` (its number, like "D11", in the
   test's name; most are in `test_decisions.js`), run with `npm test`. The checks draw the screen at 412 x 915 dp, UI scale 70,
   and measure it.
3. **Red means stop.** A change that turns a check red undoes a decision. The change stops and
   Gtex is asked; the check is never edited to pass.
4. **Only Gtex's words change a decision.** A new line with his words replaces the old one
   (like D31 replacing D5 while a reply is written), and only then does its check change.
5. **Iske updates go through the same checks.** A new Iske pin (`scripts/iske_update.py`) moves
   only when the checks pass.

States: **rest** = a chat with saved replies, **writing** = a reply on its way, **queued**,
**failed**, **picking** = chats and folders picked in the drawer, **light** and **dark**.

## Chat

| # | Decision | Since, in whose words | States |
|---|---|---|---|
| D1 | Header: ☰, the chat's name (opens the Chat sheet), the provider's name, 🔍 Find, ? Help | wireframe 2026-11-07 | all |
| D2 | The provider's name in the header shows the model only, with the page's status dot | Gtex 2026-12-09 (decision card) | all |
| D3 | Your message: a bubble on the right, no tail; Copy and Edit always under it | wireframe; Gtex 2026-12-09 kept the polish | rest, writing |
| D4 | A reply: "Provider · model" above it, then plain Markdown, no bubble | wireframe; back 2026-12-09 | rest, writing |
| D5 | Thinking: one closed folding block "Thought for N s" above the reply's text | UC1.3, 2026-11-24 | rest |
| D6 | Under a reply: ⋯, the version arrows ◂ n/m ▸ when there are versions, the time; the quick actions Copy, Quote, Send again, Open the site, More open on the newest reply (Appearance › Quick actions) | 2026-12-09 | rest, writing |
| D7 | A reply's tags as chips, then Add tag | UC20 | rest, writing |
| D8 | Your long message folds after 8 lines or 600 characters, with Show more | ux/SPEC.md, 2026-11-22 | rest |
| D9 | The message bar: one line (Quick edit, the box, ⤢, Send), 16 dp above the bottom, outside the chat's scroll; Send is round and filled | 2026-12-09 (rw19 bar) | all |
| D10 | Send becomes Stop while a reply comes and the box is empty | UC2 | writing |
| D11 | A reply is one reply from the tap of Send to the end: one record, every part from the same data read the same way (the page's text as Markdown, the model the page shows, the message's blocks, the tags); every part is there from the first moment (the label, the footer, the quick actions, the tags, Add tag); whatever has nothing yet shows it's loading; every action works while it's written (Send again, More, Add tag, Check); only the version arrows wait for the saved reply; nothing moves or changes when it's saved | Gtex 2026-12-11: "It still feels like 2 different screens swapping rather than one system that can load"; 2026-12-12: "yes I want the options because I don't always want to regen just to retrieve a reply that didn't come through", "The reply is clearly using 2 screens. The text is completely off between the loading and final" | writing, rest |
| D12 | Thinking shows as soon as it comes ("Thinking · N s") and stays once the reply is saved | Gtex 2026-12-11: "Thinking block is nowhere to be seen" | writing, rest |
| D13 | A new version (Edit, Send again) shows in place of the one it replaces, with its version number, from the moment it's sent | follows D11 | writing |
| D14 | A message sent while a reply comes waits under the chat, with Send now and Remove | UC2 | queued |
| D15 | A failed send says why, with Retry, Edit and Dismiss | UC4 | failed |
| D31 | Thinking is open while it thinks and folds once the reply is being written; opened or closed by a tap, it stays so (replaces D5's "closed" while writing). This is how it worked on 2026-11-24 (df2c754: open = your tap, else "thinking and no reply yet"), lost when the screen moved to Iske | Gtex 2026-12-11: "Thinking open is a yes, but find the code ... of when it worked and how" | writing, rest |
| D32 | Over a chat's first waiting message: how many wait, why they hold, and Pause or Resume (lost with the move to Iske, e15a9c5, 2026-11-29; the queue itself could still pause) | UC2; Gtex 2026-11-23: "I also need a pause queue button" | queued |
| D33 | Your message and its reply are one item, so a new reply counts once ("1 new"); 16 dp between them, as between turns | Gtex 2026-12-11: "new replies count both the user message and the reply instead of only one of them" | rest, writing |

## Chats drawer

| # | Decision | Since, in whose words | States |
|---|---|---|---|
| D16 | The drawer is full screen | Gtex 2026-11-26; 2026-12-09: at 360 dp it "looks like trash" | all |
| D17 | Its header: Chats, ? Help, ✕ | wireframe; ✓ gone with D21 (2026-12-11) | rest |
| D18 | Chats have no icons; a second line only when the chat has tags (the tags); the time at the end | Gtex 2026-12-07 | rest |
| D19 | The open chat is marked | 2026-12-07 | rest |
| D20 | A folder: › on the left, the folder icon, its plain name, its chat count (its ✎ only while it's picked: D30) | 2026-12-07; ✎ back 2026-12-09, picked only since D30 | rest |
| D21 | Hold a chat and move to drag it; let go without moving to start picking with it | Gtex 2026-12-11: "Rearranging starts on hold" | rest, picking |
| D22 | While picking, a bar in New chat's place: ✕, N picked, Pin, Move, Delete; dragging a picked chat moves all picked | 2026-12-11 | picking |
| D30 | Folders take a hold like chats (it picks the folder; a hold again unpicks it, a tap still opens it). A picked chat or folder shows ✎ (on a chat, in place of its time): a chat's opens it with its Chat sheet, a folder's its menu (Rename, New chat here, Delete folder). Editing ends picking unless several are picked. Pin, Move and Delete act on the picked chats, off when none is picked | Gtex 2026-12-11: "maybe for both the folder and chat, it would be the edit icon but only shows when selected (cancel select mode on edit unless multiple items are selected)" | picking |

## Pages and sheets

| # | Decision | Since, in whose words | States |
|---|---|---|---|
| D23 | Settings shows your persona at the top ("You are: ‹persona›", D47; it took the place of the Your name field), then Profiles, Plugins, Library, Provider; the rest is under a closed Advanced | Gtex 2026-12-11; 2026-12-12: "We should have a field for the name of the user. Try it on top of settings (editable) for now"; 18:50: "Say, instead of just the name / Can we have a section in the library called personas?" | rest |
| D24 | Appearance (not Look); UI scale 70 and text 14 by default | Gtex 2026-12-11 | rest |
| D25 | Text fields are M3 filled fields | Gtex 2026-12-09 kept the polish | rest |
| D26 | Every touch target is at least 48 dp, at any UI scale | M3 and Android; Iske ef34008, 2026-12-11 | all |
| D27 | The provider menu starts with Open the site page | Gtex 2026-12-11 | rest |
| D28 | Block lists reorder as a mode: Reorder, then Done | 2026-12-09 | rest |
| D29 | Plugins: Make a plugin with AI on top | Gtex 2026-12-11 | rest |

## Character cards, reminders and the context limit

The source of the card decisions is Herald's list (`/mnt/project-files/promptpipe/cards/card-decisions-and-gaps.md`): the 11-07 UX SPEC, the 11-28 cut, the 12-11 display decisions. Gtex changed them on 2026-12-12; this list has the newest.

| # | Decision | Since, in whose words | States |
|---|---|---|---|
| D34 | Settings › Library has sections that open and close: Prompts, Characters, Lorebooks. A plugin can add a section. Each section has New, Import and Export. Each card has Edit, Duplicate and Delete | Gtex 2026-12-11: "rename prompts library to "library" and have prompts, characters, lorebooks... Etc as collapsible scrollable sections inside it"; "Need an edit and clone option on cards, and create new/add/import/export on the lists" | rest |
| D35 | The card's picture shows like a person in a chat: the character's opening and each of its replies start with its picture and name, then the provider and model. The picture also shows in the Characters list, the import preview, the card page, the card in Quick edit, and the chat bar. No picture: the first letter of the name | Gtex 2026-12-11: "Yes to character icons", B "(chat bar shows the avatar)"; 2026-12-12: "The character icons should be like a chatter / Not randomly placed", "I didn't say "nowhere else"" | rest |
| D36 | A chat has its own card. Quick edit shows it below the profile's blocks: picture, name, Edit, Replace, and a toggle for each field and for the lorebook | Gtex 2026-12-11: "cards need their own section then, rather than being a part of the profile. (With an edit and/or replace button)"; 2026-12-12: "Yeah I meant your pick. The profile blocks." | rest |
| D37 | The profile's Card block sets where the card goes. When the profile has no Card block, the card goes right above your message | Gtex 2026-12-12: "Make the card right above the user message by default" | rest |
| D38 | A toggle of a card follows the card until you change it in a chat. Then that chat keeps its own value for that toggle | Gtex 2026-12-12: "Toggles always belong to the chat when edited (per toggle)" | rest |
| D39 | A new chat with a card shows the opening on the AI side, as the character's first message, before you send. It looks "not sent yet" until your first message goes. It goes with the rest of the message then | 11-07 UX SPEC; Gtex 2026-12-12: "First message should be "sketched" from the Ai side, and only sent with the stack when the user sends their own message", "needs to look like "not sent yet" until sent" | rest, writing |
| D40 | The card page: big picture and name, Add to this profile, Start a new chat with it (you pick an opening), each field with its words and toggle, the lorebook, the words per message, Export as PNG, JSON V2 or JSON V3, Duplicate, Delete | 11-07 UX SPEC ("Card page") | rest |
| D41 | Import a card from PNG, JSON or a link. A preview comes first: picture, name, format, fields found, lorebook entries, greetings, fields kept as they are, words, a warning above 1,500 words. A name that exists keeps both | 11-07 UX SPEC ("Import"); 11-28 cut | rest |
| D42 | Reminders is a plugin. A reminder is a block that sends its own text, or the text of another block, every N messages or at depth N. A reminder of a block with details (the card's fields and lorebook) has a sub-reminder for each detail. System prompts send every message, first only, or off | Gtex 2026-12-12: "Split the reminders thing if it's not its own addon and yes apply it to the chacarter cards on the stack (you can have sub-reminders for details. Make the reminders plugin support it)" | rest |
| D43 | Context limit is a plugin: the largest message, for the profile, also in Quick edit above "Add to your message". Each block gets the room the others leave. Nothing of a card is cut. Sent with tells how much was made shorter or is over; ⊕ shows a dot; the Quick edit line shows the numbers | Gtex 2026-12-12: "we already have plugins for context limit (or maybe split the memory ones to it) and just route through that"; "We need a context limit setting at the bottom of quick edit too (before the add files)"; "And no dropping"; "we need some indicator of how much is dropped because of the context limit (and where to find the context limit setting)" | rest |
| D44 | Card sites open in PP's site view, with "Import to PP" on a card page, then the preview. The card sites are their own plugin, Card sites (`card-sites`), which needs the Character card plugin; the page reads the card. Only the page reads Chub's card: the app does not try again with Chub's Origin and Referer. The sites are lines in the Library's Card sites section, not a page of their own | Gtex 2026-12-11 (Herald's note: "v1 = site version"); Gtex 2026-12-12, his update (card-sites 1.1.0, cards 2.1.0); Gtex 2026-12-12 13:06, decision card "Only the page reads"; Gtex 2026-12-12 14:01: "sites should be on the same page, not new one" | rest |
| D45 | When the card plugin is not there, the Characters section stays in the Library. It says the plugin is not installed and has a Get button | 11-07 UX SPEC | rest |
| D46 | The site view's ⋮ menu has Copy page report, Save page code and Close. Save page code saves the page's own HTML as a file in the app folder's export/pages (a file, not the clipboard: a page is often bigger than a phone's clipboard takes; Spec Ops' reading). Close is two lines: Close this page (for a page with no ✕ on its tab) and Close the site view (back to the chat); these two are Spec Ops' reading of "close it". The page report and page code work on card site pages too | Gtex 2026-12-12 14:39: "Gimme a "copy page report" option in the browser burger plz / Also give me the ability to close it"; 17:08: "Also for the page report / How about you give a page code option?" | rest |
| D47 | Personas: the Library has a Personas section (New, Import, Export, and a page for each persona: name, pronouns, description, picture; Use in each chat, Use in this chat, Duplicate, Delete). Your persona is on top of Settings as "You are: ‹persona›"; a tap picks it. A card's {{user}} becomes the persona's name (no persona: the name set before, else "User"). Personas are part of the Character card plugin (Spec Ops' reading: they go with the card and {{user}}) | Gtex 2026-12-12 18:50: "Say, instead of just the name / Can we have a section in the library called personas? / This would have the player make and choose their own personas"; 18:56: "And the rest of the stuff above" (Spec Ops' proposal: Library › Personas, "You are" in place of Your name) | rest |
| D48 | A chat's persona is a panel in Quick edit, above the card's panel: picture, name, Edit, Replace. A chat uses your persona from Settings until you pick another for it. The persona's text goes right above the card's text, with no block of its own: "[The user is ‹name› (‹pronouns›)]" and its description | Gtex 2026-12-12 18:55: "Yes but have another panel above the card for persona instead of a block" | rest |
| D49 | Bring personas in from a SillyTavern personas file (its Persona Management backup), with the persona pictures picked with it (matched by file name), or from an AI's reply (D51). A preview comes first: picture, name, pronouns, description; a name that exists keeps both. A persona's picture comes from a picture file. Export writes the same SillyTavern file and a PNG picture for each persona | Gtex 2026-12-12 18:56: "For now 1 + import support" (1: you give a picture) | rest |
| D50 | Your messages start with your persona's picture and name, as replies start with the character's (D35). No persona: "You", with no picture | Gtex 2026-12-12 18:56: "And the rest of the stuff above" (Spec Ops' proposal: "Your messages show the persona's picture and name, as replies show the character's") | rest |
| D51 | Typing "/" in the message box lists the commands that plugins offer there: /character, /persona, /plugin ("Make a … with AI"). A tap puts the command's word in the box; Send runs it with the words after it and the pictures attached. The request goes to the open chat's provider in a new chat, as typed (the profile off). A reply that holds a card, a persona or a plugin gets a line under it: "Add … to Characters", "Add … to Personas", "Install the plugin …". The first picture attached becomes the card's or the persona's picture | Gtex 2026-12-12 18:50: "could use a command list support where the user can make things with Ai there like plugins,characters, and personas"; 18:55: "Yes" (to Spec Ops' reading: the reply becomes the plugin, card or persona after a preview); 18:56: "For now 1 + import support"; "Also command list if it's not big" | rest |
| D52 | Every reply's ⋮ menu (its Message page) has "Install as a plugin", "Add to Characters" and "Add to Personas". A tap reads that reply: the plugin installs, or the card's or the persona's preview opens. When the reply holds none, a message says why (no JSON, JSON that cannot be read, not a card, no plugin.json, no file names). From Find they act on the open chat's newest reply. Code blocks on the sites come in as code blocks, so a reply's JSON and files can be read | Gtex 2026-12-13 07:42: "For the "make with Ai" there is nothing that takes back and installs what was made"; 07:43: "Can we have the options always there in message options? A "detect made with Ai" or something option?"; 07:47: "They all look good" (to Spec Ops' proposal) | rest |
| D53 | Your own copy of a plugin runs before an update, so Update does not write the update under it with no word. Update all and a plugin's Update name the plugins with your own copy and ask "Replace your copy?"; yes removes your copy and installs the update | Gtex 2026-12-13 07:42: "Clicking update updated all addons except qwen, it keeps showing it as an update and doing nothing"; 07:47: "They all look good" (to Spec Ops' proposal: Update asks to replace your own copy) | rest |
| D54 | When a tap's work runs over 0.3 s, an M3 linear progress bar (indeterminate) runs across the top of the page or pop-up on top, until the work ends. After 2 minutes the bar goes and a message says the work still runs. A tap that fails says so in a message | Gtex 2026-12-13 07:42: "There is no loading indication across various things in the Ui or any hint of "in progress""; 07:47: "They all look good" (to Spec Ops' proposal: one rule for the whole app, a thin M3 progress bar after 0.3 s) | rest |
| D55 | A text field grows with its text up to 8 lines, then scrolls (M3 multi-line filled field). Its ⤢ shows it full screen; Back closes that first | Gtex 2026-12-13 07:43: "Why are the default text fields not expandable?"; 07:47: "They all look good" (to Spec Ops' proposal: every text field grows, up to about 8 lines, and ⤢ opens it full screen) | rest |
| D56 | In a reply, a code block shows its language and a Copy button (Copy copies the code only), in monospace that scrolls across. A table has the M3 data table look in a box that scrolls across. Quotes, rules, task lists and strikethrough have their look | Gtex 2026-12-13 07:47: "Can we have code blocks, tables and stuff support in Iske?" | rest |

## Parked: agreed, not built yet

- **Card mips** (Gtex 2026-12-12): "Each installed card gets auto mips and those get used. (Should be sectioned like memory. Not summarize the whole thing but start from the bottom) Tho the mips can wait for a next update". The lorebook share of the context limit (off by default, a percentage of the whole message) comes with them: "by default disabled and is a percentage of the whole message unless used".
- **Lorebook shrinking by priority** (Gtex 2026-12-12): "Shrinking for lorebooks should be a different structure from memory. It should be based on what's low and high priority (high priority needs to be preserved as much as possible)"; "We will need to discuss them later when we get to it".
- **Context limit per provider** (Gtex 2026-12-12): "Later it should have defaults per provider plugin (and should be noted to auto add preset in the plugin guide)".
- **Turn into system prompts** (11-07 card page): proposed to drop on 2026-12-12, because reminders do this job. Gtex did not answer. Not built.

## Parked before

None now: D30 to D33, parked on 2026-12-11, were built the same day (Gtex: "Do the parked").

Dropped by Gtex 2026-12-11: a move handle on every chat ("No need for move handles") and a ✓ to
start picking ("No need for a separate start picking").

Still open: Back items at the bottom of pages such as Settings, a profile or a plugin (playground
layouts, 2026-11-30; none since 2026-12-07); a queued message saying it "goes out after the reply
above" (BUGS.md §10, 2026-11-13; today Send now and Remove, no words).
