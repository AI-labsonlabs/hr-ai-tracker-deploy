# HR AI Tracker editorial rules

- Always use the present tense to describe employer processes in “How it works” and weekly briefs. Apply it consistently across all employers, including headings, steps, summaries, comparisons, and takeaways.
- Describe what the source documents. For historical examples, use wording such as “In the process Shinhan Bank describes, AI assesses each candidate.” Keep the source date in the citation or case details. Avoid implying that an older report confirms ongoing use.
- Write exactly three steps for each “How it works” example. Limit each step heading to 28 characters and its description to 64 characters, including spaces and punctuation. Keep the action clear and put supporting detail in the brief. Never truncate the text to fit.
- End each workflow with a documented action or result.
- Lead featured cases, field notes, and briefs with the documented action or result. State the population, time period, pilot status, and what a metric counts when relevant. Omit lists of missing metrics and commentary about what a source leaves out. Keep qualifications that materially change the meaning of a claim.
- Use the Oxford comma in lists of three or more throughout the site.

Before publishing, read the employer examples together and check that the tense stays consistent when switching companies and opening the full brief.

Check every employer tab on desktop and mobile, including with enlarged text. The panel must fit the longest example at each screen width. Switching employers must keep the steps, case link, and surrounding content in place without clipping text.

## AI evidence

- Use **Confirmed AI use** and **HR technology** as the public browse categories. Keep the underlying research stages and state the scope of a pilot or rollout. A technology record can document software use without making a claim about AI.
- A specific HR task performed with AI qualifies, including a documented pilot. For pilots, set `pilotTaskConfirmed` only after checking the task. For explicit adoption of a named HR AI product without task detail, use the existing `adoptionOnly` rule. Never infer use from access, account activity, a product name, or a plan. Never infer the AI tool from its parent platform.
- Use a job posting as evidence when it documents work already underway. Retain plans to build or launch as research leads outside the public site. Avoid standalone job listings and duplicate cases.
- Before publishing, verify that the two case totals add up to all reviewed cases, that access alone never counts as use, and that comparisons follow the same rules.

## Results in case descriptions

- Identify whose result it is. Make the employer, team, or participant group the subject of a result or name it alongside the figure. A vendor can publish a figure about one customer. Avoid phrasing that turns it into a total across all customers or suggests the employer made the claim.
- For example, “Bayer’s HR specialists use ServiceNow Now Assist to summarize case histories and chats, generating more than 350 case summaries each week worldwide.”
- Keep the measured population, time period, qualifiers, and comparison clear. Distinguish estimates, surveys, and broader rollout results from measured task outcomes. Retain attribution when it matters, especially for projections. Never narrow an aggregate to one employer or task.
- Apply these rules to the full record, result notes, employer and function descriptions, In practice highlights, and briefs. Read each shortened version on its own.
- Before publishing, run `python3 scripts/check_result_scope.py index.html` and resolve flags against the evidence. This check catches common reporting phrases. Manually review new and changed descriptions for scope and attribution as well.
