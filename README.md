# Senior-Thesis-26

Thesis Planning – Data Science

June → Explore, research, and identify gap

WEEK 1–2: LITERATURE & TOPIC EXPLORATION

● Generate a longlist of 8–12 specific thesis topics
○ Cover all domains: F1 strategy, IndyCar/NASCAR race modelling, IMSA stint
planning, football pressing triggers, xG extensions. Each topic needs a
one-sentence research question.
● Survey existing academic literature
○ Search Google Scholar, arXiv, Semantic Scholar. Find applied sports analytics
theses (like Ruth Buscombe's). Note authors, methods, datasets used. Build
spreadsheet: topic, paper, method, gap.

● Audit all available public datasets
○ FastF1 (telemetry, laps, weather), Ergast/OpenF1 (historical F1), Pitwall, Kaggle
motorsport sets, FBref, StatsBomb open data, Understat. Note what requires
scraping vs API vs license.

● Identify what ML has already been built publicly
○ Search GitHub for repos on each topic. Thesis must sit in the gap between
academia and public work.

WEEK 3–4: SHORTLIST AND FIRST OUTREACH

● Cut longlist to 2–3 shortlisted topics
○ Each must pass: (1) genuine literature gap, (2) available dataset, (3) no identical
public repo, (4) clear ML component: classification, regression, time-series, or RL
for strategy.

● Define ML approach for each shortlisted topic
○ What model type? What features? What would "good performance" look like?
Writing this forces you to spot data problems early: missing variables,
imbalanced classes, temporal leakage.
● Begin LinkedIn outreach to industry professionals

○ Message 10–15 data/performance analysts at F1 teams, IndyCar/NASCAR
engineers, football analytics leads. Short note: student, 15-min chat, thesis
validity question.
○ Motorsport Analytics Discord, r/formula1 analytics threads, Optajoe / StatsBomb
Twitter/X community. Follow people sharing open analysis.

July → Validate, build, and locktopic
WEEK 1–2: INDUSTRY VALIDATION

● Conduct industry validation conversations
○ In outreach calls, ask: "Is this a real problem teams try to solve?" and "What data
do teams have that isn't public?" Their answers shape framing, limitations
section, and acknowledgements.
○ Get sign-off on scope, ambition, and method. Clarify if they support a
public-facing output alongside the academic submission. Agree on a check-in
cadence for the semester.
● Scope public-facing deliverable
○ Beyond the academic PDF: what could a team analyst or journalist actually use?
A dashboard? A clean GitHub repo with docs? A blog post series? Define it now
so the thesis is written with dual audiences in mind.

● Check for new papers on shortlisted topics
○ arXiv cs.LG, cs.AI: sports analytics papers drop constantly.

WEEK 3–4: DATA INFRASTRUCTURE & BASELINE

● Finalise thesis topic
○ One research question. One primary dataset. One core ML method. Write it as a
single falsifiable sentence. Run it by Mike and at least one industry contact
before locking.
● Build full data pipeline
○ Collect, clean, and store primary dataset in a reproducible Python pipeline.
Exploratory data analysis: distributions, correlations, missing data. Document
every transformation: the methods chapter depends on it.

● Run a baseline ML model
○ Logistic regression, random forest, or simple LSTM depending on approach.
Baseline performance tells if the signal exists and features make sense.
Document it: this becomes a results benchmark.

● Lockdatabase / primary data source
○ Decide: which dataset is primary, which is supplementary? Are there licensing or
publication restrictions? Switching datasets mid-thesis is one of the most
common causes of delays.

August → Prepare to hit the ground running at semester start
WEEK 1–2: PROPOSAL AND WRITING SETUP

● Write a 2–4 page thesis proposal
○ Sections: research question, literature gap (with citations), methodology
overview, dataset description, expected contribution, and semester timeline. This
becomes the skeleton of the introduction chapter.

● Build annotated bibliography
○ Collect 25–35 key papers. Write 3–5 sentence annotations on each: what they
did, what method, what gap they leave. Organise by theme: strategy modelling,
ML in sport, simulation, domain-specific. Saves weeks in semester.

● Set up writing and version-control environment
○ LaTeX or Word with Zotero/Mendeley for references. Git repo for code and data
scripts. Folder structure for chapters, figures, data, models. Establish a weekly
backup habit before semester pressure hits.

● Draft chapter structure
○ Typical: Abstract, Introduction, Literature Review, Methodology, Data & Features,
Model & Results, Discussion, Conclusion, Appendices. Map which summer work
feeds which chapter: nothing done this summer should be wasted.

WEEK 3–4: FINAL CHECKS

● Do a final novelty and originality check

○ One last targeted search on exact topic. arXiv, GitHub, Google Scholar. If
something identical has appeared in the past two months: you have time to
adjust framing or add a comparative angle.
● Refine baseline model and document findings
○ Improve on the July baseline if time allows. Write up what you found in plain
language: this is practice for the results chapter and will make the first semester
sprint much easier.
● Plan industry dissemination strategy
○ List 5–10 specific team contacts to send finished work to. Research conference
submissions: MIT Sloan Sports Analytics, StatsBomb Conference, OptaPro
Forum, Motorsport Analytics Symposium. Note deadlines.

● Set semester goals and weekly schedule
○ Block thesis writing time in the semester calendar before other commitments fill
it. Define what "done" looks like for each chapter. Share the plan with the
supervisor so they can hold you to it.

● Do one final supervisor check-in
○ Present proposal, baseline result, and semester plan. Get formal approval to
proceed. Confirm submission deadline, word count, formatting requirements, and
whether a public repo counts as supplementary material.
