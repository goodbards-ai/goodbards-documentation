# Calendar

Everything you have planned, across every channel, on one timeline.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#campaigns/calendar){ .md-button }

## What it's for

Marketing goes wrong in the gaps: two emails on the same morning, a campaign that
quietly has nothing scheduled for three weeks, a launch post that clashes with a
public holiday. The calendar shows all of it together so you can see those
problems before your audience does.

!!! info "It fills itself"
    Anything scheduled (social posts, emails, events, campaign tactics) appears
    here automatically. You do not maintain it separately.

## How to read your calendar

1. In the sidebar, choose **Marketing → Calendar**, or the Calendar icon in the
   top bar.
2. Switch between **Week**, **Month** and **Year** depending on how far ahead you
   are looking.
3. Use the arrows beside the date range to move through time.

![The marketing calendar in Month view, with a campaigns list on the left and scheduled items on each day](../../img/screenshots/calendar.png)

The header tells you what is in view, for example *August 2026, 5 events*.

## The campaigns panel

Down the left is every campaign overlapping the period you are viewing, each
with its status, objective, date range and how many tactics it contains.

Each campaign has a coloured dot, and that colour is how its items appear in the
grid, so you can see at a glance which campaign is driving a busy week.

!!! note "Showing 5 out of 6 campaigns"
    The panel says how many campaigns it is displaying. If that number is lower
    than your total, some are filtered out: check **Filter** before concluding
    something is missing.

## Days with more than fits

A day with several items shows the first few and then **+ 3 more**. Choose that
to see everything scheduled for the day.

## Opening an item

Choose any item to see it in a side panel: its status, network, date and time,
objective and campaign, and the content itself.

![An Instagram post opened from the calendar: Published, October 8 at 7:45 PM, objective customer retention, the Festive Gifting Guide campaign, and its text](../../img/screenshots/calendar-item.png){ width="50%" }

## How to add your own entry

Choose **Create Event**, then pick its type:

- **Event**: something to remember, such as a trade show or a sale weekend.
  Give it a title, a colour, the start and end (or **All day**), and a
  description.
- **Blackout**: time when nothing should go out, such as a public holiday, a
  crisis, or every morning before nine. See [Blackouts](#blackouts) below.

![Create Event or Blackout: the type, colour, title, description, start and end, and All day](../../img/screenshots/calendar-create.png){ width="40%" }

## Blackouts

A blackout closes time on your calendar. It has no colour of its own: the closed
days or hours are shaded, with the blackout's name.

What a blackout does:

- The times recommended for a social post skip it. See
  [How the recommended times are chosen](../social-media/social-post.md#how-the-recommended-times-are-chosen).
- Scheduling a post or an email inside it by hand shows a **Check this time**
  warning that names the blackout. You can still keep your time.
- An AI agent, or Claude connected to GoodBards, does not schedule inside it.

!!! warning "A blackout never stops or moves a send"
    What is already scheduled inside a blackout still goes out. When you save a
    blackout, GoodBards lists the posts and emails already scheduled inside it,
    with a link to each, so that you decide what to move.

### How to create a blackout

**Before you start:** days and hours of a blackout are those of your workspace's
time zone, not of your own profile. The window shows which zone that is.

1. Choose **Create Event**, then **Blackout**. Or drag across several days on
   the calendar (or across hours in the Week view): the window opens with them
   filled in.
2. Give it a name.
3. Leave **All day** on to close full days. Switch it off to close some hours
   only, and give the start and end time.
4. Choose the days: a first day and a last day. The last day cannot be before
   the first.
5. To repeat it, choose **Every week** and tick the weekdays, or **Every few
   days** and give the number of days. Add an end date, or leave it empty for
   no end.
6. Choose **Create blackout**. If posts or emails are already scheduled inside
   it, they are listed: open each one to change its date, or leave it.

Three examples:

| You want | Set |
|---|---|
| Closed on 24, 25 and 26 December | All day on, first day 24 Dec, last day 26 Dec |
| No posts before 9:00 on weekdays | All day off, 00:00 to 09:00, Every week, Monday to Friday |
| Closed every Sunday until the end of March | All day on, Every week, Sunday, ends on 31 March |

### How to change or delete a blackout

1. Choose the day on the calendar, then the blackout in the day's list.
2. Choose **Edit** to change it, or **Delete**.
3. For a blackout that repeats, **Delete** asks what to delete: **This date
   only**, **This date and the following ones**, or **The whole series**.

!!! note "Not available"
    Monthly or yearly repeats, lists of public holidays, and blackouts for one
    channel only are not available. A blackout applies to the whole workspace.

## See your calendar in Google Calendar or Outlook

The **calendar link** shows your marketing calendar inside Google Calendar,
Outlook or Apple Calendar: campaigns, posts and emails, events, and blackouts
with their repeats. It is read-only, and it carries titles and dates only: no
contact, no content.

**Before you start:** only an administrator of the workspace can create the
link.

1. On the calendar, choose the **Calendar link** button (the link icon beside
   **Create Event**).
2. Choose **Create link**, then **Copy**.
3. Paste it in your calendar application:
    - **Google Calendar**: **Other calendars**, **+**, **From URL**.
    - **Outlook**: **Add calendar**, **Subscribe from web**.

!!! warning "The link is shown once"
    Copy it when it is created: GoodBards does not keep it and cannot show it
    again. Anyone who has the link can read the calendar without signing in, so
    share it with care.

- **Replace link** creates a new link and cuts off the old one: calendars
  subscribed with the old link stop being updated. Use it when the link went to
  somebody who should no longer see the calendar.
- **Remove link** cuts the link off without creating a new one.

!!! info "Changes take a few hours to appear"
    Google Calendar and Outlook refresh a subscribed calendar every few hours,
    when they decide to. A post you just scheduled appears there at their next
    refresh, not at once. Nothing created in Google Calendar or Outlook comes
    back to GoodBards.

## Good to know

- **Look for gaps as well as clashes.** A month with nothing in it is as much a
  problem as a day with six things.
- **Check before you schedule.** A quick look at the week you are aiming for
  avoids stacking three emails on the same morning.

- **Take a post off the schedule from here.** Open a scheduled social post and
  choose **Unschedule**: it goes back to draft in its tactic and leaves the
  calendar.

!!! note "The calendar reflects, it does not control"
    Move a post by scheduling it again from its tactic, not by dragging it here.

---

*Still stuck? [Contact support](../contact.md).*
