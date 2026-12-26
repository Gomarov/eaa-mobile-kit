# Accessibility report: [App name], [iOS / Android]

| | |
|---|---|
| **App version** | [x.y.z (build)] |
| **Devices** | [iPhone 17, iOS 26.4] |
| **Journeys** | [1. Log in with a code] · [2. Make a payment] |
| **Screens** | [n], see "Scope" |
| **Tested against** | EN 301 549 [V3.2.1 / V4.1.1], clause 11, and WCAG 2.2 Level AA |
| **Dates** | [yyyy-mm-dd to yyyy-mm-dd] |
| **Tested by** | [Name] |

> This report covers only the screens, the version and the dates above. It is not a certificate and not legal advice.

## Summary

[Two or three sentences in plain language. For example: "A person who uses VoiceOver cannot log in: the code field has no label, and the error after a wrong code is not spoken. Payment works, but the amount is cut off at the largest text size."]

| Severity | Findings |
|---|---|
| Blocker | [n] |
| Serious | [n] |
| Moderate | [n] |
| Minor | [n] |

| Journey | Screen reader | Large text | Colour | Touch | Keyboard | Can everyone finish it? |
|---|---|---|---|---|---|---|
| [1. Log in] | Fail | Pass | Pass | Pass | Fail | No |
| [2. Payment] | Pass | Fail | Pass | Pass | Pass | No |

**Fix first:** [A-01], [A-02], [A-03].

## Scope

| Journey | Screens |
|---|---|
| [1. Log in] | [Welcome, Log in, Code, Code with an error, Home] |

**Settings used:** [VoiceOver, largest text size, Bold Text, Increase Contrast, Dark Mode, Full Keyboard Access, Voice Control].

**Not tested:** [for example: the screen of the payment provider, Android, tablets].

## Findings

### A-01 · [What happens to the person] — [Severity]

| | |
|---|---|
| **Where** | [Journey → screen] |
| **Checklist** | [SR-02] |
| **Criteria** | WCAG [4.1.2 Name, Role, Value] · EN 301 549 [11.4.1.2.1] |
| **Who is affected** | [People who use a screen reader] |
| **Evidence** | [A-01.mp4, 0:14–0:32] |

[What happens, in the words of the user.]

**Steps**

1. [Turn on VoiceOver.]
2. [Open …]

**Expected:** [ ]
**Actual:** [ ]

**Fix:** [code or a short description]

**Check for CI:** [ ]

## Checklist result

Copy the rows from [checklist.csv](../checklist.csv) and add a column: pass, fail with the number of the finding, or not applicable.

## Next steps

| Finding | Severity | Effort | Owner | Release |
|---|---|---|---|---|
| A-01 | [ ] | [ ] | [ ] | [ ] |
