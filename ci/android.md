# Automatic checks for Android

Android has the same idea as Xcode: the Accessibility Test Framework checks the screen while your UI tests run. These examples follow Google's documentation. They were not run as a part of this kit, so start from the linked pages if something does not match your versions.

## Jetpack Compose

From Compose 1.8. Add the `androidx.compose.ui:ui-test-junit4-accessibility` artifact to the instrumented tests.

```kotlin
@get:Rule
val composeTestRule = createAndroidComposeRule<MainActivity>()

@Test
fun welcomeScreen() {
    composeTestRule.enableAccessibilityChecks()
    // Any action also checks the screen.
    composeTestRule.onNodeWithText("Log in").performClick()
    // Or check it without an action.
    composeTestRule.onRoot().tryPerformAccessibilityChecks()
}
```

[Accessibility testing in Compose](https://developer.android.com/develop/ui/compose/accessibility/testing)

## Views, Espresso

```kotlin
companion object {
    @BeforeClass
    @JvmStatic
    fun enableChecks() {
        AccessibilityChecks.enable().setRunChecksFromRootView(true)
    }
}
```

After that, each `ViewAction` in your tests also checks the screen. `setRunChecksFromRootView(true)` checks the whole screen and not only the view that you touched.

[Accessibility testing for views](https://developer.android.com/guide/topics/ui/accessibility/views/testing-views)

## Keep a fix fixed

```kotlin
composeTestRule.onNodeWithTag("login.code").assertContentDescriptionEquals("One-time code")
```
