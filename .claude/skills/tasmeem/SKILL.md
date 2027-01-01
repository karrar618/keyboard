---
name: tasmeem
description: Turns generic, AI-looking mobile app and web UI into clean professional design, or builds it that way from the start, using six rules - solid color system, 8-point grid, typographic hierarchy, surface hierarchy, negative space, component consistency. Use whenever the user asks to design, build, restyle, clean up or review an app screen, website, landing page, dashboard or component, or says it looks bad, cheap, crowded, messy or "made by AI", even if they never name a rule. Works on HTML/CSS, Tailwind, React, React Native, Flutter, SwiftUI, and on screenshots. Also use for Arabic requests such as صمملي تطبيق, صمم موقع, خلي التصميم احترافي, خليه احترافي, رتب التصميم, حسن الواجهة, التصميم مش حلو, زبط التصميم, or تصميم.
---

# Tasmeem | تصميم

"Make it look professional" gives an AI nothing to act on, so it adds more: another gradient, another glow, another badge. Professional UI mostly comes from deciding what matters on the screen and making everything else quieter. These six steps turn that into concrete decisions.

Reply in the user's language and dialect. Keep the English rule names, since people search for them.

## Before you change anything

1. **Pick the mode.**
   - *Fix*: there is existing UI. Read all of its styles first, including theme files and shared components.
   - *Build*: there is nothing yet. Settle steps 1 to 6 as tokens, then write the screen from them.
   - *Review*: the user wants an opinion, or sent only a screenshot. Report the problems by step, each with a specific fix. Don't edit code they didn't ask you to edit.
2. **Name the screen's one job** in a sentence: "See my balance and add an expense." Every later choice about size, color and removal depends on it. Work it out from the product; ask only if you truly can't tell.
3. **Respect what exists.** Keep the framework, the working behavior, the real content and the brand color. If the project has tokens or a component library, correct those rather than adding a second system beside them.
4. **Run the checker** if you can run Python and there is code: `python3 scripts/check.py PATH` (the path is relative to this skill's folder). It lists gradients, off-grid spacing, extra text sizes, heavy shadows, mixed corners and emoji icons, with line numbers.

## The six steps

Work in this order. Color comes first because noise hides every other problem, and components come last because they lock in the decisions made before them.

### 1. Solid Color System | بدل التدرجات العشوائية

Random gradients give every element the same loudness, so nothing leads.

- Replace decorative gradients (backgrounds, cards, buttons, text) with solid colors.
- Define colors by role, and use only the roles in components:

| Role | Use |
|---|---|
| `bg` | the page, a quiet neutral |
| `surface` | cards and sheets, one step away from `bg` |
| `subtle` | icon tiles, inactive bars, chips |
| `ink` | main text, and at most one strong dark block |
| `muted` | secondary text |
| `accent` | the main action and the one thing to notice |

- Use one accent. If it appears in more than about three places on a screen, it has stopped meaning anything.
- When fixing, keep the app's own main color as the accent, even if it is purple, and use it solid. When building with no brand, choose one that suits the product and its audience, and avoid the default purple-to-pink or indigo look. Don't reuse the same palette for every project.
- Red, green and amber are for status only: error, success, warning.
- Text contrast is at least 4.5:1, or 3:1 for text of 24px and up.
- A gradient may stay only when it carries information (a heat map) or keeps text readable over a photo.

### 2. 8-Point Grid System | ترتيب المسافات

Spacing of 7, 13 and 19 looks accidental even to people who can't say why.

- Take padding, margins and gaps from: 4, 8, 12, 16, 24, 32, 48, 64. Fixed heights are multiples of 4. Use 8 as the normal step, and 4 and 12 only inside small components.
- Use one side margin for the whole screen (16 on phones, 24 or more on larger screens), and line every block up to it.
- Spacing shows grouping: the gap inside a group is smaller than the gap between groups. A good start is 8 inside, 16 between cards, 24 to 32 between sections.
- Items in a row share the same width, height and gap.
- Touch targets are at least 44 by 44.

### 3. Typographic Hierarchy | العين تعرف وين تطلع أول

When everything is 18px bold, all the text competes and the eye has nowhere to start.

- Choose the single most important text on the screen, usually a number or a title, and make it clearly the largest: about 2 to 3 times the body size.
- Use four or five sizes in total. For a phone: 40 key number, 28 screen title, 16 body and section titles, 14 secondary, 12 captions. Nothing below 12. When a key number leads the screen, drop the title to about 20 so they don't compete.
- Rank with size first, then weight, then color. Two or three weights are enough. Labels are smaller and `muted`, while their values are larger and `ink`.
- Use one font family, or two at most with separate jobs.
- Align text to the reading edge. Center only short, isolated moments such as an empty state.

### 4. Surface Hierarchy | عمق بدون مبالغة

Large, dark or colored shadows make everything float, so nothing has a place.

- Build depth from surface color first: `bg`, then `surface`, then `subtle` inside it. Often that is enough without any shadow.
- If a card needs help, use one soft neutral shadow, such as `0 4px 14px rgb(0 0 0 / 0.06)`, or a 1px border. Not both.
- Keep a stronger shadow only for things that really sit above the page: menu, dialog, sheet.
- Remove glows, colored shadows, glass blur used as decoration, and cards inside cards.
- In dark mode, higher surfaces get lighter; shadows barely show there.

### 5. Negative Space | خلّي التصميم يتنفّس

Empty space isn't a hole to fill. It is what makes the important thing look important.

- Test each element against the screen's one job. If removing it loses nothing, remove it: decorative badges ("New", "Powered by AI"), hype lines, and stat tiles that tell the user nothing.
- Say each thing once. Merge duplicated labels, greetings and calls to action, and leave one primary action per screen.
- Prefer useful content to promotion. "You spent 12% less than last month" earns its space only if the app really has that data. Check the data for useful fields the screen never shows, such as an amount or a date.
- Give the most important block the most room around it.
- **Decoration is yours to remove; features are not.** If an ad, link or function looks unnecessary, make it quieter or move it, and tell the user. Never delete behavior silently. If a button's label hides what it does, rename it to the action and say so.

### 6. Component Consistency | نوحّد الأزرار والأيقونات والزوايا

Users read a difference in shape as a difference in meaning.

- **Buttons:** one primary (solid accent), one secondary (`subtle` or outline), one text style. Same height and corners everywhere.
- **Icons:** one icon set, one style and stroke, one or two sizes. Replace emoji used as icons; emoji written by users stay.
- **Corners:** a small scale, for example 8 small, 12 inner, 16 cards, plus full round for avatars and pills. An inner corner is never larger than the one around it.
- **Repeated items:** one shared component for each kind of row, card and field, not a copy with small differences.
- **States:** hover, pressed, visible keyboard focus and disabled for whatever can be used; loading, empty and error wherever data loads.

## Mobile and web

The six steps are the same on both; the sizes and layout are not. Work out the platform from the code or the request ("تطبيق" usually means a phone app, "موقع" a website). If it is a website, design the phone and desktop widths together, since most visitors arrive on a phone.

| | Mobile app | Website or web app |
|---|---|---|
| Side margin | 16 | 16 on phones, 24 on tablets, 32 or more on desktop |
| Content width | full width | centered, about 1200 at most; reading text about 65 characters per line |
| Largest text | 40 key number, or 28 title | landing page title 48 to 64 on desktop, 32 to 40 on phones; dashboards stay near 32 |
| Space between sections | 24 to 32 | landing pages 64 to 96 on desktop, 48 on phones; dashboards 24 to 32 |
| Navigation | bottom tab bar, 3 to 5 items with labels | top bar for sites, side bar for dashboards; a menu button on phones |
| Main action | within thumb reach, near the bottom | visible without scrolling |
| Feedback | pressed state; nothing depends on hover | hover and visible keyboard focus |

**Mobile apps**
- Keep content clear of the notch and the home bar (`SafeArea`, `safeAreaInset`, `env(safe-area-inset-bottom)`), and keep the main button visible when the keyboard is open.
- Follow the platform's habits for back, sheets and switches. In React Native, Flutter and SwiftUI, put the tokens in the app's theme, not in each screen.
- Let text grow with the user's font-size setting without being cut.

**Websites**
- Don't stretch a phone layout across a desktop. Use the width: two or three columns, or a main column with a side column. Columns stack in order of importance on small screens.
- Check 390, 768 and 1280 wide. Nothing should scroll sideways.
- Avoid the stock AI landing page: centered title over a glow, three identical icon cards, a row of invented stats. Let the real product, photo or content lead, and vary section layouts according to what they say.
- Keep input text at 16 or more, or iPhones zoom the page. Use real `button`, `a` and heading tags.

Add navigation only for screens that exist or that the user asked for.

## Arabic and right-to-left

Apply this whenever the interface is Arabic. It is where AI designs most often break.

- Set `lang="ar" dir="rtl"` on the root, and use logical properties (`margin-inline-start`, `text-align: start`) instead of left and right.
- Choose a font with real Arabic letters, such as Cairo, IBM Plex Sans Arabic, Tajawal or Almarai. Line height is 1.5 to 1.7 for body text and about 1.3 for titles, so dots and marks aren't cut.
- Never add letter-spacing to Arabic; it breaks the joined letters.
- Mirror arrows and back icons. Don't mirror clocks, checkmarks, logos or media controls.
- Wrap prices, phone numbers and codes in `<bdi>` or `dir="ltr"` so signs stay on the correct side.
- Write natural Arabic in the user's dialect, not translated marketing phrases.

## Honest content

Don't invent ratings, user counts, testimonials or "98% secure" figures to fill a layout. Use the user's real content. If their screen already has a figure with no data behind it, take it out and list it, so they can bring it back if it is real. If a new screen needs sample data, keep it plausible and say that it is sample data.

## Check before you finish

1. Run `scripts/check.py` again. Fix each finding or have a reason to keep it. A clean result means the values are consistent, not that the design is good, so continue with the next two.
2. Look at the result if you have a browser or screenshot tool, at 390px wide, and also at 768 and 1280 for web. Look for cut text, sideways scrolling, broken alignment and uneven gaps. If you can't look, say so.
3. Squint test: blur the screen in your mind. One thing should stand out, and it should be the screen's one job.

## What to tell the user

Keep it short: the screen's one job, then one line for each step that changed something (what it was, what it is now; for a new design, what you chose). List separately anything you removed or moved, and anything you couldn't check. Skip steps that changed nothing.
