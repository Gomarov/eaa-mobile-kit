# How to test

## Before you start

- **A real phone.** The simulator has no VoiceOver, and an emulator does not feel like a phone in a hand.
- **A test build and a test account.** Never test a payment or a transfer with real money or with somebody else's data.
- **A list of screens.** Write down the journey: *Welcome → Log in → Code → Home*. Include error states, empty states and permission dialogs.
- **Screen recording.** A ten-second video explains a VoiceOver problem better than a page of text.

Write down the app version, the phone and the system version. Without them nobody can repeat your result.

## Order of work

1. **Automatic scan, 10 minutes.** iOS: Accessibility Inspector > Audit. Android: Accessibility Scanner. It gives you a list to confirm, not a result.
2. **Screen reader.** Finish the journey with VoiceOver or TalkBack. First try without looking at the screen: this shows the blockers fast. Then swipe through every element. Checks `SR`.
3. **Largest text.** Do the journey again from the start. Checks `TL`.
4. **Colour and contrast**, in light and dark mode. Checks `VI`.
5. **Touch, keyboard, voice control.** Checks `TG` and `KB`.
6. **Forms, time limits, media, whole app.** Checks `FL`, `TM` and `AP`.

### VoiceOver in one minute

| Action | Gesture |
|---|---|
| Next or previous element | Swipe right or left with one finger |
| Activate | Double-tap |
| Scroll | Swipe with three fingers |
| Go back, close | Draw a "Z" with two fingers |
| Rotor: headings, links, actions | Turn two fingers like a dial, then swipe up or down |

Turn on **Settings > Accessibility > VoiceOver > Caption Panel**. It shows on the screen what VoiceOver says, so your recording works without sound too.

### TalkBack in one minute

| Action | Gesture |
|---|---|
| Next or previous element | Swipe right or left with one finger |
| Activate | Double-tap |
| Scroll | Swipe with two fingers |
| Back | Swipe down, then left |
| Reading controls: headings, links | Swipe up or down with three fingers, then swipe up or down with one |

## Do not trust the scanner

Automatic tools are wrong in both directions.

- **They miss a lot.** A scanner knows that a button has a label. It does not know that the label is wrong, that the reading order is confusing, or that an error was never spoken. Zero findings means very little.
- **They report things that are fine.** Contrast is measured on pixels, so text under a blurred bar, behind a dimmed background or on a photo is often reported by mistake. A small icon can have a large touch area.

Repeat every finding by hand, twice. If you cannot repeat it, do not report it.

## Severity

Ask one question: **can this person finish the journey alone?**

| Severity | Meaning | Example |
|---|---|---|
| Blocker | No | The main button cannot be reached with VoiceOver. At the largest text size "Confirm" is outside the screen and there is no scrolling. |
| Serious | Yes, but with great effort, guessing or help | Errors are not spoken. The reading order on the payment form is mixed up. |
| Moderate | Yes, there is a clear way around the problem | No headings. Decorative images are read out. |
| Minor | Yes, almost without a problem | "Close button, button". |

If everything is a blocker, nobody believes the report. If you are not sure between two levels, do the journey again as the user.

## How to write a finding

1. **One cause, one finding.** Ten icons without a label from the same component are one finding with ten places.
2. **The title says what happens to the person.** Good: *Wrong-code error is not announced.* Weak: *4.1.3 failure.*
3. **Expected and actual, one sentence each.** For a screen reader, quote what it says.
4. **Steps with settings.** *1. Turn on VoiceOver. 2. Open "Code". 3. Enter 000000. 4. Double-tap "Confirm".*
5. **A fix in the language of the project**, if you know it.
6. **A check for CI**, so that the problem does not come back. See [iOS](ci/ios.md) and [Android](ci/android.md).

[templates/findings.csv](templates/findings.csv) has a finished example.
