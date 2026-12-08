# Human check of validation labels (Mohammad, about 1 hour)

1. Read `RUBRIC.md`. Do not open the key file, and do not look at the labels in the repository, until step 3.
2. Fill the label column of `rating_sheet.csv` (50 items; open each commit URL to check the claim). Save as CSV.
3. Run `python3 score.py`. Keep a copy of your sheet as it was before scoring.
4. In Overleaf, at the top of `main.tex`, replace the red `XX` and `X.XX` with the "Four labels" figures
   (`\humanagree` and `\humankappa`). That updates the abstract, evaluation and threats text.
5. Look at each disagreement:
   - borderline judgement: keep the current results;
   - a clear error in an AI label: tell Larry before changing numbers, because the abstract, confidence
     intervals, tables IV-VI and conclusion depend on it;
   - kappa below about 0.6: report it as it is and talk to Larry before submitting.
6. Recompile. Check that no red text remains and that the paper is still 6 pages or fewer.
7. Add your filled sheet to the repository with `evaluation_additions`.

If the deadline arrives before the rating is done, change `\humandonetrue` to `\humandonefalse`;
the paper then states that no human has checked the labels.

You are an author and have seen the tool's output before, so the paper says "one author", not
"independent rater". Reviewer 1 asked for an independent rater; this only partly meets that.
