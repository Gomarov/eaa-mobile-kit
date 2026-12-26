# Automatic checks for iOS

Xcode 15 and later can audit a screen inside a UI test, on iOS 17 and later. The audit checks contrast, labels, touch areas, text size, cut text and traits.

## One screen

```swift
import XCTest

final class AccessibilityTests: XCTestCase {
    @MainActor
    func testWelcomeScreen() throws {
        let app = XCUIApplication()
        app.launch()
        try app.performAccessibilityAudit()
    }
}
```

## All screens, with a report

[AccessibilityTour](https://github.com/Gomarov/AccessibilityTour) is a Swift package by the author of this kit. It runs the same audit on each screen of a journey, filters common false reports and writes a Markdown report for CI.

```swift
let app = XCUIApplication()
app.launch(with: .largeTextDark)
let tour = ScreenTour(app: app, test: self, name: "large-text-dark")
tour.audit("welcome")
app.buttons["welcome.login"].tap()
tour.audit("log-in")
```

## Keep a fix fixed

After you fix a finding, add one line for it:

```swift
XCTAssertEqual(app.textFields["login.code"].label, "One-time code")
```

A label is easy to lose in a redesign, and nobody notices it without a screen reader.

## How to start in an old project

The first run can show dozens of findings. Do not try to fix them all in one pull request.

1. Collect findings without failing the build.
2. Fix the blockers of the main journey.
3. Accept the rest one by one, with a ticket number for each.
4. Turn on failing. From now on nothing new gets in.
