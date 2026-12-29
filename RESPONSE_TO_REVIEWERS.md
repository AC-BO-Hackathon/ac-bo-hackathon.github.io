# Response to Reviewers

**Manuscript:** DD-ART-06-2026-000353, *Bayesian Optimization Hackathon for Chemistry and Materials*

## Referee 1

> The manuscript reports the organization and outputs of the AC-BO Hackathon 2024, a two-day virtual
> event focused on Bayesian optimization for chemistry and materials. I view the event itself as a
> valuable community effort. [...] This is a meaningful contribution to the community, especially
> because practical examples and reusable code for Bayesian optimization in chemistry and materials
> remain scattered across different packages and application domains.
>
> A particular strength of the manuscript is the open-resource aspect. [...]

Thank you!

> However, I think the manuscript would be significantly strengthened by adding more synthesis rather
> than only listing individual project summaries. First, the authors should summarize the
> organizational lessons learned from running the hackathon. For example, what worked well in terms
> of pre-event tutorials, GitHub classroom assignments, virtual collaboration tools, team formation,
> project scoping, judging, mentoring, and post-event archiving? What did not work well? What would
> the organizers change in a future event?

Added as Lessons Learned, Organizational lessons (Section V.A, pages 19 and 20).

> Second, the authors should synthesize the scientific lessons from the project outcomes. [...] I
> encourage the authors to add a section summarizing the observed pros and cons of BO across the
> projects. For example, the paper could discuss where BO performed well [...]. It should also
> discuss limitations identified by the projects, such as sensitivity to molecular representation,
> kernel choice, warm-start data, noisy observations, high-dimensional search spaces, batch-size
> selection, acquisition-function optimization, computational overhead, and reproducibility of
> benchmark comparisons.

Added as Lessons Learned, Scientific lessons (Section V.B, page 20), covering both identified strengths and limitations,
each tied to the projects that showed it.

> Third, the authors should add a forward-looking section on future opportunities for Bayesian
> optimization in materials discovery. [...] Possible topics include BO for autonomous laboratories,
> multi-fidelity optimization, uncertainty-aware experimental planning, foundation-model-assisted BO,
> preference-based BO, multi-objective materials design, robust BO under noisy experimental data,
> benchmark development, and domain-specific BO tools for synthesis and processing optimization.

Added as Future Opportunities (Section VII, page 21); its two paragraphs cover each direction
listed.

> I also recommend that the authors provide a more systematic evaluation of the 45 project outputs.
> It would be helpful to classify projects into categories such as mature software, benchmark
> datasets, tutorials, application demonstrations, and preliminary concepts. A table reporting code
> availability, licensing, documentation, reproducibility, dependency status, and maintenance plans
> would strengthen the resource value of the paper.

Added as Cross-Project Synthesis (Section IV, pages 18 and 19): the classification in Table IV
(page 19), discussed in the section's second paragraph; license counts in Table V (page 19), discussed
in the fourth paragraph; per-project categories in ESI Table S1, and each project's license, README,
dependency files and last update in ESI Table S2.

> Overall, I find the manuscript valuable as a community-resource and open-science contribution. [...]
> I recommend major revision to add a stronger synthesis of organizational lessons, scientific
> lessons from the BO applications, limitations revealed by the project outcomes, and future
> opportunities for Bayesian optimization in chemistry and materials.

Addressed by the new sections (Sections IV to VII, pages 18 to 21): Cross-Project Synthesis,
Lessons Learned, Post-hackathon Outcomes, and Future Opportunities.

---

## Referee 2

> This paper summarizes the findings arising from the organization of a hackaton on BO methods
> applied to chemistry and materials science. I believe that there is a lot of value in presenting
> the details on how the hackaton was organized [...]. Other novel aspects such as the method used
> for evaluating the teams to select the best ones are also state-of-the-art and are worthy of
> dissemination.

Thank you!

> My only recommendation is for the authors to present a meta-analysis of the different projects,
> beyond summary listings of the project titles and the description of the individual projects. For
> example, were there commonalities/differences in the way different teams approach their problems?

Added as Cross-Project Synthesis (Section IV, pages 18 and 19). Commonalities and differences in how
teams approached their problems are in its last paragraph (page 19).

> Does the level of prior expertise impact the outcomes?

We did not explore this; however, the mix of participant backgrounds is noted in the last paragraph of Cross-Project Synthesis
(Section IV, page 19).

> Are there follow up studies to see whether participants are applying BO methods in their own
> research? What was the ultimate gain from the hackaton? increased awareness? increased
> understanding of the methods? more interactions across many groups?

This was very interesting for us. We looked at this and found a number of examples. These are now described in Post-hackathon Outcomes (Section VI, pages 20 and 21).

> While I would not expect the authors to address all the items presented above, it would be very
> useful to have a reflective component to the paper and at least some discussion on lessons learned.

Added as Lessons Learned (Section V, pages 19 and 20).

---

## Referee 3

> Bayesian Optimization Hackathon for Chemistry and Materials documents a community output of the
> AC-BO Hackathon in 2024. [...] This article is interestingly documented. In fact, I really enjoyed
> it as a reader, because it gives many use cases (with code!) where BO may be useful.

Thank you!

> Although the article discusses each project individually and gives a good notion of what each
> project attempted to do / did, this reviewer finds the listing of projects to end a bit abruptly.
> It would be nice if some takeaways from the hackathon are produced at the end:

The manuscript no longer ends with the project listing: Cross-Project Synthesis (Section IV, pages
18 and 19), Lessons Learned (Section V, pages 19 and 20), Post-hackathon Outcomes (Section VI, pages
20 and 21), and Future Opportunities (Section VII, page 21) follow it.

> 1. are there agreed upon frameworks that work better for specific tasks (i.e. with noisy data or
> less noisy data)?

The projects support only a narrow observation: in the one direct test (project 23), a noise-aware
Gaussian process beat a fixed-noise one in 15 of 16 settings, more clearly as noise grew (Section V.B,
second paragraph, page 20).

> 2. Are BO tools going to be easily deployable in experimental data settings (the hackathon seems to
> imply that it will!).

Addressed in the last paragraph of Lessons Learned, Scientific lessons (Section V.B, page 20) and
in the second paragraph of Future Opportunities (Section VII, page 21), which cites graphical and
web-based BO interfaces.

> 3. Where is it useful to use Bayesian Optimization vs. where did end users find little utility?

Project-anchored examples are in the first two paragraphs of Lessons Learned, Scientific lessons
(Section V.B, page 20); without a participant survey we do not generalize beyond them, but we also added a note stating that we would like to do a survey for similar events in the future.

> However, this reviewer also commends the fantastic effort in making everyone's data and code
> publicly available.

Thank you!

---

## Referee 4 (Data review)

> The authors summarize the results of a Hackathon focusing on Bayesian optimization algorithms,
> benchmark development, tutorialization, and problem definition [...]. While many of the projects
> which came from this event may not, in terms of their data and code, adhere to the standards of
> Digital Discovery, this summary report generally does.

The items are addressed below.

### Major comments

> 1. The main text skips project 14, 19, 23, 29, 34, and 42. Can the authors indicate why these
> projects were withheld and update the introductory statement "This section provides a comprehensive
> summary and highlights the key findings from all project submissions" to reflect these omissions?

Not withheld: these six teams did not submit the closing video the summarization pipeline ran on.
Their summaries were written from the teams' project pages and public project outputs and added back
for completeness; see the opening paragraph of Projects' Key Findings (Section III, page 8). All 45
projects now appear in the text (pages 8 to 18) and in Table III (pages 7 and 8).

> 1a. For example, a reader would likely want to know more about the first- and second-place winners
> (projects 23 and 34).

Projects 23 and 34 now have full summaries in Projects' Key Findings (pages 13 and 16), each
noting its award.

> 2. Many of the code repositories do not provide adequate module requirement. (Projects 2–8, 10–16,
> 18, 20, 22–24, 26, 28, 33, & 38–41.) As this work is spotlighting contributions rather than
> presenting code as part of its research workflow, the Journal requirements for code repository
> metadata may not apply.

Noted. The aggregate finding is reported in the fourth paragraph of Cross-Project Synthesis
(Section IV, page 19), and each repository's dependency files are listed in ESI Table S2.

> 3. There are some projects for which the dataset used is not clear. (Projects 6, 19–21, 29, 30, 31,
> 36, 37, 40, 42, & 45; project 15 provides the dataset, but it is buried within the code
> repository.)

Each flagged summary now names its data source with a citation, or states that the data came from a
simulator, synthetic test functions or the team's own measurements, or that none were used (Section
III, pages 9 to 18). A data-provenance paragraph summarizes the patterns (Section IV, fifth
paragraph, page 19).

> 4. Can the rubric used for evaluating projects be included in the supplemental materials?

There was no numeric rubric: judges answered Gavel's holistic pairwise question, effectively "which
of these two projects is better?". This is now stated in the fifth paragraph of Hackathon Details
and Setup (Section II, page 3).

> 5. The workflow for transcribing and analyzing the projects is not reproducible at its current
> level of detail. Furthermore, the claim that this approach provides a structured and objective
> assessment of the submissions is not supported by any evidence or reference to prior works.

Addressed in the opening paragraph of Projects' Key Findings (Section III, page 8), which now gives
the model, its temperature and the generation date; the raw and edited summaries are archived (Data
availability, page 21). The objective-assessment claim has been withdrawn.

### Tables and figures

> 6. Figure 2: The black text which falls above the map can be difficult to read.

Fixed: a thin white outline now surrounds the histogram labels and titles. See Figure 2 (page 5).

> 7. Table 1 spans two pages but contains no entries on the second page.

Fixed: the project table (now Table III, pages 7 and 8) breaks cleanly with entries on every page.

> 9. Figure 3: The caption contains a statement on preprint server policies which should be updated to
> adhere to Digital Discovery's polices.

Fixed: the caption now states the actual reason for the blurring. See Figure 3 (page 5).

> 11. Table 2: The "Prize" header is marked for a footnote that is not present.

Fixed: the explanation is folded into the caption and the header carries no marker. The rankings
table is now referenced from the community-judging paragraph in Hackathon Details and Setup
(Section II, fifth paragraph, page 3) and appears as Table I (page 4).

> 13. Figures 4 & 5: Were participants informed that their names and commentary may be made public
> prior to joining the event?

Participants were not asked in advance about publishing their display names, so the names are now
pixelated throughout the keynote room panel in Figure 4 and in Figure 5 (both on page 6), and each
caption states this. The names still legible in Figure 4's other panels are those of co-authors.

### Minor comments

> 11. The use of project title headings as links to videos (hosted on YouTube) does not adhere to
> transparent hyperlink standards and is inaccessible on paper copies. In addition, these hyperlinks
> are redundant with the links already provided in Table 1.

Changed to plain text throughout the summary headings (Section III, pages 8 to 18); the links
remain in Table III (pages 7 and 8), and ESI Table S3 prints the full URL behind each of its icons.
Papers named in Post-hackathon Outcomes are now numbered references rather than links (Section VI,
second paragraph, page 21), and the website links in the Table II, Figure 3 and Figure 4 captions are
printed as URLs.

> 13a. Project 40 has been migrated from the github listed on its project page to the repo listed in
> the Zenodo metadata file.
> 13b. Projects 33 and 34 do not have github links on their project pages despite having links in the
> Zenodo metadata file.

Fixed on the project pages and in Table III (pages 7 and 8).

> 13. Typographical errors in the Acknowledgement section, around the header for Project 3, and in the
> Author Contributions section. ("Ryan-Rhys Gri ths", "Jakub LÆla", "Can zkan", "Adrian o†i¢",
> "Je rey Watchorn", and potentially others.) Multiple ligatures appear to have been deleted ("fi",
> "ff", etc.).

Fixed: the PDF now maps every glyph to Unicode and sets accented letters as single characters, so
these names extract and copy correctly (Acknowledgements, pages 21 and 22; the Project 3 heading,
page 8).
The separate author contributions statement was regenerated and checked the same way.

### Data reviewer checklist

Noted. The scripts behind Tables III and V, the project summaries and the figure preparation, and
the raw AI-drafted summaries, are in the repository listed under Data availability (page 21).

---

## Other changes

- At their request, Jiale Shi and Dandan Tang are no longer authors.
- The Acknowledgements declare the generative AI tools used, with model names and dates (page 22).
- References were checked against Crossref: wrong DOIs and author lists corrected, missing DOIs
  added, duplicate entries merged, and preprints since published cited in their published form.
- Table I's ninth-place entry is project 45 (it said 43); Table V was rechecked in November 2026;
  and Table III's link for project 15 now points to its own repository.
- Project 22's repository is no longer available, so Table III (page 7) and ESI Tables S2 and S3
  say so instead of linking it.
- Project 43 also had no video, so Section III now counts seven such projects, and each of their
  summaries says so.
- Participants came from five continents, not four: Fig. 2 includes Algeria, Ghana and Australia.
- Data availability follows Conflicts of interest, lists the material behind each analysis, and
  cites the new version of the Zenodo archive of the project code, 10.5281/zenodo.25766339
  (page 21).
- The ESI is now a single document: the Zenodo record's summary of all 45 projects, followed by
  ESI Tables S1 to S3.
