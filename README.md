# ElektroCalc

[Open ElektroCalc](https://nottezio.github.io/elektrocalc/)

Adult electrolyte calculation models in English and Indonesian. Review patient eligibility, preparation, route, monitoring and local protocols independently. The calculated volumes and vial equivalents do not establish an indication or a prescription. Hospital-specific KCl concentrations and emergency regimens require local verification.

- Sodium separates the first 24-hour volume from the theoretical total. The infusion duration defaults to 24 hours and can be adjusted from 12 to 24 hours without changing the volume. The emergency bolus uses separate timing.
- Potassium shows the modeled gap and whole-vial equivalents along with local preparation settings.
- Magnesium distinguishes routine and emergency pathways and accounts for the selected preparation.

See Sources inside the app for references and limits.

## Testing

Install Python Playwright and Google Chrome. Run `python smoke.py` and `python audit_calculations.py`. Both use the adjacent index.html by default. Set ELEKTROCALC_URL to test a hosted build.

## Deployment

GitHub Pages serves the repository root. Update version.js on each release to refresh offline assets.
