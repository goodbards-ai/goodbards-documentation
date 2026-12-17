# Documentation style guide

These docs are for **customers using GoodBards** — marketers, not engineers.
Everything below exists to keep 40+ pages sounding like one person wrote them.

## Who you are writing for

A marketing manager at an agency or mid-market company. They are smart, busy,
and not technical. They want to finish a task, not understand the system.

- Write **you**, not "the user".
- Use the words the UI uses. If the button says **Launch a Tactic**, never call
  it "initiating a tactic workflow".
- No internal vocabulary: no *tenant*, *sub-tenant*, *UID*, *endpoint*,
  *connector config*, *asset entity*. Say *your company*, *account*, *link*.
- Cut every sentence that does not help them finish the task.

## Page shape

Every feature page follows the same four headings, in this order:

| Heading | What goes in it |
| --- | --- |
| **What it's for** | 2–3 sentences on the problem it solves. |
| **Before you start** | Prerequisites. Delete the section if there are none. |
| **How to <task>** | Numbered steps matching the UI exactly. |
| **Good to know** | Limits, gotchas, and mistakes people actually make. |

Readers navigate by pattern. Do not invent new section names.

### Writing steps

- One action per numbered step.
- Bold every UI label exactly as it appears: choose **Save**, not click save.
- Say where things are: "In the sidebar, choose **Audience → Contacts**."
- Stop at the outcome: "Your contacts appear in the list."

## Screenshots

Screenshots carry more weight than prose for this audience, so they must look
consistent. The agreed convention:

| Setting | Value |
| --- | --- |
| Tenant | **Demo tenant only.** Never real customer data — this site is public. |
| Theme | **Light** |
| Viewport | **1440 × 900** |
| Format | PNG, saved to `docs/img/screenshots/<page-name>.png` |

Rules:

- **Never** screenshot a real customer's account. Names, email addresses,
  company names and metrics from a live tenant must not appear. PDPA applies.
- **Show as much as you can.** Readers get lost in text and find their way with
  pictures: add a screenshot for every screen, tab, dialog and menu the page
  talks about, and for every step where the reader has to find something.
  Place it right under the sentence or step it shows. When in doubt, add one.
- A small crop of one card or one dialog is often better than a full screen:
  the reader sees at once what to look for.
- **Keep the text inside screenshots the same size from one picture to the
  next.** A crop is stretched to the full column unless you give it a width,
  which makes a small dialog look huge. Set the width as a share of the column,
  from how wide the part you captured is in the app (in browser pixels, not
  the file's pixels, which are doubled on a Retina screen):

    | Captured width in the app | Width to set |
    | --- | --- |
    | 960 px or more (a full screen or wide card) | none (full column) |
    | 800–960 px | `{ width="80%" }` |
    | 660–800 px | `{ width="65%" }` |
    | 540–660 px | `{ width="50%" }` |
    | 420–540 px (a dialog) | `{ width="40%" }` |
    | 300–420 px (a card, a small menu) | `{ width="30%" }` |
    | under 300 px | `{ width="25%" }` |

    Always a percentage, never pixels: on a phone every screenshot takes the
    full width anyway.
- Capture the relevant panel, not the whole desktop. Crop out the top bar: it
  shows the signed-in person's name and photo.
- Always write real alt text: `![The Contacts list with a segment applied](...)`.
  Screen-reader users and broken-image fallbacks both depend on it.
- Re-capture when the UI changes. A stale screenshot is worse than none.
- Every screenshot opens full size when clicked (glightbox). To opt one out, add
  `{ .no-lightbox }` after it.

### Animated GIFs

Use a GIF only when the movement *is* the instruction: dragging, an editor
interaction, a sequence a still image cannot show (for example inserting a field
in the email editor). Everything else stays a PNG.

- Same rules as screenshots: demo tenant, light theme, the panel only.
- Short: one action, under 10 seconds, no idle frames at the start or end.
- Under 2 MB. Save to `docs/img/gifs/<page-name>-<action>.gif`.
- Alt text says what happens: `![Choosing Attendee name from Insert field…](...)`.

## Admonitions

Use them whenever a fact must not be missed: a reader who skims the page should
still read every box. Give each a title that states the point, and pick the type
by what it does for the reader:

| Type | Use it for |
| --- | --- |
| `abstract` | **In short**: the answer in a few lines or a small table, at the top of a long section. |
| `info` | How GoodBards behaves on its own (what is automatic, what never happens). |
| `note` | A condition or an exception to what the text just said. |
| `tip` | A better or faster way to do it. |
| `warning` | Something that cannot be undone, loses data, or has a legal side (consent, PDPA). |

```markdown
!!! tip "Save time"
    Duplicate last month's campaign instead of starting over.

!!! warning "This cannot be undone"
    Deleting a segment does not delete its contacts, but the segment is gone.
```

Keep each box short (five lines at most), never put two boxes of the same type
one after the other, and keep the steps themselves outside the boxes.

## Before you commit

Run the build locally and make sure it is clean:

```bash
pip install -r requirements.txt
mkdocs serve          # preview at http://127.0.0.1:8000
mkdocs build --strict # fails on broken links
```

`--strict` is what CI should eventually enforce. Do not add a page to `nav:` in
`mkdocs.yml` until the file exists, or the build breaks.

## API reference

`docs/api/openapi.json` is the public copy of the backend's OpenAPI spec: the
workspace endpoints a USER may call, nothing from platform administration. The
backend does not serve its spec on LIVE. Regenerate the file after a backend
release that adds or changes endpoints:

```bash
# in the backend checkout, on the released commit
mvn -o -pl web-api -am package -DskipTests \
    -Dquarkus.smallrye-openapi.store-schema-directory=/tmp/gb-openapi
# here
python3 scripts/export_public_openapi.py /tmp/gb-openapi/openapi.json docs/api/openapi.json --version <release>
python3 -m unittest discover -s scripts   # tests of the filter
```

The script refuses to write the file if an administration path gets through,
or if the spec would break generated clients. The page itself is
`docs/overrides/api-reference.html` (Scalar, pinned version).

## Publishing

Pushing to `main` builds and publishes to <https://docs.goodbards.ai/>
automatically. It takes about a minute. If your change is not live after that,
check the **Actions** tab before assuming DNS.
