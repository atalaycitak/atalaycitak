<a href="https://atalaycitak.com">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-night.svg">
    <img src="assets/hero-day.svg" width="100%" alt="Atalay Çıtak, AI-native mobile and game developer">
  </picture>
</a>

<p align="center">
  <a href="https://atalaycitak.com"><b>atalaycitak.com</b></a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/atalaycitak">LinkedIn</a> &nbsp;·&nbsp;
  <a href="https://apps.apple.com/developer/atalay-citak/id6795196620">App Store</a> &nbsp;·&nbsp;
  <a href="https://www.instagram.com/draw90quiz/">@draw90quiz</a>
</p>

I'm a computer engineer from Türkiye. I build iPhone apps in Swift and mobile games in Unity, and take them from the first prototype to the App Store. I've also interned on the mobile teams at **LC Waikiki** and **arabam.com**.

## What I'm building

<p align="center">
  <a href="https://apps.apple.com/app/id6825044163"><img src="assets/card-draw90.svg" width="408" alt="Draw90: 1v1 online football card duel. On the App Store."></a>
  <a href="https://apps.apple.com/app/id6826886089"><img src="assets/card-range-duel.svg" width="408" alt="Range Duel: fast 1v1 shooting-range duels. On the App Store."></a>
  <a href="https://atalaycitak.com/en/work/kansei/"><img src="assets/card-kansei.svg" width="408" alt="Kansei: one-thumb drift duels. In App Review."></a>
  <a href="https://atalaycitak.com/en/work/scheus/"><img src="assets/card-scheus.svg" width="408" alt="Scheus: calm help for panic and anxiety. In App Review."></a>
  <a href="https://atalaycitak.com/en/work/market-race/"><img src="assets/card-market-race.svg" width="408" alt="Market Race: kart racing in a supermarket. In development."></a>
  <a href="https://github.com/atalaycitak/mevduat-karar-destek"><img src="assets/card-mevduat.svg" width="408" alt="Deposit Pricing: rate decisions with audited AI notes. Open source."></a>
</p>

Most of the app and game code is private, so the cards open the App Store or a project page. [Deposit Pricing](https://github.com/atalaycitak/mevduat-karar-destek) and [RenCar](https://github.com/atalaycitak/RenCar), an Android car rental app in Kotlin and Jetpack Compose, are open to read.

## How I work

I write code with Claude Code every day, and I decide what ships.

- **Tests hold the line.** Draw90 has 267 tests and Scheus has 458. Some of the Scheus tests read the source and fail if a crisis screen ever touches the paywall.
- **Feel gets tuned on a phone.** Kansei's car turned too sharply on its first device test, so I rebuilt the drift as a spring-damper on a fixed 120 Hz step.
- **AI output gets checked.** In Deposit Pricing, every number in the AI commentary is compared with the calculated data before anyone sees it.
- **Repeated work becomes a pipeline.** The @draw90quiz videos are researched and rendered by an agent, approved by me in Telegram, then posted automatically. The channel has passed 200K views.

## Tools I reach for

<table>
  <tr><td><b>iOS</b></td><td>Swift, SwiftUI, UIKit, SwiftData, WidgetKit, GameKit, StoreKit</td></tr>
  <tr><td><b>Games</b></td><td>Unity 6, C#, URP, custom editor tools</td></tr>
  <tr><td><b>Android</b></td><td>Kotlin, Jetpack Compose</td></tr>
  <tr><td><b>Backend and data</b></td><td>Python, FastAPI, SQL</td></tr>
  <tr><td><b>Shipping</b></td><td>Swift Testing, XCTest, fastlane, Azure DevOps, RevenueCat</td></tr>
  <tr><td><b>AI</b></td><td>Claude Code, Cursor, MCP</td></tr>
</table>
