---
version: 1.0.0
name: applovin-ads-integration
description: "Integrate AppLovin MAX mediation and ad campaigns for mobile commerce apps with user acquisition, retargeting, and in-app purchase event tracking"
category: marketing-growth
risk: safe
source: curated
date_added: "2026-03-12"
tags: [applovin, mobile-ads, app-marketing, max-mediation]
triggers: ["set up AppLovin ads", "mobile app user acquisition", "implement AppLovin MAX"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: advanced
---

# AppLovin Ads Integration

## Overview

AppLovin is a leading mobile advertising platform for commerce apps — combining the MAX mediation SDK (monetizing your app with ads) and AppLovin Ads (acquiring users and running retargeting campaigns). This skill applies to merchants who have a native iOS or Android shopping app and want to run user acquisition campaigns or monetize with in-app ads. It is not relevant for web-only stores.

## When to Use This Skill

- When running user acquisition campaigns for a native mobile commerce app
- When monetizing a mobile commerce app with in-app advertising using MAX mediation
- When setting up purchase event postbacks for ROAS-optimized bidding
- When migrating from MoPub/ironSource to AppLovin MAX mediation
- When building a retargeting campaign for mobile app users who added to cart but did not purchase
- When implementing SKAdNetwork attribution for iOS 14+ compliance

## Core Instructions

### Step 1: Determine what you need

AppLovin serves two distinct use cases — choose the right one:

| Goal | What to Use | Difficulty |
|------|------------|------------|
| Acquire new app users and retarget existing ones | AppLovin Ads (demand-side platform) | Medium — configure via dashboard at manage.applovin.com |
| Monetize your app by showing ads to users | AppLovin MAX SDK | High — requires SDK integration in your mobile app |
| Track purchase events for ROAS optimization | SDK + MMP (Adjust, AppsFlyer, or Singular) | High — requires server-side postback setup |

**Prerequisite**: You need an AppLovin account at applovin.com and a mobile app that exists on the App Store or Google Play.

### Step 2: Install the AppLovin MAX SDK in your mobile app

**iOS (CocoaPods):**

Add to your Podfile:
```ruby
pod 'AppLovinSDK'
pod 'AppLovinMediationGoogleAdMobAdapter'
pod 'AppLovinMediationMetaAudienceNetworkAdapter'
```

Initialize in `AppDelegate.swift`:
```swift
import AppLovinSDK

func application(_ app: UIApplication, didFinishLaunchingWithOptions opts: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
  let initConfig = ALSdkInitializationConfiguration(sdkKey: "<APPLOVIN_SDK_KEY>") { builder in
  builder.mediationProvider = ALMediationProviderMAX
}
// Set a publisher user ID only when necessary and permitted by your privacy/consent policy.
ALSdk.shared().initialize(with: initConfig) { sdkConfig in
  // SDK ready — load your first ad
}
  return true
}
```

**Android (Gradle):**

In `app/build.gradle`:
```groovy
dependencies {
    implementation 'com.applovin:applovin-sdk:13.7.1'
    implementation 'com.applovin.mediation:google-adapter:<compatible-pinned-version>'
    implementation 'com.applovin.mediation:facebook-adapter:<compatible-pinned-version>'
}
```

In `Application.onCreate()`:
```kotlin
val initConfig = AppLovinSdkInitializationConfiguration.builder("<APPLOVIN_SDK_KEY>")
    .setMediationProvider(AppLovinMediationProvider.MAX)
    .build()
AppLovinSdk.getInstance(this).initialize(initConfig) { sdkConfig ->
    // SDK ready — load your first ad
}
```

### Step 3: Set up a Mobile Measurement Partner (MMP) — do this before running campaigns

**Consider an MMP when cross-network attribution, SKAdNetwork workflows, or independent measurement require it.** It is not a universal prerequisite for every AppLovin campaign. Evaluate the integration and data-sharing terms before selecting one:

- **Adjust** (adjust.com) — most widely used, strong AppLovin integration
- **AppsFlyer** (appsflyer.com) — industry standard, good for multi-network attribution
- **Singular** (singular.net) — good for privacy-focused attribution

Each MMP provides an AppLovin integration module that automatically sends purchase postbacks. In your MMP dashboard:
1. Navigate to **Partner Configuration → AppLovin**
2. Enter your AppLovin SDK key
3. Enable "In-App Purchase" postbacks
4. Configure conversion value mapping for SKAdNetwork

### Step 4: Track purchase events in your app

Fire purchase events immediately after a confirmed purchase — both client-side and server-side:

**Client-side (iOS):**
```swift
func trackPurchase(orderId: String, revenue: Double, currency: String) {
  ALEventService.shared().trackEvent(ALEventTypePurchasedProduct, withParameters: [
    ALEventParameterRevenueAmount: NSNumber(value: revenue),
    ALEventParameterRevenueCurrency: currency,
    ALEventParameterProductIdentifier: orderId,
  ])
}

// Also track add-to-cart for retargeting signal
func trackAddToCart(productId: String, price: Double) {
  ALEventService.shared().trackEvent(ALEventTypeAddedItemToCart, withParameters: [
    ALEventParameterProductIdentifier: productId,
    ALEventParameterRevenueAmount: NSNumber(value: price),
  ])
}
```

**Server-side postback (for signal reliability):**
```typescript
async function sendApplovinPurchasePostback(params: {
  userId: string;
  orderId: string;
  revenue: number;
  currency: string;
  applovinId?: string;
}) {
  const url = new URL('https://d.applovin.com/postback/v1/purchase');
  url.searchParams.set('event_token', process.env.APPLOVIN_POSTBACK_TOKEN!);
  url.searchParams.set('event_name', 'purchase');
  url.searchParams.set('user_id', params.userId);
  url.searchParams.set('transaction_id', params.orderId);
  url.searchParams.set('revenue', params.revenue.toFixed(2));
  url.searchParams.set('currency', params.currency);
  if (params.applovinId) url.searchParams.set('device_id', params.applovinId);

  await fetch(url.toString());
}
```

### Step 5: Create user acquisition campaigns

In AppLovin's advertising dashboard at manage.applovin.com:

1. Go to **Campaigns → Create Campaign**
2. Configure:
   - **Campaign Type**: App Install (iOS or Android)
   - **Optimization Goal**: Purchase (ROAS optimization)
   - **Bid Strategy**: Target ROAS — set from contribution margin, cohort economics, and measured conversion volume; do not use a universal target ROAS or purchase threshold
   - **Daily Budget**: set a test budget from the approved experiment budget and expected sample size; there is no universal minimum daily budget
   - **Targeting**: select only eligible regions and audiences supported by the app's consent, age-rating, local law, and platform policies; validate performance experimentally rather than assuming Tier-1 or age bands are universally optimal
3. Upload creative assets: 15s and 30s video ads, playable ads, and static banners
4. Under **Audience Signals**, upload a lookalike audience based on your top purchasers (export from your MMP)

### Step 6: Configure the MAX mediation waterfall (for app monetization only)

If you are monetizing your app with in-app ads (not just running user acquisition), configure your waterfall in the MAX dashboard:

1. Go to **MAX → Ad Units → Create Ad Unit**
2. Set up in-app bidding networks first (simultaneous auction, highest yield):
   - AppLovin Exchange
   - Meta Audience Network
   - Google AdMob
3. Add traditional waterfall fallbacks with floor prices:
   - $3.00 CPM → Vungle
   - $2.00 CPM → Unity Ads
   - $1.00 CPM → ironSource

Load and show interstitial ads in your app:
```swift
class CartViewController: UIViewController {
  var interstitialAd: MAInterstitialAd?

  override func viewDidLoad() {
    super.viewDidLoad()
    interstitialAd = MAInterstitialAd(adUnitIdentifier: "YOUR_AD_UNIT_ID")
    interstitialAd?.delegate = self
    interstitialAd?.load()
  }
}

extension CartViewController: MAAdDelegate {
  func didLoad(_ ad: MAAd) { /* ready to show */ }
  func didHide(_ ad: MAAd) {
    interstitialAd?.load() // preload immediately after hide
  }
}
```

### Step 7: Configure SKAdNetwork for iOS 14+ attribution

Map your purchase value ranges to SKAdNetwork conversion values (0–63) in both AppLovin's dashboard and your app code:

```swift
func updateSKANConversionValue(orderValue: Double) {
  let conversionValue: Int
  switch orderValue {
  case 0..<25:    conversionValue = 10
  case 25..<50:   conversionValue = 20
  case 50..<100:  conversionValue = 30
  case 100..<200: conversionValue = 40
  default:         conversionValue = 63
  }

  if #available(iOS 16.1, *) {
    SKAdNetwork.updatePostbackConversionValue(conversionValue, coarseValue: .high, lockWindow: false) { _ in }
  } else {
    SKAdNetwork.updateConversionValue(conversionValue)
  }
}
```

Configure the identical schema in AppLovin's SKAN configuration panel (**MAX → SKAN Configuration**) so the platform can decode postbacks.

## Best Practices

- **Use an MMP when justified** by the attribution requirements; verify the current integration and consent/data-sharing behavior
- **Set revenue postbacks server-side** — client-side events can be spoofed; server postbacks give AppLovin reliable ROAS signal
- **Preload ads before they are needed** — call `load()` immediately after `didHide` to have an ad ready for the next impression
- **Evaluate in-app bidding against waterfall with controlled tests** — results depend on network mix, ad format, geography, floor prices, and fill rate
- **Refresh creatives when measured fatigue appears** — use cohort-level frequency, CTR, conversion, and creative diagnostics rather than a universal two-week cadence
- **Set frequency caps** from user experience, consent, platform rules, and campaign measurement; no single cap suits every product or market

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| Purchase postbacks not registering | Verify postback token is correct; ensure `revenue` uses decimal format (not integer) |
| Tracking permission is unavailable or denied | Respect ATT and regional consent state; do not treat SDK initialization as permission to track or delay an ATT prompt without a clear user-facing reason |
| ROAS campaign underspending | Review eligible conversion volume, attribution configuration, bid strategy, budget, creative, and margin; do not assume a fixed daily event threshold |
| SKAN conversion values showing all zeros | Confirm `updateConversionValue` is called after final purchase confirmation, not just payment intent |
| Rewarded ad not loading after first show | Call `load()` in `didHide` callback, not `didDisplay` |
| Android GAID missing in postbacks | Request `AD_ID` permission on Android 13+; user may have limited ad tracking in device settings |

## Current SDK, consent, and campaign guardrails

- Pin an exact SDK and adapter version set in production rather than using Gradle `+`; check the current AppLovin release notes and adapter compatibility before upgrading. The Android release feed currently lists 13.7.1; verify again at implementation time.
- Use AppLovin's current initialization configuration APIs. On iOS, initialize with `ALSdkInitializationConfiguration`; on Android, use `AppLovinSdkInitializationConfiguration`. Do not copy legacy one-line initialization examples without checking the current platform guide.
- `userIdentifier`, email, phone, advertising IDs, and MMP identifiers are data disclosures. Pass only when necessary, with the required user rights/consent, privacy-policy disclosure, age controls, and regional consent settings. Hashed identifiers remain linkable data.
- An MMP can be valuable for cross-network attribution and SKAdNetwork workflows, but it is not a universal prerequisite for every AppLovin campaign. Choose it based on measurement needs and validate the current partner integration.
- Do not prescribe a universal $200/day minimum budget, 200% target ROAS, or 50 purchases/day threshold. Set bids and budgets from the merchant's margin, cash constraints, learning volume, market, and controlled experiments; never guarantee ROAS.
- Do not upload customer lists or lookalikes until data provenance, permissions, consent, platform policy, retention, and suppression lists are verified. Exclude children and sensitive-category targeting as required by law and platform policy.
- Treat postback tokens and device IDs as secrets/sensitive identifiers. Use the current official server-to-server event specification, redact query strings from logs, authenticate the sender where supported, validate server-side order state, and deduplicate by transaction/event ID.
## Related Skills

- @tiktok-ads-integration
- @meta-ads-integration
- @marketing-attribution-dashboard
- @push-notifications
- @customer-retention-engine
