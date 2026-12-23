# Red Case File rebuild kit

Ground-up rebuilds of the Weekly Case File (WCF) cases. Cases 001-006 are done and locked.

## Setup in a fresh session
    cd rebuild && npm install --silent && pip install --break-system-packages -q qrcode pillow
Lora is a system font. Playwright + Chromium are preinstalled.

## Build a case
Run everything from inside rebuild/ (lib.py loads fonts from ./node_modules). Copy a template
(templates/wcf011_false_hem.py is the newest; run it from rebuild/ as `python3 templates/<file>.py`) to rebuild/c.py, edit CN, the content and the output names, then run `python3 c.py`.
When a case is approved, save its script as templates/wcfNNN_<slug>.py so the next run can reuse it.
The script prints the content height of every page: each must be under 1000 (px), or text hits the footer.
Check pages visually: `pdftoppm -r 80 -png file.pdf o` then montage and view.

## Rules that every rebuild follows
- Keep the case title, setting and the teaser line that already exists in Kit (WCF-NNN Case Delivery email: subject + preview text + body).
  The teaser for case N+1 on the last case page comes from the WCF-(N+1) Case Delivery email.
- Format: cover (4 badges), assignment + 4 suspects, Files A-E (evidence), statements, accusation report
  (grid + 5 questions + 3 graduated upside-down hints as an image), next-case teaser page. Solution: 2 pages
  (killer banner, opening paragraph, 5 proof steps; "If you accused someone else"; reconstruction table; CASE STATUS: CLOSED).
- The case must never state the answer. Build it around 1-2 real deductions the reader must make
  (a clock offset, a count mismatch, a number that changes between photos, a weight difference...).
- Every suspect except the killer must be ruled out by specific evidence, and every alibi needs a source on the master clock.
- No outside knowledge needed. No weapon/poison preparation detail.
- Vary motives and deductions (see TRACKER.md). Never reuse a character first or last name from TRACKER.md.
- Then run a blind test read (a subagent reads only the case PDF, solves, then reads the solution and reports holes) and fix what it finds.
