<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Nimbus: Cloud Quest banner" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://cop1ouss.github.io/nimbus-cloud-quest/"><img alt="Play Nimbus" src="https://img.shields.io/badge/%E2%96%B6%20play%20nimbus-live%20on%20GitHub%20Pages-cba6f7?style=for-the-badge&labelColor=1e1e2e"></a>
</p>
<p align="center">
  <a href="https://github.com/Cop1ouss/nimbus-cloud-quest/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/Cop1ouss/nimbus-cloud-quest/ci.yml?style=flat-square&label=CI&labelColor=1e1e2e&color=a6e3a1"></a>
  <a href="https://github.com/Cop1ouss/nimbus-cloud-quest/actions/workflows/codeql.yml"><img alt="CodeQL" src="https://img.shields.io/github/actions/workflow/status/Cop1ouss/nimbus-cloud-quest/codeql.yml?style=flat-square&label=CodeQL&labelColor=1e1e2e&color=89b4fa"></a>
  <a href="SECURITY.md"><img alt="Security policy" src="https://img.shields.io/badge/security-policy-f38ba8?style=flat-square&labelColor=1e1e2e"></a>
  <img alt="exams: AZ-900, SC-900, AZ-104 and SC-500" src="https://img.shields.io/badge/exams-AZ--900%20%C2%B7%20SC--900%20%C2%B7%20AZ--104%20%C2%B7%20SC--500-cba6f7?style=flat-square&labelColor=1e1e2e">
  <img alt="phone first: add to home screen" src="https://img.shields.io/badge/phone%20first-add%20to%20home%20screen-a6e3a1?style=flat-square&labelColor=1e1e2e">
  <img alt="build: none" src="https://img.shields.io/badge/build-none-a6e3a1?style=flat-square&labelColor=1e1e2e">
</p>

<p align="center">
  <a href="https://cop1ouss.github.io/nimbus-cloud-quest/"><img alt="Nimbus Arena on desktop" src="assets/screenshot-desktop.png" width="72%"></a>
  <a href="https://cop1ouss.github.io/nimbus-cloud-quest/"><img alt="The 3D Azure hierarchy model on a phone" src="assets/screenshot-phone.png" width="22%"></a>
</p>

A phone-first study game for my Azure security path: **AZ-900 → SC-900 → AZ-104 → SC-500**. All four have content: AZ-900 (Azure Fundamentals), SC-900 (Security, Compliance, and Identity Fundamentals), AZ-104 (Azure Administrator) and SC-500 (Cloud and AI Security Engineer). The whole app is one `index.html` with no build step, no backend and no dependencies.

**How it works**

- **Codex:** every exam objective as a stop on a map, with notes, traps to avoid, and **interactive 3D models** you can turn and tap: defense in depth, Zero Trust, shared responsibility, the Azure management hierarchy, regions and zones, virtual networks, Conditional Access, Defender XDR, NSG rule evaluation, hub and spoke, Load Balancer vs Application Gateway, PIM activation, Key Vault access and the Sentinel pipeline.
- **Deck:** spaced-repetition flashcards that flip back, rated Again, Shaky, Good or Easy.
- **Arena:** training quizzes (including Choose 2, Yes/No and match questions), "Which one?" duels for look-alike services, and **3D boss battles** at easy, medium and hard.
- **Mock exams:** timed and weighted by domain like the real exam.
- **Mistake review:** every question and duel pair you got wrong, in one place, until you get it right twice in a row.
- **Works offline** once added to the home screen.
- **Cloud Clash:** a card battler where you defend an Azure tenant: 40 levels for AZ-900, plus one world per domain for SC-900 (12 levels), AZ-104 (15) and SC-500 (12). Every card asks an exam question before it plays.
- **Progress:** XP, levels, streaks, badges and per-objective accuracy.

## Use it on your phone

1. Open **[cop1ouss.github.io/nimbus-cloud-quest](https://cop1ouss.github.io/nimbus-cloud-quest/)** in Safari.
2. Tap **Share**, then **Add to Home Screen**.
3. It opens full screen with its own icon, like an app.

## Phone app (Capacitor)

The same `index.html` also ships as a real iOS and Android app. Capacitor wraps the page in a native app shell; nothing is rewritten.

```bash
npm install          # once
npm run ios          # iPhone: needs a Mac with Xcode. Opens the project in Xcode; press Run
npm run android      # Android: needs Android Studio (Mac, Windows or Linux). Opens it; press Run
```

Each command rebuilds `index.html`, copies it into `www/`, syncs it into `ios/` and `android/`, then opens the native project. After any content change, run the command again. App icons and splash come from `resources/` (`npx @capacitor/assets generate --ios --android --assetPath resources`).

The app keeps its own progress, separate from Safari and the Claude artifact.

**Built on GitHub, no Mac needed:**
- **Android:** every push to `main` builds `Nimbus.apk` and posts it on the [android-latest release](https://github.com/Cop1ouss/nimbus-cloud-quest/releases/tag/android-latest). Open it on an Android phone to install.
- **iPhone (TestFlight):** `.github/workflows/ios.yml` archives the app on a GitHub-hosted Mac and uploads it to TestFlight. It stays off until four repository secrets exist: `APPLE_TEAM_ID`, `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_KEY_P8` (an Apple Developer Program membership and an App Store Connect API key). Create the app record in App Store Connect with bundle ID `io.github.cop1ouss.nimbus` first.

## Data & privacy

Progress is stored in your browser's `localStorage` on each device. Nothing is sent to a server, and nothing is stored in this repo. To move progress between devices, use **Profile → Tools → Back up progress**, then **Restore backup** on the other device.

## Working on it

`index.html` is built from the files in `src/`. Edit those, never `index.html` directly.

| Path | What it is |
| --- | --- |
| `src/head.html` | Styles (Catppuccin Frappé and Latte tokens), the page shell and the header logo |
| `src/app.js` | The whole app: Codex, Deck, Arena, bosses, mocks, Cloud Clash and the 3D models |
| `src/data_packs.json` | All content: AZ-900, SC-900, AZ-104 and SC-500 cards, questions, duels, Codex stops and the Cloud Clash campaign |
| `content/` | Scripts that generate content into `src/data_packs.json`: the Cloud Clash worlds, the SC-900, AZ-104 and SC-500 packs |
| `tests/` | Playwright checks: regressions, campaign bots for every cert, backup and restore, accessibility, SC-900, AZ-104 and 3D models |
| `docs/` | PRD, Build Protocol and the game design doc |
| `ios/`, `android/`, `capacitor.config.json` | The Capacitor phone app projects (generated, then committed) |

```bash
python3 build.py                    # rebuild index.html from src/
python3 build.py --check            # CI: fail if index.html is stale
python3 build.py --icons            # redraw the app icons from the header logo (needs Playwright)
python3 content/camp_data.py        # regenerate Cloud Clash World 1 into src/data_packs.json
python3 content/camp_data2.py       # regenerate Worlds 2 to 4
(cd content/sc && python3 sc_build.py)   # regenerate the SC-900 pack
(cd content/az104 && python3 az_build.py)   # regenerate the AZ-104 pack
(cd content/sc500 && python3 s5_build.py)   # regenerate the SC-500 pack
python3 content/learn_units.py --fetch   # refresh Microsoft Learn links per stop
python3 content/az900_crunch.py    # add the AZ-900 crunch-time cards, questions and duels
python3 content/az900_pa4.py       # add the Nov 17 practice assessment misses, flagged weak
python3 content/az900_pa5.py       # add the Nov 18 misses and rule-check scenarios, flagged weak
python3 content/az900_pa6.py       # add the Nov 30 misses, flagged weak
python3 content/ms_log.py          # Microsoft practice results shown in Score history
pip install playwright && python3 -m playwright install chromium
python3 tests/t42.py out/          # SC-900, AZ-104, SC-500 and 3D models smoke test
python3 tests/t43.py out/          # Mistake review
python3 tests/t44.py               # Cloud Clash bot for SC-900, AZ-104, SC-500 (about 7 minutes)
npm i axe-core@4.10.2 && python3 tests/t41.py   # accessibility, Frappé and Latte
```

## Backlog

- Compare SC-900 and AZ-104 with the Microsoft practice assessments
- Retune Cloud Clash HP from real play
- SC-500 practice assessment link when Microsoft releases it

## Related

- [`secplus-tracker`](https://github.com/Cop1ouss/secplus-tracker): CompTIA Security+ study tracker, same gamified approach.
- [`ccna-tracker`](https://github.com/Cop1ouss/ccna-tracker): CCNA 200-301 labs, drills and boss battles.

## Project docs

| | |
| --- | --- |
| 🗺️ [Handoff plan](docs/HANDOFF.md) | What is built, how to add a pack, and the backlog |
| 📋 [PRD](docs/PRD.md) | The problem, the goal, scope and the finish line |
| 🧭 [Build Protocol](docs/BUILD-PROTOCOL.md) | The five gem phases and where the build stands |
| 🛡️ [Security policy](SECURITY.md) | How to report a vulnerability privately |
| ⚖️ [License](LICENSE) | MIT |
| 🧪 [CI](.github/workflows/ci.yml) | What runs on every pull request |

---

<p align="center"><sub>Built by <a href="https://github.com/Cop1ouss">Dajoni Gomez</a> · part of the <a href="https://cop1ouss.github.io/Cop1ouss/">Uncook</a> journey log · © 2026 Dajoni Gomez. Uncook™</sub></p>
