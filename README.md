# ISSC Publication Portal

Repository for ISSC publication registration and internal scientific review.

**This is the official `LSSTISSC/Publications` repository.** It retains the existing registration-Issue entry point and adds the sandbox-tested Pull Request (PR) workflow for paper reviews, version tracking, author responses and Chair decisions.

**Important:** this repository is public. Do not upload unpublished confidential manuscripts, private referee correspondence, restricted Rubin data or personally sensitive information. For material that cannot be public, use an authorized restricted location and keep only permitted metadata/links here. The current ISSC Publication Policy governs review periods, release and attribution. GitHub technical approval is not scientific publication clearance.

## Start a publication review — authors

1. **Register the publication (existing ISSC entry point).** Open a [New Generic Publication Issue](https://github.com/LSSTISSC/Publications/issues/new?template=new-publication.md) and complete the title, corresponding and contributing authors, Host Interest Group, abstract, resources, target venue and permitted manuscript link. The Issue is a registration/coordination record, not the scientific-review thread. The Chair assigns a **Paper Handler**.
2. **Prepare the review package.** Use the [publication summary template](Publications/summary_doc_template.md). For the tested mock workflow, the author provides `summary.md`, a versioned PDF and matching reviewable Markdown; for real work, the authoritative PDF/source may be linked from an appropriate location and Markdown remains optional unless otherwise specified.
3. **Create a paper branch and Draft PR.** Make a unique branch, e.g. `review/<paper-slug>`, from `main`. Place public-safe review files in `Publications/<paper-slug>/` and open **one Draft PR** targeting `main`. Use the [New Paper PR template](.github/PULL_REQUEST_TEMPLATE/new_paper.md) (or the [New Software template](.github/PULL_REQUEST_TEMPLATE/new_software.md)); link the Issue, summary, authoritative manuscript/version, and any reviewable Markdown.
4. **Send the Draft PR URL to the Handler.** The Handler screens the intake, confirms the relevant classification, requests scientific reviewers through GitHub, records the review deadline and marks the PR ready when appropriate. Do **not** self-appoint reviewers.
5. **Respond and revise in the same PR.** Authors answer `Request:` / `Question:` / `Suggestion:` in the original discussions, commit versioned revisions on the same branch and update the summary revision log. The Handler records unresolved items, prepares a recommendation, and the Chair posts a separate dated decision.

[Detailed author handoff](AUTHOR_HANDOFF.md) · [Publication summary](Publications/summary_doc_template.md) · [Open Pull Requests](https://github.com/LSSTISSC/Publications/pulls)

## How to review a publication — scientific reviewers

Read the **scientific manuscript**, not only the registration Issue or summary. For line-specific review, open the PR's **Files changed** tab, comment on the manuscript Markdown and collect comments with **Start a review → Add review comment → Submit review**. This can reduce fragmented notifications. Use:

- **`Request:`** material scientific or procedural concern that requires a substantive response;
- **`Question:`** clarification needed to assess a claim;
- **`Suggestion:`** non-blocking improvement.

After a versioned revision, recheck each substantive request and say **Addressed**, **Partially addressed**, or **Outstanding** with reasons. A comment's 👍 count does not determine scientific priority, and GitHub's **Approve** button is not a PubCom decision.

[Complete review protocol](REVIEW_PROTOCOL.md) · [Role instructions](ROLE_INSTRUCTIONS.md)

## Paper Handler and Chair

The **Paper Handler** verifies metadata, classifications, reviewer coverage and conflicts, sets deadlines, requests reviewers, tracks discussions and records any outstanding scientific evidence. The Handler posts a written recommendation. The **PubCom Chair** posts a separate dated decision. Public and confidential records must be separated appropriately. No missing reviewer response should be interpreted as approval.

The label taxonomy is defined in [`.github/labels.yml`](.github/labels.yml). The [label synchronization GitHub Action](.github/workflows/labels.yml) manages repository labels on updates to `main` and by manual dispatch, preserving unrelated existing labels. Apply **one current status** label to each review; category, class and timeline labels are separate.

## Existing ISSC publication materials

- [New Generic Publication Issue](https://github.com/LSSTISSC/Publications/issues/new?template=new-publication.md) — existing registration channel, now linked to the review PR.
- [Publication summary template](Publications/summary_doc_template.md) — preserves the original author, Interest Group, venue, abstract and resource fields with version and review tracking added.
- [Paper PR template](.github/PULL_REQUEST_TEMPLATE/new_paper.md) and [Software PR template](.github/PULL_REQUEST_TEMPLATE/new_software.md) — preserve separate submission types.
- [Publication Policy draft (existing reference)](https://docs.google.com/document/d/1PsDs8sJLOt4GiEfFxxnZVczIcq_kwj49673jGTnoYo4/edit?usp=sharing) — existing resource; check the current approved policy before an actual release.

## Training and examples

The ten-working-day [asynchronous exercise guide](ASYNC_EXERCISE_GUIDE.md), [runbook](EXERCISE_RUNBOOK.md), and [debrief checklist](DEBRIEF_CHECKLIST.md) document a **fictional, compressed test**, not the formal ISSC review timeline. The [original working PubCom sandbox](https://github.com/lionandjelka/pubcom-sandbox-test) remains an independent training reference; mock PRs and fictional manuscripts do not need to be copied into this official repository. For complex manuscripts, see the optional [LaTeX/PDF → Markdown conversion guide](CONVERT_TO_MARKDOWN.md).
