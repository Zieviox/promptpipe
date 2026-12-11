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
| D11 | A reply is one reply from the tap of Send to the end: every part is there from the first moment (the label, the footer, the quick actions, the tags, Add tag), whatever has nothing yet shows it's loading, actions that need the saved reply are shown disabled, and nothing moves when it's saved | Gtex 2026-12-11: "It still feels like 2 different screens swapping rather than one system that can load" | writing, rest |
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
| D23 | Settings shows Profiles, Plugins, Prompt Library, Provider; the rest under a closed Advanced | Gtex 2026-12-11 | rest |
| D24 | Appearance (not Look); UI scale 70 and text 14 by default | Gtex 2026-12-11 | rest |
| D25 | Text fields are M3 filled fields | Gtex 2026-12-09 kept the polish | rest |
| D26 | Every touch target is at least 48 dp, at any UI scale | M3 and Android; Iske ef34008, 2026-12-11 | all |
| D27 | The provider menu starts with Open the site page | Gtex 2026-12-11 | rest |
| D28 | Block lists reorder as a mode: Reorder, then Done | 2026-12-09 | rest |
| D29 | Plugins: Make a plugin with AI on top | Gtex 2026-12-11 | rest |

## Parked: agreed, not built yet

None now: D30 to D33, parked on 2026-12-11, were built the same day (Gtex: "Do the parked").

Dropped by Gtex 2026-12-11: a move handle on every chat ("No need for move handles") and a ✓ to
start picking ("No need for a separate start picking").

Still open: Back items at the bottom of pages such as Settings, a profile or a plugin (playground
layouts, 2026-11-30; none since 2026-12-07); a queued message saying it "goes out after the reply
above" (BUGS.md §10, 2026-11-13; today Send now and Remove, no words).
