# Website visitors

See which pages your contacts read on your own website, before and after they
gave you their email.

## What it's for

A visitor of your website is anonymous. The day they fill in one of your
GoodBards forms, register for an event or subscribe to a list, they become a
contact, and the pages they read before are added to that contact. You see
what brought them, and CRM attribution counts each day of visits as a touch.

Nobody is guessed: a visitor is recognised only when they give their email on
one of your GoodBards pages, from the same browser.

!!! info "Plans"
    Website visitors is part of the Pro and Full plans.

## Before you start

- Access to your website's template or tag manager, to paste two lines of code.
- A cookie banner on your website, if a privacy law applies to your visitors
  (PDPA, GDPR). Your privacy policy must mention this tracking.
- To change the settings: a workspace administrator.

## Install it on your website

1. In the sidebar, choose **Audience → Website Visitors**.
2. Under **Install on your website**, choose **Copy** and paste the two lines
   on every page of your website, at the end of the head section, or once in
   your site's template or tag manager.
3. Open a page of your website. The badge turns from **Waiting for the first
   page view** to **Tracking is live** within a few seconds.

![The Website Visitors page once tracking is live: the date of the first page view, then 5 page views, 1 visitor and 1 visitor known as a contact over the last 14 days](../../img/screenshots/website-visitors.png)

## Ask for the visitor's consent

**Wait for the visitor's consent** is on by default: nothing is stored in the
visitor's browser and nothing is sent until your website tells GoodBards the
visitor accepted.

When the visitor accepts in your cookie banner, your website calls:

```js
goodbards.consent("granted");
```

When they refuse or withdraw:

```js
goodbards.consent("denied");
```

A consent given once is remembered by the visitor's browser; a refusal removes
it. Switch the setting off only if your visitors need not be asked. Websites
follow a change of this setting within a few minutes, without touching the
installed code.

## How a visitor becomes a contact

The visitor must reach one of your GoodBards pages from your website:

- **A form embedded in a page** of your website (see [Forms](../marketing/forms.md)).
- **A link on your website** to a form, an event page or a list sign-up page,
  including a GoodBards short link.

When they submit, GoodBards links their earlier visits to the contact. Nothing
changes on your forms.

Not recognised: a link opened from an email or a PDF, another device or
browser, and a form that is not a GoodBards form.

## See what a contact viewed

Open a contact. The **Website activity** card lists the pages viewed, by visit,
newest first, with the line **First recognised here** at the moment they gave
their email: what is below that line was viewed before you knew who they were.
The same card shows on the contact in the CRM.

![The Website activity card of a contact: one visit of 5 pages, two viewed after the line First recognised here and three before it](../../img/screenshots/website-visitors-contact.png){ width="60%" }

The card only shows for a contact seen on your website.

## What is kept

- The address of each page viewed, without what follows the question mark
  (campaign tags `utm_…` are kept apart), its title, the website the visitor
  came from, and whether it was a computer, a phone or a tablet.
- **Not kept:** the visitor's IP address and browser details.
- Page views are kept **90 days**, and up to **50,000 a day**; beyond that, the
  rest of the day's page views are dropped and the page says so.
- Deleting a contact deletes what they viewed.

## Replace the key

The installed code carries a key that names your workspace. It can only add
page views: it gives access to nothing. If it is misused, an administrator
chooses **Replace key**. The old code stops recording at once: install the new
one on your website.

## Good to know

- **Blocked browsers are not counted.** Visitors who block trackers or cookies
  (some browsers and extensions) send nothing. What you see is a floor, not the
  whole truth.
- **Safari forgets after 7 days.** A visitor returning later with Safari is a
  new visitor until they give their email again.
- **One browser, two people.** When a second person gives their email from the
  same browser, the pages viewed from then on go to them; what the first person
  viewed stays theirs.
- **`www` and no `www` are two websites** for the browser: a visitor who uses
  both is counted twice. Redirect one to the other.
- **In the CRM**, each day a contact visited is one touch, under the channel
  **Website**. See [Attribution](../crm/attribution.md#which-touches-count).

---

*Still stuck? [Contact support](../contact.md).*
