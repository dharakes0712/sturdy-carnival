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
