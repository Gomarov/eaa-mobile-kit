# Checklist: iOS and Android apps

<!-- Generated from checklist.csv by scripts/build_checklist.py. Edit the CSV, not this file. -->

Go through one user journey at a time, screen by screen. [How to test](how-to-test.md) explains the setup and the order.

- **WCAG** is the success criterion in WCAG 2.2 and its level. A dash means that the requirement comes from EN 301 549 only.
- **EN V3** is the clause in EN 301 549 V3.2.1 (2021). **EN V4** is the clause in V4.1.1 (2026). A dash means that this version does not ask for it.
- The checks are written in our own words and are shorter than the standard. Read the clause before you call something a failure.

## Screen reader

### SR-01 · Icons and images that carry meaning have a text alternative. Decorative ones are skipped.

- [ ] **iOS:** VoiceOver: swipe through the whole screen. Listen for "button", "image" or a file name instead of a meaning.
- [ ] **Android:** TalkBack: swipe through the whole screen. Listen for "unlabelled" or a resource name.

WCAG 1.1.1 (A) · EN V3 11.1.1.1.1 · EN V4 11.1.1.1

### SR-02 · Every control says its name, role and state: selected, on, expanded, disabled.

- [ ] **iOS:** VoiceOver: focus each control, change its state and listen again. Check tabs, switches, chips and custom controls.
- [ ] **Android:** TalkBack: the same. Compose: look for missing `role`, `stateDescription` or `selected` semantics.

WCAG 4.1.2 (A) · EN V3 11.4.1.2.1 · EN V4 11.4.1.2

### SR-03 · Headings, lists and groups are exposed, not only drawn.

- [ ] **iOS:** VoiceOver rotor > Headings. Each screen should have at least one useful heading.
- [ ] **Android:** TalkBack reading controls > Headings.

WCAG 1.3.1 (A) · EN V3 11.1.3.1.1 · EN V4 11.1.3.1

### SR-04 · The reading order makes sense.

- [ ] **iOS:** VoiceOver: swipe from the first to the last element. The price should not come after the Pay button.
- [ ] **Android:** TalkBack: the same.

WCAG 1.3.2 (A) · EN V3 11.1.3.2.1 · EN V4 11.1.3.2

### SR-05 · Focus moves into a sheet or dialog, stays there, and goes back when it closes.

- [ ] **iOS:** Open and close each sheet with VoiceOver on. Nothing behind it should be reachable.
- [ ] **Android:** The same with TalkBack. Also close it with the system Back action.

WCAG 2.4.3 (A) · EN V3 11.2.4.3 · EN V4 11.2.4.3

### SR-06 · Errors, loading and results are announced without moving the focus.

- [ ] **iOS:** Enter a wrong code, add to the cart, wait for loading. Something should be spoken.
- [ ] **Android:** The same. Views: live regions. Compose: `liveRegion` semantics.

WCAG 4.1.3 (AA) · EN V3 11.4.1.3.1 · EN V4 11.4.1.3

### SR-07 · Headings and labels say what the thing is.

- [ ] **iOS:** Read only the headings and labels of the screen. "Details" three times in a row is a finding.
- [ ] **Android:** The same.

WCAG 2.4.6 (AA) · EN V3 11.2.4.6 · EN V4 11.2.4.6

### SR-08 · The purpose of a link is clear from its text or its context.

- [ ] **iOS:** Rotor > Links. "Here" and "More" need context.
- [ ] **Android:** Reading controls > Links.

WCAG 2.4.4 (A) · EN V3 11.2.4.4 · EN V4 11.2.4.4

### SR-09 · The language of the app is set, so the voice reads it correctly.

- [ ] **iOS:** Switch the app language. VoiceOver should change the voice.
- [ ] **Android:** The same with TalkBack.

WCAG 3.1.1 (A) · EN V3 11.3.1.1.1 · EN V4 11.3.1.1

## Text and layout

### TL-01 · Text can grow to 200% and nothing is lost.

- [ ] **iOS:** Settings > Accessibility > Display & Text Size > Larger Text, largest size. Look for cut, overlapping or fixed-size text.
- [ ] **Android:** Settings > Display > Font size and Display size, largest. The same check.

WCAG 1.4.4 (AA) · EN V3 11.1.4.4.1 · EN V4 11.1.4.4

### TL-02 · With large text you scroll in one direction only.

- [ ] **iOS:** At the largest text size, look for text that needs sideways scrolling to read a line.
- [ ] **Android:** The same.

WCAG 1.4.10 (AA) · EN V3 11.1.4.10 · EN V4 11.1.4.10

### TL-03 · The app follows system settings: text size, contrast, colour.

- [ ] **iOS:** Turn on Bold Text, Increase Contrast, Dark Mode. Open the app again.
- [ ] **Android:** Turn on Bold text, High contrast text, Dark theme.

WCAG — · EN V3 11.7 · EN V4 11.7

### TL-04 · The app works in portrait and landscape, unless one of them is essential.

- [ ] **iOS:** Turn off the rotation lock and rotate each screen.
- [ ] **Android:** The same.

WCAG 1.3.4 (AA) · EN V3 11.1.3.4 · EN V4 11.1.3.4

### TL-05 · Text is text, not a picture of text.

- [ ] **iOS:** Increase the text size. Banners that do not grow are usually pictures.
- [ ] **Android:** The same.

WCAG 1.4.5 (AA) · EN V3 11.1.4.5.1 · EN V4 11.1.4.5

## Colour and contrast

### VI-01 · Text contrast is at least 4.5:1, large text at least 3:1.

- [ ] **iOS:** Measure with a colour picker on a screenshot, in light and dark mode. Confirm the results of automatic scanners by hand.
- [ ] **Android:** The same.

WCAG 1.4.3 (AA) · EN V3 11.1.4.3 · EN V4 11.1.4.3

### VI-02 · Icons, field borders and selected states have contrast of at least 3:1.

- [ ] **iOS:** Measure the icon against its background.
- [ ] **Android:** The same.

WCAG 1.4.11 (AA) · EN V3 11.1.4.11 · EN V4 11.1.4.11

### VI-03 · Colour is never the only sign.

- [ ] **iOS:** Settings > Accessibility > Display & Text Size > Color Filters > Grayscale. Can you still tell the error, the status, the chart lines apart?
- [ ] **Android:** Settings > Accessibility > Colour correction > Grayscale.

WCAG 1.4.1 (A) · EN V3 11.1.4.1 · EN V4 11.1.4.1

### VI-04 · Instructions do not rely only on shape, position or sound.

- [ ] **iOS:** Look for "tap the round button on the right".
- [ ] **Android:** The same.

WCAG 1.3.3 (A) · EN V3 11.1.3.3 · EN V4 11.1.3.3

## Touch and gestures

### TG-01 · Every swipe path or multi-finger gesture has a simple tap alternative.

- [ ] **iOS:** Pinch, two-finger swipe, drawing a path: find the button that does the same.
- [ ] **Android:** The same.

WCAG 2.5.1 (A) · EN V3 11.2.5.1 · EN V4 11.2.5.1

### TG-02 · Everything you can do by dragging also works without dragging.

- [ ] **iOS:** Reorder a list, move a slider, drag a card: look for a tap alternative.
- [ ] **Android:** The same.

WCAG 2.5.7 (AA) · EN V3 — · EN V4 11.2.5.7

### TG-03 · Touch targets are at least 24 by 24 CSS px, or have enough space around them.

- [ ] **iOS:** Accessibility Inspector shows the frame. Smaller than 24 is not a failure yet: check the spacing exception. Apple recommends 44 pt.
- [ ] **Android:** Layout Inspector or Accessibility Scanner. Google recommends 48 dp.

WCAG 2.5.8 (AA) · EN V3 — · EN V4 11.2.5.8

### TG-04 · An action happens on release, and you can cancel it.

- [ ] **iOS:** Press a button, slide the finger away, release. Nothing should happen.
- [ ] **Android:** The same.

WCAG 2.5.2 (A) · EN V3 11.2.5.2 · EN V4 11.2.5.2

### TG-05 · Shake and tilt actions have a button too, and can be turned off.

- [ ] **iOS:** Look for shake to undo or tilt to scroll.
- [ ] **Android:** The same.

WCAG 2.5.4 (A) · EN V3 11.2.5.4 · EN V4 11.2.5.4

### TG-06 · The visible label is part of the accessible name.

- [ ] **iOS:** Voice Control: say "Tap" and the text you see on the button.
- [ ] **Android:** Voice Access: the same.

WCAG 2.5.3 (A) · EN V3 11.2.5.3.1 · EN V4 11.2.5.3

## Keyboard and switch

### KB-01 · Everything works with a hardware keyboard.

- [ ] **iOS:** Settings > Accessibility: turn on Full Keyboard Access in the keyboard section. Use Tab, arrows and Space to finish the journey.
- [ ] **Android:** Connect a keyboard. Use Tab, arrows and Enter.

WCAG 2.1.1 (A) · EN V3 11.2.1.1.1 · EN V4 11.2.1.1

### KB-02 · The focus never gets stuck.

- [ ] **iOS:** Go into each field, map, player and web view, and leave it with the keyboard.
- [ ] **Android:** The same.

WCAG 2.1.2 (A) · EN V3 11.2.1.2 · EN V4 11.2.1.2

### KB-03 · You can see where the focus is.

- [ ] **iOS:** Move the focus and watch. Check custom buttons.
- [ ] **Android:** The same.

WCAG 2.4.7 (AA) · EN V3 11.2.4.7 · EN V4 11.2.4.7

### KB-04 · The focused element is not fully hidden by a sticky bar.

- [ ] **iOS:** Move the focus down a long form with a pinned button.
- [ ] **Android:** The same.

WCAG 2.4.11 (AA) · EN V3 — · EN V4 11.2.4.11

## Forms and login

### FL-01 · Every field has a label that stays when you type.

- [ ] **iOS:** Type something. If the only label was the placeholder, it is gone.
- [ ] **Android:** The same.

WCAG 3.3.2 (A) · EN V3 11.3.3.2 · EN V4 11.3.3.2

### FL-02 · An error is described in text and says which field is wrong.

- [ ] **iOS:** Submit an empty and a wrong value.
- [ ] **Android:** The same.

WCAG 3.3.1 (A) · EN V3 11.3.3.1.1 · EN V4 11.3.3.1

### FL-03 · If the app knows how to fix the error, it says so.

- [ ] **iOS:** "Wrong date" is weak. "Use a date after today" helps.
- [ ] **Android:** The same.

WCAG 3.3.3 (AA) · EN V3 11.3.3.3 · EN V4 11.3.3.3

### FL-04 · Before a payment, a contract or a deletion you can check, correct or undo.

- [ ] **iOS:** Go to the last step before paying. Is there a summary and a way back?
- [ ] **Android:** The same.

WCAG 3.3.4 (AA) · EN V3 11.3.3.4 · EN V4 11.3.3.4

### FL-05 · Login does not depend on memory or a puzzle: password managers and paste work.

- [ ] **iOS:** Paste a code and a password. Try AutoFill. Look for a captcha without an alternative.
- [ ] **Android:** The same with Autofill.

WCAG 3.3.8 (AA) · EN V3 — · EN V4 11.3.3.8

### FL-06 · You do not enter the same data twice in one process.

- [ ] **iOS:** Look for a second request for the address or phone number.
- [ ] **Android:** The same.

WCAG 3.3.7 (A) · EN V3 — · EN V4 11.3.3.7

### FL-07 · Fields for personal data say what they are for, so AutoFill works.

- [ ] **iOS:** Check `textContentType` on name, email, phone, address and code.
- [ ] **Android:** Check `autofillHints` or the Compose content type.

WCAG 1.3.5 (AA) · EN V3 11.1.3.5.1 · EN V4 11.1.3.5

### FL-08 · Focus or typing does not cause a surprise: no new screen, no sent form.

- [ ] **iOS:** Move through the form and change values without pressing a button.
- [ ] **Android:** The same.

WCAG 3.2.1, 3.2.2 (A) · EN V3 11.3.2.1, 11.3.2.2 · EN V4 11.3.2.1, 11.3.2.2

## Time and media

### TM-01 · You can turn off, change or extend a time limit.

- [ ] **iOS:** Wait for the session timeout and the code timer. Is there a warning?
- [ ] **Android:** The same.

WCAG 2.2.1 (A) · EN V3 11.2.2.1 · EN V4 11.2.2.1

### TM-02 · Carousels and other moving content can be paused.

- [ ] **iOS:** Look for banners that move by themselves for more than 5 seconds.
- [ ] **Android:** The same.

WCAG 2.2.2 (A) · EN V3 11.2.2.2 · EN V4 11.2.2.2

### TM-03 · Nothing flashes more than three times a second.

- [ ] **iOS:** Watch animations and videos.
- [ ] **Android:** The same.

WCAG 2.3.1 (A) · EN V3 11.2.3.1 · EN V4 11.2.3.1

### TM-04 · Videos with speech have captions.

- [ ] **iOS:** Play each video with the sound off.
- [ ] **Android:** The same.

WCAG 1.2.2 (A) · EN V3 11.1.2.2 · EN V4 11.1.2.2

### TM-05 · Important things that are only shown in a video are also described.

- [ ] **iOS:** Play each video with the screen covered.
- [ ] **Android:** The same.

WCAG 1.2.3, 1.2.5 (A, AA) · EN V3 11.1.2.3.1, 11.1.2.5 · EN V4 11.1.2.3, 11.1.2.5

### TM-06 · Sound that starts by itself for more than 3 seconds can be stopped.

- [ ] **iOS:** Open the app with VoiceOver on. Can you hear it over the sound?
- [ ] **Android:** The same with TalkBack.

WCAG 1.4.2 (A) · EN V3 11.1.4.2 · EN V4 11.1.4.2

## Whole app

### AP-01 · The app does not switch off accessibility features of the system.

- [ ] **iOS:** Go through the journey with VoiceOver, Larger Text and Switch Control. They should keep working on every screen.
- [ ] **Android:** The same with TalkBack, font size and Switch Access.

WCAG — · EN V3 11.6.2 · EN V4 11.6.2

### AP-02 · If you log in with a face or a finger, there is another way too.

- [ ] **iOS:** Turn off Face ID for the app and log in.
- [ ] **Android:** The same with fingerprint.

WCAG — · EN V3 5.3 · EN V4 5.3

### AP-03 · Every screen has a title that says where you are.

- [ ] **iOS:** VoiceOver should read a title after each navigation.
- [ ] **Android:** TalkBack should read the pane or activity title.

WCAG — · EN V3 — · EN V4 11.2.4.2

### AP-04 · The same function has the same name and icon everywhere.

- [ ] **iOS:** Compare the search, favourite and cart buttons on different screens.
- [ ] **Android:** The same.

WCAG — · EN V3 — · EN V4 11.3.2.4
