# EAA mobile kit

[![CI](https://github.com/Gomarov/eaa-mobile-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/Gomarov/eaa-mobile-kit/actions/workflows/ci.yml)

A practical checklist and templates for testing **iOS and Android apps** against EN 301 549, the European standard behind most accessibility work for the European Accessibility Act (EAA).

Most guides are written for websites. This kit answers one question: what do I do with a phone in my hand?

| File | What it is for |
|---|---|
| [checklist.md](checklist.md) | 46 checks with steps for iOS and Android, WCAG 2.2 criteria and EN 301 549 clauses |
| [checklist.csv](checklist.csv) | The same checks for a spreadsheet, Jira or Linear |
| [how-to-test.md](how-to-test.md) | Setup, order of work, severity scale, how to write a finding |
| [templates/report.md](templates/report.md) | Report for one app and a few journeys |
| [templates/findings.csv](templates/findings.csv) | Findings for a ticket tracker, with one example |
| [ci/ios.md](ci/ios.md), [ci/android.md](ci/android.md) | Automatic checks, so that fixed problems do not come back |

## Quick start

1. Choose one journey that matters, for example login or checkout.
2. Go through it with VoiceOver or TalkBack. Then go through it again with the largest text size.
3. Mark the checks in the checklist and write down what you find.
4. Fix what blocks the journey first. Then add an automatic check.

One journey of five to ten screens is a good first day. You do not need to test the whole app to find the most important problems.

## Which version of the standard?

State on 26 December 2026:

- **EN 301 549 V3.2.1** (2021) is based on WCAG 2.1 AA. It is the version cited in the EU's Official Journal for the Web Accessibility Directive, which is about the public sector.
- **EN 301 549 V4.1.1** was published by ETSI in September 2026. It is based on WCAG 2.2 AA.
- No version was cited for the EAA yet, [according to a tracker updated on 23 December 2026](https://usableaccess.io/en-301-549-eaa-citation-status.html). A citation would give "presumption of conformity": if you meet the standard, you are presumed to meet the parts of the law that it covers.

So the checklist has the clause numbers of both versions. What is new in V4.1.1 for apps:

| Check | WCAG 2.2 | V4.1.1 |
|---|---|---|
| Focused element is not hidden | 2.4.11 | 11.2.4.11 |
| Alternative to dragging | 2.5.7 | 11.2.5.7 |
| Target size | 2.5.8 | 11.2.5.8 |
| No repeated data entry | 3.3.7 | 11.3.3.7 |
| Login without a memory test | 3.3.8 | 11.3.3.8 |
| Screens have titles | — | 11.2.4.2 |
| Same function, same name | — | 11.3.2.4 |

**A detail that is easy to miss:** WCAG 3.2.6 Consistent Help is a new criterion in WCAG 2.2, but V4.1.1 does not apply it to apps. Clause 11.3.2.6 is void. The same help button in the same place is still a good idea.

## Does the EAA apply to my app?

This kit is not legal advice. As a first orientation, the [directive](https://eur-lex.europa.eu/eli/dir/2019/882/oj) covers, among others, these services for consumers since 28 June 2025: e-commerce, consumer banking, electronic communications, access to audiovisual media, e-books, and parts of passenger transport, including apps. Microenterprises that provide services are exempt (Article 4(5)). Each EU country has its own law and its own authority, so check yours.

## What this kit does not do

- It does not certify anything. A finished checklist is not proof that an app is accessible or that it follows the law.
- It does not cover the whole standard. Left out: closed systems such as terminals, authoring tools, documents, support services, two-way voice and video calls (clause 6), video players (clause 7), and a few rare criteria for software, such as text spacing and character key shortcuts. Web views inside an app fall under clause 9.
- It does not replace testing with people who use assistive technology every day.

## Contributing

Found a mistake, a wrong clause or a better way to test something? Open an issue. Edit `checklist.csv` and run `python3 scripts/build_checklist.py`; `checklist.md` is generated.

## Author and license

Made by [Pavel Gomarov](https://github.com/Gomarov), iOS engineer and co-founder of Everytap Quality.

Texts: [CC BY 4.0](LICENSE). Code: [MIT](LICENSE-CODE). EN 301 549 is © ETSI, CEN and CENELEC, and WCAG is © W3C. This kit links to them and does not copy their text. Get the standard free of charge from ETSI: [V3.2.1](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/03.02.01_60/en_301549v030201p.pdf), [V4.1.1](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.01_60/en_301549v040101p.pdf).
