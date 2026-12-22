# Group 4 Practice: question feed

Extra questions for the Group 4 Practice study app (TNPSC Group 4, exam on 10 January 2027).
The app reads `feed/index.json` once a day and downloads any file it has not seen.

## Folders

    feed/index.json            list of all files (made by tools/build_index.py; do not edit by hand)
    feed/ca-YYYY-MM-DD.json    current-affairs questions written on that day
    tools/build_index.py       checks every question and rewrites the index
    tools/make_ca_*.py         the script that wrote each day's file

## Add questions

1. Put a new file in `feed/` (same shape as the others).
2. Run `python3 tools/build_index.py`. It stops if a question is malformed.
3. Commit and push. The app picks it up within a few minutes.

To correct a question, edit its file and run the index script again; the file's `rev` goes up and the app downloads it again.
To withdraw a file, delete it and run the index script.

## Current-affairs questions

Written for this app. Each one carries `ref` (where the fact was reported) and `d` (the date the fact was correct).
A fact is used only when at least two news sources agree. These are study aids without any warranty; check doubtful ones.

Licence for the questions written here: Creative Commons Attribution 4.0 (CC BY 4.0).

## Official past papers

`feed/of-*.json` hold questions read from TNPSC's own scanned papers (Group 4 2012, 2016, 2018, 2019 and VAO 2016).
The answer is the tick printed in the official paper; for 2016 (General Studies), 2018 and 2019 it was also compared with
the final key in `tools/official_keys.json`, and questions for which TNPSC gave marks to everyone were left out.
`tools/make_official.py <folder>` rebuilds these files from the transcribed parts. The wording belongs to TNPSC.

## Extra Tamil practice

`feed/xp-tamil-*.json` hold 2,644 Tamil questions (mostly grammar) taken from a privately circulated study guide,
"தமிழ் PYQ-10000 Q&A". They are not past-paper questions, whatever the guide's own labels say: none of its
"Group 4" or "VAO" questions were found in the real papers. Of the guide's 7,800 questions, repeats and broken
items were removed, and each remaining answer was worked out a second time without looking at the guide's answer;
only questions where both agreed are here. The wording belongs to the guide's author and is not covered by the
licence above. No Tamil teacher has read them; report a doubtful one in the app.

## The app on a phone

`app/index.html` is a copy of the study app. With GitHub Pages switched on for this repository
(Settings → Pages → Deploy from a branch → main, / (root)) it opens at
https://dharakes0712.github.io/sturdy-carnival/app/ . Progress is kept separately in each browser.
