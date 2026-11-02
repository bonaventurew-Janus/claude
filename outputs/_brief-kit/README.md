# Janus brief kit

Builds Janus-branded A4 PDFs from markdown. Used by the daily meeting-brief scheduled task.

    python3 build.py <in.md> <out.html> "<KICKER>" "<subline>"
    node render.js <out.html> <out.pdf> "<RUNNING HEADER LABEL>"

Needs: python3 + markdown, Node + Playwright (Chromium), Poppins and Inter fonts.
Markdown conventions: "# Title: <date>" first line; "## HH:MM-HH:MM - Title" per meeting; "---" between sections;
label lines (e.g. "Talking points") followed by bullet lists; status cells "On track / At risk / Off track / No date / Done" become pills.
