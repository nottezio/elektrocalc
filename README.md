# ElektroCalc v2.0

Adult clinical reference, English and Indonesian. No independent clinical validation or Indonesian formulary approval. Verify each preparation, patient eligibility and pump settings with the responsible clinician and pharmacist. Examples are not complete treatment courses. Enter final volume as the pump volume limit. Rates displayed to one decimal may be approximate.

## Evidence and implementation choices

- [AAFP](https://www.aafp.org/afp/2023/0100/potassium-disorders-hypokalemia), [NHS SPS](https://sps.nhs.uk/articles/hypokalaemia/) and [Galway IV](https://www.medinfogalway.ie/index.php/ivguides/potassium-chloride-intravenous-infusion-adults). K uses a single monitored initial example, never a serum gap times weight. The severe manifestation example combines the low end of AAFP dosing with the SPS peripheral concentration ceiling. The 125 mL final volume is derived, not a standard bag size. Routine premix is 20 mEq in 500 mL. No concentrate draw-up or accelerated central-line protocol. Oral examples use SPS ranges.
- [Galway IV](https://www.medinfogalway.ie/index.php/ivguides/magnesium-sulphate-intravenous-adults) for magnesium IV bands and [SPS](https://sps.nhs.uk/articles/treating-acute-hypomagnesaemia-in-adults/) for oral dosing and severity. These sources differ. At 0.4 to below 0.5 mmol/L without symptoms the app uses Galway’s 2 g example. MgSO₄ percentages assume heptahydrate weight/volume. Stock volume is included in the final volume.
- [ESE](https://academic.oup.com/ejendo/article/170/3/G1/6668028) for the first severe symptomatic Na bolus. [Sterns et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10843202/) for overcorrection risk. [Mass balance](https://pmc.ncbi.nlm.nih.gov/articles/PMC5760509/) for 24-hour simulation only. The app does not infer an indication from Na alone. [Katz](https://pmc.ncbi.nlm.nih.gov/articles/PMC7479837/) is displayed separately and does not replace measured Na.

App-specific limits include weight and eGFR bands, exclusion of prior replacement, conservative slider limits and selectable durations. These are scope limits, not universal clinical thresholds. Excludes resuscitation, torsades, pregnancy-specific treatment, dialysis, DKA and refeeding. Reassess after the first intervention.

## Verification

Run `python smoke.py` with Python Playwright and Chrome installed. Pass an HTTP localhost or HTTPS deployment URL to additionally exercise offline reload. Tests use synthetic cases and do not validate clinical effectiveness.

## Short input workflow

For K and Mg, confirm all listed eligibility criteria explicitly. Numeric weight, eGFR and prior replacement are optional cross-checks. Missing data do not imply normal function or zero prior treatment. IV access and tolerance for the displayed volume require a separate confirmation. The sodium target preview is arithmetic only.

The [Indonesian emergency anaesthesia textbook hosted by Kemenkes](https://kms.kemkes.go.id/contents/1723104772704-BukuAjarAnestesiEmergencydanBedahDarurat1.pdf#page=82) provides clinical context for electrolyte correction, not a national IV preparation standard. The dosing references above remain the basis for the examples.
