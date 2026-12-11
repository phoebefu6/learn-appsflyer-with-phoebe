<!-- learn-with-phoebe hub banner -->
> ### 📚 Part of [**Learn with Phoebe**](https://phoebefu6.github.io/learn-with-phoebe/)
> The shelf of 226 free, hands-on courses on AI, data, and the craft around them. **[Browse every course ↗](https://phoebefu6.github.io/learn-with-phoebe/)**
<!-- /learn-with-phoebe hub banner -->

# learn-appsflyer-with-phoebe

AppsFlyer for Marketing Attribution: fourteen 45-minute sessions in two tracks, by Phoebe Fu.

- Leader track (6 sessions, no code, no account): what a measurement partner counts, who gets the install, the event and revenue contract, privacy, trusting a number, ROAS, cohorts and LTV.
- Builder track (8 sessions): implementation, data collection, data validation, metric building and analytics, ending in a validation and metrics bench that runs in the page.

Open `index.html`. Everything is static HTML, CSS and JavaScript.

The running case, Kettle & Co, is constructed. Definitions, defaults and formulas are quoted from AppsFlyer's public documentation as read on 10 December 2026; nobody needed an AppsFlyer account to write these pages. The bench is computed on seeded rows and is not AppsFlyer or Protect360.

Rebuild the data and check the two engines agree:

    python3 materials/build_kettle_rows.py
    python3 materials/compare-canon.py
    python3 materials/build-index.py
