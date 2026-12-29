# Changelog

All notable changes to DockerDiscordControl will be documented in this file.

---

## v3.1.6 - 2026-12-29

### 🐛 The ⚠️ warning

- **A running game server that never answered its player query is shown 🟢 again, not ⚠️.**
  Some servers do not answer player queries by choice, for example V Rising with
  `"ListOnSteam": false`. That is a setting, not a fault, but DDC showed ⚠️ "Game not answering"
  for such a running container. Now the ⚠️ means "this server answered before and has stopped",
  which is the case of a hung game. A server that never answered shows 🟢 without a player count.

## v3.1.5 - 2026-12-26

### 🐛 Player counts and the ⚠️ warning

- **A Satisfactory or Palworld server is no longer shown as "Game not answering".** These games
  are read with an access token. DDC's automatic check tries only the queries that need none, so
  it found every such server silent, showed ⚠️ and never asked it, even with a token entered.
  Now a server with its token entered is asked with it, and one without a token simply shows no
  player count, without a warning.
- **A game server in a restart loop gets no final verdict mid-loop.** A container that crashed
  and was restarted every few seconds looked "running" to almost every status check, so the
  15-minute check for player counts ran on through the loop and could end in "not answering"
  or "unsupported" for good. A restart now starts that check over.

### 🔒 Image

- **sqlite comes from Alpine 3.24 again** (3.54.1-r1, with the fix for CVE-2026-119586). The
  workaround through Alpine edge from v3.1.3 is gone. expat is now 2.11.0.

## v3.1.4 - 2026-12-11

### 🐛 Saving the Containers page on larger hosts

- **The Containers page saves again on hosts with about 50 containers or more**
  ([#18](https://github.com/DockerDiscordControl/DockerDiscordControl/issues/18)). Saving answered
  "HTTP error 413" and left nothing in the log: the page sends about twenty fields per container,
  and Flask 3.1 refuses a form of more than 1000 fields before DDC sees it. The limit is now
  20,000 fields, room for about 900 containers.

## v3.1.3 - 2026-11-04

### 🔒 sqlite 3.54

- **sqlite-libs 3.54.1** replaces 3.53.4, which Docker Scout flags with CVE-2026-119586 (high).
  DDC itself never uses sqlite; the library is in the image only because Alpine's Python package
  depends on it. Alpine 3.24 does not carry 3.54 yet, so this one package comes from Alpine edge
  until it does.

## v3.1.2 - 2026-11-03

### 💝 A calmer donation appeal

- **The monthly appeal no longer pushes.** It read "The community Mech needs your help to keep
  evolving!" over nine emoji. Now it says that DDC is free and open source and a small donation
  helps keep it going, and explains the Mech as a thank-you that nothing in DDC depends on: no
  emoji, one calm colour, the Mech's state in one line. In all 40 languages.
- **The appeal says in the log where it went** ("Donation message sent to N channels"). Its
  module used a logger that dropped INFO, so the log showed only that the task had run.

### 📝 Installation guide

- The README's installation steps work as written: wiki links that landed on the wiki's home page
  are fixed, the compose file names the published image so `docker compose pull` updates it, and
  the direct Docker Hub example no longer logs everybody out at each update.

### 🔒 Updated components

- **Pillow 13.0.0** fixes two critical image-decoder flaws (CVE-2026-96639, CVE-2026-112398) and
  some forty high and medium ones.
- **Alpine 3.24.3** and Python 3.14.10 as the base; expat 2.10.0 now comes from Alpine 3.24
  itself instead of edge.
- **py-cord 2.8.1**, the first Discord library release that supports Python 3.14. A private panel
  opened as a followup is no longer mistaken for the message it answers, which after a restart
  could have deleted a public admin overview under 2.8.
- gevent 26.9.0, docker-py 7.2.0, cachetools 7.2.8, current time zone data (pytz 2026.6),
  Bootstrap 5.3.8 and Bootstrap Icons 1.13.2.
- For developers: pylint 4.0.9 or newer (CVE-2026-114608) and current GitHub actions on Node 24.

## v3.1.1 - 2026-10-10

### 💤 Stop a game server nobody plays on

- **A new watchdog state: "a game server nobody plays on".** In the auto-action editor, tick it,
  set "nobody online for (minutes)" (5 to 1440, 30 by default), tick the game servers it watches
  and choose Stop or Notify: "stop Valheim when nobody was online for 30 minutes". It saves RAM and
  CPU on servers that run empty all night.
- A server is reported once per empty stretch. Its minutes start again when somebody plays, when
  it was down, and when it was started or restarted, by hand, by a task or by DDC, so a freshly
  started server always gets the full time.
- **A player count that cannot be read counts as empty.** The editor says so when you save a rule
  for a server whose count DDC cannot read (it would be stopped that many minutes after every
  start), and it warns when the rule's cooldown is longer than the minutes (each server could then
  be stopped only once in that time).
- The rule has to name its game servers: "none ticked = all" would stop every container that has
  no players because it is not a game server. Only Stop and Notify are offered; a restart would
  bring the same empty server back.

### 👥 The overview shows a join at once

- **A changed player count redraws the overview in the same beat.** The join notice came at once,
  while the overview above it kept the old count until the channel's update interval, up to ten
  minutes later. Now every beat compares the game servers' player counts with the last one, and a
  change redraws every overview whose auto-refresh is on. A count that could not be read changes
  nothing, so a failed query does not make the overview jump.

### 🔇 A quieter log

- **A minute without a problem leaves no line at INFO.** The status beat wrote six routine lines
  every minute, among them the whole server order with every container name, twice. They are
  DEBUG now (shown with "Debug level" switched on); the beat's summary reaches the normal log
  when something failed. The log was always bounded (Docker keeps 3 x 10 MB, discord.log 6 x
  10 MB), but now it holds weeks instead of days, with the real events easy to find.

### 🔑 The donation key, checked once

- **"Validate key" knew five of six keys.** The button checked its own copy of the key list in the
  browser; the Abyss special edition key was called invalid there and accepted by the save. It now
  asks the server, which checks by the same list as the save, and a check that cannot reach the
  server says so instead of "invalid".
- **No key in the browser any more.** The copy of the list, the valid keys printed to the browser
  console, and the typed key printed on saving are gone.
- **The panel redraws itself** after a save that switches the donations on or off by key, instead
  of showing the donation and mech cards until a manual reload.

### 📋 The live-log panel, gone over

The 📋 button in a container's info panel (control channels) opens its latest log lines, only for
you. It was looked at as a whole on 2026-10-05 ("is it flawless?"), and it was not:

- **It keeps its timeout and then goes.** "Message timeout (s)" in the Advanced Settings was read
  and never used; the panel rebuilt itself every 270 seconds, never timed out, and fifteen minutes
  after opening Discord refused the next rebuild and a dead panel stayed. Now the panel lasts as
  long as set (30 to 600 s) after its last use and is deleted like every private panel.
- **A press redraws it, without a note.** 🔄 and ▶️/⏹️ each sent an extra message ("Refreshing
  logs...", "Updating...") and drew through the token of the opening press, which dies after
  fifteen minutes; from then on no button worked. Each press now redraws the panel through its own
  token.
- **Live updates end in time.** The settings allow up to 100 updates every 30 s, fifty minutes,
  far past the fifteen minutes a private panel can be edited. The live update now ends while the
  panel can still be deleted, says so, and ▶️ starts it again.
- **▶️/⏹️ brakes like 🔄.** It had no spam protection, and every ▶️ starts updates that ask Docker
  every few seconds.
- **More log in the panel.** It showed the last 1800 characters: Docker's stamp took 31 of a
  typical line, colour codes came through as noise, the cut fell inside a line. Now up to 4000
  characters of whole lines, the time as HH:MM:SS in the panel's time zone with a date line where
  the date changes, without colour codes, and "…" on top when older lines were left out.
- **One title.** "📋 <container>" stays; whether it is live, ended or still is in the footer and the
  colour. The texts shown instead of log lines are translated.
- **📥 The whole log as a file.** A new button sends the last 5000 lines as
  `<container>-<time>.log`, privately, with Docker's full stamps and without colour codes.
- **The switch names the real button.** "Enable Live Logs" was explained as "Enable /logs command
  in Discord" in all 40 languages; there is no such command.
- **The info panel around it goes too.** A container's info panel (📝 🔒 ⏰ 📋) that had been used
  stayed after its timeout: it deleted itself through a route Discord answers with 404 for a
  private message.

### 📅 No task for a date that does not exist

- **Discord offered 31 February.** After any day the month dropdown listed all twelve months. A
  yearly task for 31 February was saved and ran on 28 February without a word; a one-time one was
  refused as "in the past". Now the month dropdown offers only months that have the chosen day
  (the 31st: seven), a one-time task's year dropdown only years in which the date exists (29
  February: leap years), and "Create Task" refuses an impossible date from an older panel with
  "There is no day 31 in February". 29 February stays possible for a yearly task and runs on the
  28th in ordinary years, as in the web panel.

### 🔒 Security

- **No known vulnerability in the image.** Docker Scout flagged three high CVEs in the v3.1.0
  image: CVE-2026-85091 in zlib (fixed in Alpine 3.24's 1.3.2-r1) and CVE-2026-77214 and
  CVE-2026-102633 in expat (fixed in 2.9.0, which Alpine 3.24 does not carry yet; the image takes
  expat and libexpat 2.9.0 from Alpine edge, nothing else). The base image moves to the current
  Alpine 3.24. A Trivy scan of the new image finds nothing, in Alpine or Python packages.
- The saved config logs how many critical fields it kept, not their names (CodeQL #91: the names
  include the password hash and the token; only names were ever logged, never values).
- A test compares the footer's last word with the URL instead of using `endswith()` (CodeQL #92).

## v3.1.0 - 2026-10-05

### ✨ Restart only when nobody plays

- **A restart or stop can wait for an empty server.** Scheduled tasks and auto-actions take the
  option "only when nobody plays": the action waits until the player count is 0, at most as long
  as set (1-720 minutes, 120 by default), and then happens anyway - a daily restart stays
  guaranteed. "Restart daily at 4, but only once nobody plays, at the latest at 6."
- **A warning before it**, in the status and the control channels: "Valheim will restart in 10
  minutes". Without waiting it comes that long before the scheduled moment (for an auto-action:
  now, and the action that long later); with waiting only before the deadline, and only while
  someone still plays - an empty server needs no warning.
- **Where:** the task form and the task edit dialog in the panel, the rule editor of the
  auto-actions, and in Discord two dropdowns under the confirmation of a new restart or stop task.
- **A player count that cannot be read counts as empty** (decided with the operator). Whether it
  can be read is checked when the task or rule is saved, and the panel says so there.
- **A rule that waits says so when it fires**: "⚡ RESTART Icarus · only when nobody plays (at most
  120 min) · warning 10 min before", instead of announcing a restart that then comes hours later.
- The task list shows the options next to the schedule. Rule warnings that were saved but never
  shown (a protected container, for instance) now appear after saving.

### ✨ Who is playing, in the info display

- **Every container has an info display now**, not only the ones with a text set: the ℹ️ button
  in the status and control channels, the overview dropdown and `/info` open it for all of them.
  It shows restarts and the health check, and the text and address when they are switched on.
- **A game server names its players** there, with their time on the server where the game sends
  it (Source games such as Valheim): "👥 Players online: 3/10 · Anna · 1 h 20 min". Minecraft
  sends at most twelve names, the rest is counted as "+k more". Some games count players without
  naming them (Icarus, Satisfactory); the display says so. The names are asked for when the
  display is opened, not every status cycle.
- **The game server itself**: the name it has in the server browser, game and version, whether
  it asks for a password, and the port to connect to - "🎯 BachelorLaming · Valheim 1.0.16 ·
  🔒 Password · Port 2456". The version comes from where the game really puts it (Valheim and
  Icarus hide it in the query keywords). The port is shown only where a player can reach it: the
  published one, or the same one on the host network or an Unraid network like br0.
- **What Docker knows**: running since or stopped since - with the reason when it was not an
  ordinary stop ("out of memory", "exit code 1") - as Discord timestamps in every viewer's own
  time zone. With "details" allowed for the container, also the version, the image date, the
  restart policy and the memory limit; a server that hides CPU and RAM hides these too. A
  version is taken from the image labels only when it is the app's own (an image built on
  ubuntu inherits "22.04"), then from the tag; otherwise only the image date is shown.
- **Laid out for the people who read it**: the operator's own address and text come first on
  every path (the overview dropdown used to put them last, as a field below everything), then
  the game server, then Docker, each group apart by a blank line. An address without a port
  of its own gets the game server's port - "185.137.173.157:2456", ready to paste. The
  restart count and what restarts the container share one line, and "0/10" no longer gets a
  second line saying nobody plays. The address comes from one function now - there were
  three, and the dropdown's validated nothing.
- **A game server that stopped answering is said.** Found on the operator's own host: an
  Enshrouded server had died twelve days before while its container ran on (a `tail -f` kept it
  alive), so it stood 🟢 online all along. DDC's query check had marked it unreachable and said
  nothing; the info display now says "the game server does not answer - the container runs, the
  game in it may not", at once. And a server that answered once and then fell silent is asked
  again every 30 minutes: until now such a verdict became final after 15 silent minutes, so a
  server that came back was never counted again (the same day's Enshrouded restart showed it).
- **A newer image is said**, with "details" allowed: "⬆️ A newer image is in the registry". The
  registry check existed for auto-actions only; the display asks Docker Hub, ghcr.io and lscr.io
  through a six-hour cache, compares with the image that actually runs, never pulls, and never
  says "up to date" on an answer it did not get.
- **Who joins a game server can be announced**: "👋 Anna joined Valheim (2/10)". Off unless a
  channel's new "Player joins" box is ticked in the panel's channel tables. Games that name
  everyone are compared by name; games that only count (Icarus, Satisfactory) or send a sample
  (Minecraft) by count - "👋 A player joined Icarus (3/8)". Nobody is announced for being there
  when the bot starts, a failed query forgets nothing, and a notice disappears after 30 minutes
  so the status panels stay where they are.
- **The ℹ️ / ⓘ marker in the overviews is gone** - with every container having info it said
  nothing any more.

### ⚡ The web panel asks Docker once instead of once per container

- The web panel's container list is refreshed every 30 seconds in the background, whether or not
  anyone has it open. It asked Docker for the list and then for every container again, one
  request each - measured on a host with 37 containers: 38 requests every 30 seconds. It reads
  the one list answer now, which carries everything the panel shows; only a container whose image
  tag has moved on since it was created is looked up on its own, so the names shown stay the
  same. Checked live: 2 requests instead of 38, identical list.
- **And only while somebody uses the panel.** The list is refreshed in its interval while pages
  are being called up, and not at all after five minutes without one - Docker's own healthcheck
  does not count as a visit. The first page after a pause fetches a fresh list itself (until now a
  list up to five minutes old could be handed out as it was).

### ⚠️ A dead game server is not shown green

- A game server whose container runs but which does not answer its player query is drawn ⚠️
  instead of 🟢 - in the admin overview, the server overview and its status message ("Game not
  answering"). Found on the operator's host: an Enshrouded server had been dead for twelve days
  while its container ran on, and every overview showed it online. The mark comes from the check
  the status loop already makes, so it costs nothing. The help's legend explains the ⚠️, and the
  ℹ️ button is no longer described as "if configured".

### 🛡️ A file that cannot be read is not written over

- **admins.json:** a file that exists but could not be read (broken JSON after a hand edit, a
  file owned by root) was taken for "no admins". `/addadmin` then wrote a list with one admin
  over it - every other admin, their notes and container assignments gone - and the panel showed
  an empty list it would save the same way. The read now fails loudly and nothing is written.
- **config.json:** the same for the main configuration. A partial save - the password reset
  script run exactly when the panel reports the configuration unreadable - replaced the file
  with the few keys it saved: bot token, server id, password and channel rights gone. It is
  refused now, with a message to repair or remove the file first.

### 🐛 Found by the review before v3.1.0

- Clearing the "Global cooldown" field of the auto-actions was saved as "nothing", and from then
  on every message rule failed in silence while the panel had said "saved". The field now has to
  hold a whole number of seconds, and a value already stored that way no longer stops the rules.
- A scheduled task that DDC was stopped in the middle of (an image update, a container stop)
  was never run again: it was skipped every minute as "already begun". It is still not repeated,
  but it is now marked as interrupted and moved to its next run; a one-time task is switched off.
- An auto-action rule with a regex and required keywords fired on a message the regex matched
  even when a required keyword was missing; the panel's rule tester said "no match" for the same
  message. Required keywords are checked first now, like the ignore keywords.
- Deleting or restoring a donation while the donation ledger held an unreadable line said
  "deleted", but level, power and total kept counting it. It is refused now with that reason,
  and nothing is written.
- The task list in Discord showed times in the container's own time zone without saying so
  (15:00 for a task set to 13:00 UTC), while the confirmation and the delete buttons said 13:00
  UTC. It shows the task's time zone now, with its name.
- Starting or stopping a group counted as confirmed when one member's state could not be read
  and the others looked right, so the "Not confirmed yet" notice was left out. Every member has to
  be read now.
- When a started or stopped container did not come up as expected, the "Not confirmed yet" notice
  was replaced by the ordinary status a moment after it appeared. It stays on the panel now.
- A container action taken away in the settings could still be pressed on an admin panel that
  was opened before. The press asks the current settings now.
- The "edit info" and "logs" buttons of an open info panel kept working after the channel lost its
  control right or an admin's container assignment was narrowed. Like the protected-info button,
  they ask at the press now.
- An admin assigned to certain containers got the info panel's admin buttons (edit info, logs,
  tasks) for every container in a status channel. They follow the assignment now.
- The mech's 🎵 song disappeared 15 seconds into playing. The player stays now.
- When nothing could be posted in a channel at startup, the log still said "Successfully
  regenerated" over an empty channel. It says the channel is empty now, as an error.
- /ss in a control channel, or /control in a status channel, put its "Permission Denied" into
  the channel for everybody, and it stayed. The refusal is private now.
- When the mech animation could not be built, a fresh /ss overview pointed at a picture it did
  not carry: a broken image, or no overview at all. It goes out without the picture now.
- A container group in the overview showed 🔴 0/N while its members showed 🔄 (state unknown,
  e.g. right after a start), and could show 🟢 over expired data. It shows 🔄 as well now.
- A donation kept private was answered "Donation recorded privately!" even when nothing had been
  booked (no amount given, or the booking failed). It says what really happened now.
- /addadmin said "This user is already an admin" when saving the admin list had failed. It says
  the save failed now.
- An admin's container assignment changed directly in admins.json took effect only after a
  restart. It is read again after the usual five minutes now.
- A watchdog rule with a rule-wide cooldown that fired on a protected container (DDC itself is
  always protected) did nothing there, but then skipped every other container for the whole
  cooldown. It no longer spends the cooldown when it did nothing.
- Updating from a v1.x installation could reset every advanced setting to its default: the move
  to the new configuration layout deleted the file they were kept in. They are carried over now.
- On an installation still carrying its v1 channel file, removing the last channel brought all
  removed channels back at the next start, with their old rights. They stay removed now.
- Unticking "Active" for every container and saving changed nothing - all stayed active - while
  the panel said "saved". It saves them inactive now.
- One broken container file (not text, or not a JSON object) took down the whole container
  list - every overview and panel. It is skipped and reported now, like a file with invalid JSON.
- A container whose image is pinned to a digest showed a piece of the hash as its version in the
  info display. It shows the tag, or no version.
- A game server published on a different host port (for example `-p 27016:27015/udp`) never
  showed a player count: DDC asked the container on the host's port. It asks the container on its
  own port now.
- The difficulty panel in the Advanced Settings named the wrong mech level and the wrong price for
  the next one (it guessed from the lifetime total). It shows the mech's real level and goal now.
- A donation that reached the ledger but whose mech update then failed (a full disk) was answered
  as failed - a donor who tried again could be credited twice. It is answered as recorded now;
  the mech catches up with the next booking.
- The confirmation of a new restart or stop task created in Discord closed itself after one
  minute, too short to choose "wait until nobody plays" and the warning. It stays for five minutes
  now.
- A task set to "only when nobody plays" restarted at once when the player count could not be read
  at that moment, although it can normally be read (a hanging server, a failed status read). It
  keeps waiting now, at the latest until its latest time, and the log says why. A container
  without player counting still counts as empty, as the save already tells you.
- The 10-minute clash check for tasks counted paused tasks, which never run, and compared only
  each task's next run: a daily restart at 04:00 and a weekly stop at 04:05 were both accepted. It
  ignores paused tasks now and compares the later runs as well.
- Channel translation: if a translated post was published from an announcement channel that a
  source channel follows, it came back and was translated again, round after round. DDC recognises
  its own translations in such copies now and leaves them alone.
- A registered admin who pressed the public ℹ️ button in a status channel got only the plain info,
  without the admin buttons (edit info, tasks, logs) the admin panel offers. They get them now for
  the containers they are assigned to, and they see the protected info as in the admin panel.
- A bot token stored in plain text stayed in plain text after a Web UI password was set, until the
  "Encrypt token" button was pressed. It is now encrypted as soon as a password exists: when the
  password is set, on every save and at the next start.
- A game query port outside 1-65535 (e.g. 70000) was saved as 0, "find it automatically", while
  the panel said "saved". Such a port is refused now, with the container and the value named, and
  nothing is saved.
- The container's "Custom IP/URL" field refused IPv6 addresses and URLs such as
  https://example.com, and Discord showed "[Invalid Format]" instead. Both are shown now; a port
  from the info form is put in brackets behind an IPv6 address and never glued into a URL.
- A game at version "1.0" or "1.1" showed no version, because every version made of ones and zeros
  was taken for an engine placeholder. Only the placeholders themselves ("0.0.0.0", "1.0.0.0") are
  hidden now.
- If a new version first started without a control channel, its "DDC has been updated" notice was
  marked as shown, and a control channel added later never got it. It waits for the first control
  channel now.
- After every DDC restart the notice "A newer image for ... is in the registry" came again for
  every container still behind. It comes once per new image now, remembered across restarts.
- The cleanup at startup removed an old stray bot message only when a younger one happened to be
  in the channel too, and left it otherwise. It removes the bot's stray messages of any age now;
  live logs, auto-action notices and the tracked messages stay.
- The French mech story found no prologue and no epilogue, and several chapters showed the text of
  another ("Chapitre I" also matched II to IX). Every chapter is found in every language now.
- The container form's checkbox "Enable Info Button" no longer said what it does: every container
  has an info display now. It is called "Show my own text and address" (in all 40 languages),
  which is what it switches.
- When a stop or restart took longer than two minutes and someone pressed again meanwhile, the end
  of the first action cleared the second press's "pending" state, and a third press was let
  through while the second still ran. Each action now clears only its own.
- The web panel's action log listed a Start, Stop or Restart pressed in Discord as done before it
  ran, even when it failed. It is recorded after the fact now, as done, failed (_FAILED) or broken
  off (_ERROR).
- A scheduled task whose entry in tasks.json could not be read (after a hand edit or from another
  version) was deleted for good by the next save of any task. It is kept in the file now, logged
  as unreadable, and not run; a tasks.json that is no list is not overwritten at all.
- When the scheduled donation message failed with an unexpected error (a full disk, for example),
  it was tried again every minute without end and the panel kept showing the previous result. It
  is recorded as failed now and waits for its next run.
- A scheduled task for a group that was running when DDC restarted (an image update, or a group
  containing DDC itself) ran the whole group action a second time after the restart. Like a single
  container, it is written down as begun before it acts now.
- An unknown timezone in the configuration (a hand edit, or an empty value) stopped every
  scheduled task, because the monthly donation message could not work out its next run. It falls
  back to UTC now, like the rest of the scheduler.
- Editing a task accepted an unreadable cron expression, one that never occurs (such as 31
  February) and a one-time date in the past, and said "updated successfully" - the task never ran.
  An unreadable expression is refused now, and a task without a next run is saved switched off
  with a message saying so, as when a task is added.
- If the auto-action monitor failed to load at startup, the channel translation was not loaded
  either. A failing extension is logged now and the others still load.
- When a slash command failed inside, Discord showed the raw technical error text (which can
  contain paths or addresses) and the DDC log lacked the traceback. The answer is the generic
  "could not be completed" now, and the log has the full error.
- The Test button of the channel translation asked the provider differently from the bot: without
  the Microsoft region (a regional Azure key tested as "HTTP 401" while the bot translated fine)
  and with language codes cut to two letters (Chinese, Norwegian). It asks exactly as the bot does
  now.
- A private panel that had been used - a container picked in the 🔧 maintenance panel, for example
  - stayed after its timeout instead of going away, because it was deleted by a route Discord does
  not offer for private messages. It goes away now.
- After a stack restart from an old overview message, members that were left out were all listed
  as "not in DDC, or switched off", and only the first 20 were named. The members DDC no longer
  has and those not assigned to the admin now get separate lines, and a long list ends with "… and
  N more".
- An admin assigned only to containers that are not active pressed Restart All or Stop All and was
  told "No active servers configured". They are told now that none of the active containers is
  assigned to them; the stack restart says the same.
- Restart All could restart - which means start - a container that had been stopped outside DDC
  during the last half minute, because it trusted the last status reading; it then counted it as
  restarted. Restart All and Stop All ask Docker again before acting on a container now.
- The result of Restart All, Stop All or a stack restart was lost when the connection dropped
  while it was being sent to the person who pressed. It is posted in the channel instead, as it
  already was for other failures.
- The title of a mech story chapter in Discord was always English ("Prologue I: The Dying Light")
  above a German or French chapter. It is the chapter's own heading now, in its language.
- When /donate could not send its panel with the buttons, it posted the same panel without
  buttons, still saying "click one of the buttons below", and logged nothing. It tells you
  privately now that the panel could not be shown, and the reason is in the log.
- With a stored premium key that is not valid, the Mechonate button said "Premium Features Active"
  while /donate showed the donation panel. The button asks the same rule as /donate now.
- When the mech status could not be read, the /ss overview lost its mech without a word. The
  footer says "Mech status temporarily unavailable" now, as it already did when only the animation
  failed.
- A donation broadcast that reached no channel, because every channel had opted out of donation
  announcements, answered "Donation broadcast sent!" over "Sent to 0 channels". It says now that
  the donation was recorded and that no channel posted it.
- When the donation window could not send its notice about an invalid amount, the donor got no
  answer at all. They get the error answer now.
- A channel that allows neither control nor the server status (for example one only for donation
  announcements) could get a server overview posted into it after it became empty. It stays as it
  is now.
- The amount field of the donation window ("Need $X for Level N") was English in every language.
  It is translated now.
- The answer of the donation window - including "your donation was recorded, do NOT submit it
  again" - disappeared 15 seconds after the window was sent rather than after the answer, and a
  slow booking left the donor with no answer at all. The answer now stays 15 seconds from the
  moment it appears.
- After a start, stop or restart from Discord the container showed "Uptime: N/A" until the next
  regular refresh. It shows the real uptime straight away now.
- The live log panel renews itself before its five minutes run out, but the view it replaced then
  switched its buttons off anyway, and the panel showed "timed out". The renewed panel keeps
  working now.
- An address entered with its own port, together with a value in the port field, was shown with
  two ports ("play.example.org:2456:2456"). The address keeps its own port now.
- The limits of an auto-action rule (50 keywords, 100 characters each) applied to its trigger
  keywords only; the required and ignore keywords could be as many and as long as anyone liked.
  The same limits apply to all three lists now.
- An auto-action rule written by hand into auto_actions.json without an id showed a different id
  on every page load, and could not be switched, edited or deleted in the panel ("Rule not found")
  although it fired. It gets a permanent id the first time it is read now.
- An auto-action rule named only with angle brackets (such as "<>") was saved without a name, and
  the panel said it was saved. It is refused as a rule without a name now.
- An auto-action rule with an empty section in auto_actions.json (a hand edit such as "safety":
  null) disappeared from the panel and never ran, with only a line in the log. Such a section
  counts as empty now and its defaults apply.
- An auto-action rule with a rule-wide cooldown that restarted one container and skipped a stopped
  one lost its cooldown through the skip, and could act again inside the window you set. The
  cooldown the restart set now holds.
- A channel id made of look-alike digits (such as ①) was accepted by the configuration page, and
  once its row was removed every later save reported that the channels could not be saved. Only
  ordinary digits are accepted now.
- If DDC was stopped (an update, a restart) while an auto-action rule waited out its delay, a
  container the rule had not yet touched stayed locked on disk and was refused for up to the
  rule's cooldown after the restart. Only the containers actually acted on keep their cooldown
  now.
- A notify-only auto-action rule that still named containers which no longer exist sent its notice
  plus "Container not found" on every matching message, because the "not found" undid its
  cooldown. It notifies once and keeps its cooldown now.
- An auto-action rule with a delay waited that delay once per container: with three containers and
  60 seconds, the last one was acted on after three minutes, although the notice said "60s delay".
  The rule waits once now, before the first container.
- When DDC could not read its own container name from Docker for a moment (a timeout), an auto-
  action rule reacting to DDC's own container could restart or stop DDC. While its own name is
  unknown, rules only notify now; the actions wait for the next check.
- A groups.json with a hand-edited entry of the wrong shape (such as "containers": null) stopped
  every watchdog rule, on every check, for as long as the file stayed that way. Only the rules
  that name that group are affected now, and the log says why.
- When saving the configuration failed after the channel permissions had already been written, the
  panel said only that the save failed. It says now that the channel permissions were saved and
  take effect.
- When the move to the new configuration layout had to be retried at a later start, it put the old
  values back over settings you had saved in between (language, status watchdog, channel
  settings), and the channel and container files were not in its backup. A retry only fills in
  what is missing now, and the backup includes both folders.
- When saving the configuration failed after a new Web UI password had already been set, the
  message did not say the password had changed, and the old one no longer worked at the next
  login. Every such failure now says that the password was changed.
- A change made by hand in config.json or a channel file on the server (with nano, for example)
  was not picked up until something else wrote into the config folder or DDC restarted. DDC
  notices it at the next read now.
- A channel update interval or inactivity timeout of "1.5" made the whole configuration save fail
  with a raw Python error, and 0 or a negative value was stored as it came. Such values are
  rounded down to whole minutes and at least one now.
- A container display name written in square brackets, such as "[PROD]", lost its brackets when
  saved. It is kept as written now.
- A container name that is not allowed as a file name (for example one with a space, sent by a
  hand-made request) stopped the saving of every container after it. That one container is refused
  now and the others are saved.
- A hand-written "use_dynamic": "false" in evolution_mode.json kept the mech's dynamic pricing on,
  because the text "false" counted as yes. It means static now.
- A hand-edited channel file with an empty "commands" entry stopped DDC from finding its control
  channels, so the update notice and the watchdog's default channel failed. Such an entry is
  skipped now.
- Moving an old v1.1 configuration with an unreadable session timeout dropped the Web UI password,
  and the panel came up asking for first-time setup. The password is kept now; only the timeout
  falls back to its default.
- Restarting DDC from the web panel gave DDC only ten seconds to shut down, even when a longer
  stop timeout was set for its container. It uses the container's own stop timeout now, like every
  other restart.
- When a stop or restart from DDC never reached Docker (the connection was refused), DDC still
  counted the container as stopped by itself for five minutes, so a stop by someone else in that
  time raised no watchdog alarm. It is only counted when the request got through now.
- Two delete clicks on the same donation at almost the same moment (a double click, two tabs) both
  answered "Deleted", and the second one quietly restored the donation. The second is refused now.
- A mech reset that failed halfway (a full disk) left the donation history emptied while the old
  level and power stayed, and only said "File I/O error". It puts everything back from its backup
  now and reports the failure.
- A donation ledger line with an empty payload (a hand edit, a restored backup) no longer turns
  the whole donation history and its statistics into an error.
- The donation history and its statistics no longer fail when the mech state cannot be read (an
  unreadable snapshot file); they only ever needed the event log.
- A game server that answers the info query but not the player query (host_players_show 0, a rate-
  limiting query proxy) keeps its count, name and version in the info display; only the names are
  missing.
- An image built on ubuntu that labels its own version (as docker/metadata-action does) shows that
  version in the info display instead of the image date.
- A stored button or command cooldown that is not a whole number of seconds from 0 to 300 (a hand
  edit, a save from before 2026-09-26) no longer makes that button fail; a stored per-minute limit
  of 0 no longer refuses every second press. Each such value is logged and its default applies.
- A game server that answered once and then went offline is still asked again every 30 minutes
  after it comes back silent, instead of being written off for good.
- The 15-minute player-query probe window closes again: a container that does not answer is no
  longer asked every minute forever, but given up after 15 minutes as intended.
- A manual player-query re-test in the panel keeps its spinner while the bot records a verdict
  change or sees the container offline; it no longer says "No response" while the re-test is still
  running.
- A manual player-query re-test that succeeds while the bot is probing the same container is no
  longer overwritten by the bot's older failed probe.
- The mech display no longer mixes two levels in one answer (current level from one, name,
  threshold and bars from the next) when a donation is booked while it is being read.
- A release gift whose record file was lost is no longer relabelled as "the mech had energy at the
  first start", and deleting that gift frees its campaign again.
- Two panel or bot requests for the mech data at the same moment no longer make one of them fail
  on the shared cache.
- A malformed timezone in config/progress/config.json (an empty value, a trailing slash) falls
  back to Europe/Zurich instead of taking every mech and donation feature down.
- A progress config (config/progress/config.json) without difficulty bins no longer makes every
  level-up and ledger rebuild fail; the default bins apply.
- A decay.json the operator broke by hand no longer makes every mech level decay at $1.00 a day,
  the immortal level 11 included: the last good table applies, else the shipped one.
- A donation's ledger line is written to the disk before the mech snapshot that counts it, so a
  power loss can no longer keep the donation in the snapshot and lose it from the ledger.
- A tasks.json that holds only a blank line no longer blocks every task save until it is edited;
  it reads as an empty task list.
- Removing a broken tasks.json, as the refusal message advises, lifts the save refusal at once
  instead of after one more failed save; the first load after a fresh install includes the
  donation task.
- If tasks.json cannot be read at the first start after the update, the one-time pause of long-
  dead tasks waits for a readable file instead of being spent on an empty list.
- A timezone in config.json that is not known (a typo like Europe/Berln) no longer makes the web
  panel's task list, task form and task creation fail; the panel uses UTC, as the bot already did.
- Adding a cron task whose date never occurs (such as 31 February) says so, instead of claiming
  the time given is in the past.
- Downloading an action log that exists but cannot be read answers with a message and the way back
  to the panel instead of a bare error page.
- A failed configuration save in the panel no longer leaves its error banner behind to appear on a
  later page, after a save that worked.
- The /api/mech/status answer reports the donated total with its cents (12.99, not 12).
- The task API refuses a target_is_group that is not a real true or false; the text "false" no
  longer turns a container task into a group task.
- The donation API refuses a publish_to_discord that is not a real true or false; the text "false"
  no longer announces the donation in Discord.
- The first-time password setup is written to the action log with its own fields (action SETUP, by
  admin, from the Web UI) instead of its sentence in the user field.
- The mech difficulty API refuses a manual_override that is not a real true or false (the text
  "false" set a fixed difficulty), and a missing multiplier is answered with a JSON error instead
  of an error page.
- The translation Test button no longer reports "Microsoft API error: HTTP 200" when Microsoft
  answers without a translation; it says so.
- Switching "Enable background refresh" off in the panel's advanced settings now keeps the Docker
  refresh worker from starting; it used to start anyway.
- An uptime monitor or proxy check that probes the panel without logging in no longer keeps the
  Docker refresh worker busy around the clock; only answered panel requests count as the panel
  being used.
- When the Docker proxy or daemon drops the connection while DDC reads the container list, the
  panel keeps the last list and shows the connectivity banner instead of an error page, and the
  background refresh no longer stops for good.
- A guild_id written into config.json as a number (not as text) is used as the server for the
  slash commands instead of declaring them globally.
- A group's admin panel says the groups file could not be read when that is the case, instead of
  claiming the group no longer exists.
- A hand-edited groups.json with a wrongly typed field ("containers": null) no longer empties the
  admin menu of both admin buttons; the containers are still offered and the file is reported as
  unreadable.
- After containers are reordered in the web panel, the periodic overview update uses the new order
  at once; it no longer switches back to the order from the bot's start after each donation.
- The delete buttons of weekly tasks name the weekday in the bot's language (W:Tue 17h) instead of
  always in German (W:Di 17h).
- The Delete Tasks panel of a container with 25 or more tasks opens again (it failed with "Error
  opening task delete panel"); it shows the first 24, says so, and counts only active tasks as
  active.
- Picking the cycle or the action again while creating a task in Discord disables the Create
  button until the task is complete again.
- Pressing the delete button of a task that was already deleted elsewhere says the task is gone,
  instead of claiming a missing permission.
- A container registry that answers the token request with something other than an object no
  longer stops the newer-image check for every later container.
- DDC no longer misses the player warning before a scheduled restart or stop: it wakes up when
  the warning is due, and if it still could not warn in time (after a restart of DDC), it warns
  then and waits the warning time the admin set before acting.
- The /api/mech/status answer no longer loses a cent of the next level's goal and of the amount
  still needed ($0.29 was reported as 28 cents).
- The delete button in the control panel's task list also says a task is gone when it was deleted
  elsewhere, instead of claiming a missing permission.
- Every public message of DDC except the status and control overviews has a lifetime now, kept
  over a restart: auto-action and watchdog notices 1 hour, a player warning until 15 minutes after
  its action, a bulk summary 5 minutes, a thank-you for a donation 24 hours, the notice of a new
  version 7 days; the scheduled donation reminder stays and is no longer swept away by the channel
  cleanup.
- A notice with a running lifetime (a player join, an auto-action notice, a warning) no longer
  makes DDC post the status overview anew under it; the overview stays where it is, and a join
  notice keeps its 30 minutes instead of being cleared three minutes later. Join notices are
  written to the log.
- The status overview is posted anew at the bottom when anyone but DDC wrote under it - a person,
  another bot or a webhook - after the channel's inactivity time; every message under it counts,
  not only the last. DDC's own notices that expire by themselves leave it where it is.
- Auto-action notices from before the message lifetimes no longer stay in the status and control
  channels for good; the channel cleanup spares a notice only while its hour runs.
- A container's or group's private admin panel closes itself after five minutes without use, like
  the other private panels; it used to stay until dismissed by hand.
- Private panels close within ten minutes without use and are deleted reliably: the mech details,
  mech selection and mech story panels used to stay until dismissed, the protected-info panel
  waited 30 minutes, the private donation panel could not delete itself, and a panel that had been
  used was deleted with an expired token.
- Private panels that were open when DDC restarted are deleted when it starts again, as long as
  Discord still allows it (15 minutes); a rebuild no longer leaves them standing.
- A notice whose lifetime just ran out no longer makes DDC post the overview anew in the seconds
  before it is swept away; only the notice goes.
- An empty mech is written to the log once when it runs dry and once when it has power again,
  instead of two lines every 30 seconds.
- Join notices can be switched per container: the container's info dialog in the web panel has a
  "announce player joins" box (on by default); the channel's "Player joins" box still decides
  where they appear.
- When the Info button of a container glows because its player count needs a token (Satisfactory,
  Palworld), the dialog now says so at its top and the token field glows as well; typing the token
  clears both.

### 🐛 The mech's picture and gift, the update notice

- The mech in the channel overview kept the picture it was posted with: out of power, it went on
  walking there while its details said OFFLINE, and a level-up or a new speed never showed
  either. The minute edit now swaps the picture when level, speed or offline state change (and
  once after a restart); an unchanged picture is not uploaded again.
- The release gift is decided at the first start of a version. A mech that still has energy then
  gets nothing for that version; until now a later restart that found it dry handed out the
  three days after all.
- A control channel that could not be reached when a version's update notice went out gets it at
  the next start; until now the first channel that had it closed the version for all of them.
- Opening the task list no longer switches off a one-time task the scheduler is still going to
  run: one whose time had passed only seconds ago, or one waiting for an empty server. The list
  called it expired and turned it off, and the task never ran.

### 🗓️ The task forms, straightened out

- **Editing a task works again.** Since the edit dialog moved into its own file (2026-09-23) it
  was included without the list of containers, so its container field stayed empty for every
  task and the dialog would not save. It shows the task's container again.
- **The cron line only shows for the cron cycle.** It was hidden by an inline style that
  Bootstrap's `d-flex` (which is `!important`) always beat, in the new-task form and the dialog.
- **The date fields line up** with cycle and time: their help text stands above them like the
  others'. The "only when nobody plays" options for a restart or stop sit below the schedule, not
  in the middle of it.

### 📣 The update notice says what it knows

- After an update DDC posts one notice into each control channel. It listed "new features" typed
  into it in early 2025 - spam protection, the /info command, timezones - and would have announced
  them again for this release. It now shows the release notes of the version that was installed,
  read from GitHub once and laid out for Discord (the notes are hard-wrapped, which Discord would
  show ragged), cut at a paragraph if they are long, with a link to the full text. Without an
  answer from GitHub it names the version and links the notes.

### 🪵 Two log lines that said something else

- **"Every minute" updated every two minutes.** The message edits ticked once a minute, and the
  time of the last update was taken after the edit, a second into the tick - so the next tick
  found 59 seconds and waited another minute. Fixed for good by the single beat below.
- **Opening the web panel is no failed login.** A browser's first request carries no credentials
  yet and was logged as "Failed login attempt for user: " each time; a real wrong name or password
  still is.

### ⏱️ One beat for everything that asks Docker

- The status loop was set to 120 s on the operator's installation, but Docker was polled every
  60 s: the message edits, which refresh every minute, found the data older than a display
  accepts and fetched on their own in between. Same load, two paths - and the watchdog (restart
  loops, CPU/RAM alarms), fed by the loop only, saw every second fetch. The loop now keeps the
  beat the displays need: while a channel refreshes its messages on its own, at most every 60 s;
  otherwise at the configured interval. Every fetch feeds the cache, the player counts, the join
  check and the watchdog; the edits only fetch when something is missing. The age hints in the
  status messages count from the real beat.
- **And the messages run on that beat too.** They were edited by a loop of their own, ticking
  beside the status loop - two clocks, a tolerance to keep them from missing each other. Now the
  status loop edits the due messages right after each fetch, its pace is the update interval set
  for the channels in the web panel (the shortest one of a channel that refreshes on its own),
  and a channel is due when its interval is reached within half a beat. "Last update" is the
  moment DDC looked, and a channel set to five minutes is edited exactly every fifth beat.

## v3.0.1 - 2026-09-27

GitHub's code scanner (CodeQL) read the v3.0 code for the first time when it reached `main` and
reported 25 places. Two were real and are fixed; the other 23 were checked by hand, each with a
written reason on GitHub (names checked before a path is built, logged field NAMES and IP ranges
instead of secrets, fixed error texts, test code). From v3.0.0 it is a plain image update.

### 🔒 Security

- **A login link can no longer send the browser to another host.** The login and the second
  factor redirect to a `next` parameter. Their check ("starts with / but not //, no backslash")
  let `/<TAB>/evil.example` through; Werkzeug writes the tab into the `Location` header unchanged,
  and a browser removes tabs and line breaks from a URL, so it followed `//evil.example` right
  after the password was typed. One shared rule (`app/web/next_url.py`) now refuses control
  characters, space, DEL and backslash and lets the URL parser confirm there is no scheme or host.
- **The group list no longer answers a read error with the raw error text**, which could name
  the file's path on the host. The details go to the log; the browser gets a plain sentence.
- **The image carries the current Alpine fixes.** Docker Scout found expat 2.8.4-r0
  (CVE-2026-93990, High) in the v3.0.0 image although Alpine already shipped 2.8.5-r0: the CI
  served the runtime stage from its layer cache, so its `apk upgrade` did not run again. The
  runtime stage is now built without cache on every publish; the builder stage stays cached.

## v3.0.0 - 2026-09-27

DDC's code can no longer reach anything but the Docker endpoints it needs. What this does and
does not protect is in `docs/SECURITY.md`. Read "What changes for you" before upgrading.

### What changes for you

- **Behind a reverse proxy:** set `DDC_TRUSTED_PROXIES` to your proxy's address or range. Until
  you do, the action log shows the proxy's address instead of the client's (DDC no longer
  believes `X-Forwarded-*` from anyone).
- **`docker_socket_path` is no longer used.** Every Docker client follows `DOCKER_HOST`. A
  non-default value is reported once in the log.
- **Started with `--user`?** Then no proxy can run; DDC falls back to the raw socket and warns.
  Start without `--user` and use `PUID`/`PGID`.
- **`DDC_ADMIN_PASSWORD` can reset a forgotten password.** Give the variable a new value and
  restart (on Unraid: edit the template, Apply) - the new password applies and every session
  ends. It acts once per value: the same value never overrides a password changed in the panel,
  so an old password does not come back with the next reboot. On the first start after the
  update DDC only remembers the value that is there; your current password stays.
- **The update from v2.4.1 keeps two things it used to drop** (found by a replayed Unraid update,
  2026-09-27). A mech at level 11 kept losing power, because v2.4.1 never stored the final level's
  decay rate and v3.0 now reads the stored one; the snapshot gets the table's rate (0) on load. And
  an auto-action cooldown running at the moment of the update was forgotten, because v2.4.1 kept it
  under the container name alone; that entry now counts until it runs out.
- **The Status Watchdog explains itself.** The panel now says why the warning has to come from an
  outside service, and that alerts are set up THERE (Healthchecks.io or Uptime Kuma) - without that
  step the service notices the outage and tells no one.
- **Settings that did nothing are gone.** The auto-action "Audit Log Channel" was saved but no
  code ever posted to it; the spam protection's cooldowns for `/language` and `/forceupdate`
  belonged to commands DDC does not have. An old value stays in the file until the next save and
  is ignored. The bot setup page now asks for the two privileged intents DDC uses (Server
  Members, Message Content); the Presence Intent can stay off.
- **The panel offers two-factor authentication** (a dialog with "Later", then a notice while it
  is off). Setting it up needs HTTPS: `DDC_TLS_MODE=proxy` or `self-signed`. **While it is on, the
  panel answers only over HTTPS** - the session marker is the passed second factor, and it must
  not travel in the clear. Without 2FA nothing changes: plain HTTP works as before.
- **A donation panel left behind by a restart is cleared away.** `/donate` posts its panel for
  about fifteen minutes and then deletes it. The timer lives in the bot's memory, the message does
  not - so a restart inside that window (a rebuild takes the bot offline for 60-90 seconds) left
  the panel standing in the channel with a "Broadcast Donation" button that looked live, did
  nothing and logged nothing. The panel's message id is now remembered the way the overviews' are,
  and the bot removes a leftover one when it comes back. The panel stays what it was - something
  that appears, is used and disappears.

- **The panel can be used on a phone, not just looked at.** The floating navigation is hidden
  below 768 pixels - thirteen dots down a phone screen would cover the page - and the logout
  control lived in it and nowhere else, so on a phone there was no way to log out. There is one
  at the top of the page now, on small screens only. And in the two wide tables the NAME column
  stays put while the rest scrolls sideways: the container table has ten columns and the
  permissions table eighteen, so reaching Stop, Restart or a channel permission used to take the
  name off screen and you ticked a box for a row you could no longer identify.

- **The settings sit behind five tabs.** Discord, Containers, Automation, System, Logs. Thirteen
  card sections used to scroll past between the mech panel and the log; the container table is one
  click away now instead of five screens down. One Save button for all tabs, and it stays
  visible - the tabs only hide fields, they never take them out of the form, so a save still
  writes every setting on every tab. The floating navigation opens the right tab before it
  scrolls, and the tab you were on survives a reload.

- **The container table can be searched, and its headers stay on screen.** With 26 containers the
  column headers scrolled off the top by row fifteen, so you were ticking boxes in unlabelled
  columns and counting across to tell Stop from Restart; and finding one container meant reading
  26 names. There is a search box above the table now, and the table shows seven rows to a page,
  so the column names never leave the screen. The search uses the same matching rule as the one
  in the groups section, so the two cannot disagree about what counts as a match.

- **Changing the panel's timezone now asks about your existing tasks.** A task carries the
  timezone it was made in, so switching the panel never moved it: "daily 10:00" went on firing
  at 10:00 in the old zone while the same page rendered its next run in the new one - the row
  showed 10:00 next to a next run of 04:00, and nothing said why. The save now asks, naming how
  many tasks are affected and both answers in clock terms: **keep the clock time** (10:00 stays
  10:00, now in the new zone) or **keep the moment** (10:00 in the old zone, whatever that is
  called now). Answering nothing keeps the moment, which is what happened before.

- **The memory watchdog rule now has a second threshold, in MB.** A `high_memory` rule measured
  a percentage of the container's memory limit - and a container started without `--memory` has
  no limit, so Docker reports the host's whole RAM and the percentage is of that. On a 62 GB host
  a 90 % rule fired at 56 GB, which means it could never fire at all for such a container. DDC
  now picks the yardstick per container: **with** a `--memory` limit the percentage as before,
  **without** one the new "Memory threshold (MB)" field (default 4096 MB). Existing rules keep
  their percentage and gain the MB default; nothing changes for containers that have a limit.

- **A monthly task on the 29th, 30th or 31st now runs EVERY month.** It used to skip the months
  that have no such day, so "monthly on the 31st" ran seven times a year while the panel called
  it monthly - and said so only in a debug line. It now falls on the last day of a short month,
  the way a yearly task on 29 February has always fallen back to the 28th. If you were relying
  on the skip, use a cron expression instead.
- **Going back to v2.4.1 is not supported.** v2.4.1 rewrites `tasks.json` after every task it
  runs and drops the group marker it does not know, so a task aimed at a group would act on a
  container of that name from then on, even after upgrading again; and v2.4.1 does not enforce
  the second factor. `scripts/check_upgrade_downgrade.sh` still shows that the 2FA state and the
  TLS certificate survive such a round trip, but it covers nothing else. Keep a copy of `config/`
  before upgrading if you want a way back.

- **Operator decisions of 2026-09-26 that change behaviour** (after audits of every Discord
  input, the channel translation and the spam protection):
  - **`/donate` answers only in DDC's own channels.** A broadcast needs an amount (and so a
    booked donation), and one person broadcasts at most once every five minutes - whatever the
    spam switch says. The donor name is shown as text, never as markdown.
  - **An admin assigned to some containers acts only on those.** `/addadmin` in a status channel
    needs an admin without an assignment; Restart All, Stop All, a stack restart and maintenance
    leave the other containers alone. A stack restart and maintenance name the ones they left
    out; Restart All and Stop All count only the admin's own containers.
  - **A "webhook only" auto-action rule must name the webhook's ID** under Allowed User IDs. An
    active rule without one is refused on save; old ones keep running, carry an "Any webhook"
    badge in the list and can still be switched off. Allowed usernames never vouch for a webhook.
  - **Channel translation ignores other bots and webhooks.** Two translation bots in the same
    channels translated each other in a loop. Posts from an announcement channel your server
    FOLLOWS are still translated (Discord marks them as crossposts, which no bot can fake) - the
    panel now explains that setup. Other bot or RSS feeds posting into a source channel are not.
  - **The donation click counter needs the panel login**, and spam settings outside 0-300 s per
    cooldown or 1-100 per minute are refused by the server.

### 🔒 Security

- **The Docker proxy, read adversarially (2026-09-27):** 460,000 mutated requests against a
  Go/gorilla stand-in daemon reached no forbidden route. Fixed around it: a stop or restart
  longer than 120 s is waited for (it came back as 502 while the container was still stopping);
  each endpoint takes only the query parameters docker-py sends for DDC (`start?checkpoint=`,
  `stop?signal=` are refused); connections are bounded; the proxy runs as `python3 -I`; the
  ownership repair at start never follows a link (`scripts/fix_ownership.py`); a socket in the
  root group works; a socket in the proxy's own group (2375), a PGID equal to the socket's
  group or a socket of mode 666 get a loud warning in the log and a red notice in the panel.
- **The protected-info password is braked per hour as well** (ten tries per person per hour on
  top of three a minute): three a minute still allowed about 4,300 guesses a day per account.
- **Allowlist proxy in front of the Docker socket.** Inside the one container, a separate user
  `ddcproxy` holds the socket and passes only ping, version, container list/inspect/logs/stats,
  start/stop/restart and a reserved read-only image inspect. `create`, `exec`, `/info` and
  everything else get 403. DDC's user `ddc` is not in the socket's group.
- **DDC cannot rewrite its own start.** Code, entrypoint and proxy are root-owned and read-only
  for `ddc`; `scripts/check_image_boundary.sh` proves it against a running container.
- **One Docker client factory** instead of eight separate constructions, three of which
  hard-coded the socket and would have walked past the proxy.
- **Forwarded headers only from trusted proxies.** Before, a client reaching port 9374 directly
  rotated `X-Forwarded-For` and was never braked by the login and setup rate limits.
- **TLS modes:** `DDC_TLS_MODE=off` (default), `proxy`, or `self-signed` (DDC serves HTTPS with a
  certificate in `config/tls/`, fingerprint in the log). `proxy` needs `DDC_TRUSTED_PROXIES` and
  says so at the start instead of refusing every request behind a container that looks healthy.
- **Two-factor authentication** for the web panel: TOTP, recovery codes, host break-glass
  (`scripts/disable_2fa.py`). Offered, never forced.
- **The bot pings nobody** (`AllowedMentions.none()` on the client): a re-posted text - a
  translation, a donor name, an info text - can no longer mention @everyone or a role.
- **One action per container at a time.** A press on a container with an action still running
  (younger than 120 s) is refused, from any user; with spam protection off nothing else stood
  between a control channel and a container restarted as fast as Discord allows.
- **Ids cannot run script in the panel.** The rule, translation-pair and admin lists wrote ids into
  `onclick` handlers after an HTML escape the browser undoes first; an id like `x');alert(1);//`
  (from a request or a restored backup) ran as script. New rules and pairs get server-made ids,
  and every list passes ids as one JavaScript string (`ddcJsArg`).
- **A regex hit no longer skips a rule's ignore keywords.**
- **The public ℹ️ button in status channels has the "info" brake**, and the WAN IP is asked of
  the outside services once per ten minutes instead of on every press.
- **A line break typed into Discord cannot forge a log line** (`/info` name, donor name).

### ✨ Container watchdog

- **DDC now says when a container dies.** A new auto-action trigger type, *Container state*:
  react when a container stops (it was running), turns unhealthy (its health check fails) or
  restarts N times within M minutes. Actions: notify, or restart/start/stop the container that
  changed. Notices go to the control channel unless the rule picks another one. A stop DDC was
  asked to do is not an alarm. Set it up in the web panel under Auto-Actions -> Trigger.
- **Resource thresholds:** the same rules can react when a container's CPU or memory stays above a
  threshold for a number of minutes - once per episode, with a margin so a value hovering at the
  line does not report every poll. The memory threshold is a percentage of the container's memory
  limit (`memory_stats.limit`); a container started without `--memory` has none, so that is the
  host's whole RAM.
- **Image updates:** a rule can report when the registry has a newer image for the tag a container
  runs (checked every 6 hours, only while such a rule exists). DDC then asks the image's registry
  (Docker Hub, ghcr.io, lscr.io, ...) over the internet for the tag's digest - a HEAD request, no
  pull, and it does not count against Docker Hub's pull limit. It only notifies: DDC cannot pull
  the new image (the proxy refuses that on purpose), so "restart on update" is refused as a rule.
- The status cache now keeps each container's health, restart count, and CPU and memory as numbers
  (from the answers DDC already fetched - no extra Docker call).
- **Tested live on the operator's server (2026-09-26) and tightened:**
  - Cooldowns are per rule **and** container. One rule acting on a container no longer holds every
    other rule off it - a NOTIFY beside a RESTART on the same event both fire.
  - A stopped or paused container is not "unhealthy" (Docker reports a stopped container with a
    health check that way); a paused or restarting container is not "stopped".
  - DDC's own stops stay quiet for longer than the watchdog can lag (the window follows
    `DDC_DOCKER_CACHE_DURATION`).
  - Watchdog events no longer fall into the 30 s global cooldown and get lost; a refused first
    event does not hold back the rest of its poll.
  - A delayed action runs beside the status loop and looks again after the wait: a container that
    recovered meanwhile is left alone.
  - Switching rules off and on again raises no alarm about what happened while they were off.
  - DDC's own container is always protected, whatever it is called.
  - A notice that no channel took is recorded as FAILED and falls back to the control channel.
  - The image-update check compares the image the container runs, not the one its tag points to
    after a pull.
  - **The state survives a DDC restart** (`config/watchdog_state.json`): a container that went down
    while DDC was offline is reported once after the start.
  - **CPU thresholds say what their percent is of:** one core (as `docker stats` shows it - up to
    100 per core) or the whole host. Existing rules keep "one core".
- **Maintenance per container** (operator request 2026-09-26): a pause of 1 minute to a week,
  kept in `config/watchdog_maintenance.json`; events of a paused container reach no rule. Panel:
  Auto-Actions -> Maintenance. Discord: 🔧 on each container's admin panel (admin list only).
  Since 2026-09-27 the 🔧 shows only where the watchdog looks (auto-actions on and an enabled
  container-state rule listening to the container) or while a pause runs; a group's panel has one
  too and pauses every member the admin may control, naming the ones left out.
- **Alarm webhook:** Auto-Actions -> Settings. ntfy, Gotify or a generic JSON POST, recognised by
  the URL; "only when Discord fails" (also when there is no bot) or "always".
- Container-state rules survive a round trip through v2.4.1 (measured with both images: v2.4.1
  never fires them and refuses to save them). That is not a promise of a supported downgrade -
  see "Going back to v2.4.1" above.

### ✨ Backup & restore

- **The whole configuration as one file** (operator request 2026-09-26). System tab: download
  every file of `config/` (hidden ones too, never lock/temp files or earlier backups) with a
  manifest; restore with a preview (date, version, containers, tasks, rules, groups), then
  "replace and restart". The replaced configuration is kept in `config/backups/` (last five).
- Unencrypted by decision, so each step asks for the panel password again, braked per address.
  Uploads are read as hostile: paths leaving the directory, links, unknown formats and oversize
  archives are refused and nothing changes.

### ✨ Container groups

Compose stacks only ever grouped containers that were created with docker-compose - on a typical
Unraid server, that is none of them (measured on the installation this was built for: 0 of 37).
So a group is now what you say it is.

- **Make groups in the panel**, under the container selection: a name of your choosing
  ("Gameserver", "Infrastruktur") and the containers that belong to it. A group that names a
  container DDC no longer has says so instead of quietly shrinking.
- **A scheduled task can act on a group**: "every Sunday at 4, restart Gameserver". The members
  are restarted one after another, with the same pacing as the bulk buttons. If the group is
  gone, empty, or has lost a member, the task reports a FAILURE - it does not report success
  over five of seven containers.
- **An auto-action rule can use a group twice over**: as the containers it watches ("for every
  container of this group: if it stops, restart it") and as the containers it acts on ("if the
  database dies, restart the whole group"). Both are picked from the rule editor.
- **Groups in Discord sit where containers are**: the Admin Overview's admin list offers your
  groups next to the containers, with the same buttons behind either. The separate group/stack
  button (🗂️) is no longer drawn; a message posted before carries it and it still works there.

### ✨ Compose stacks

- **Sort by stack:** the server list in the web panel shows each container's Compose stack, and a
  "Sort by stack" button puts the containers of one stack next to each other (where the stack's
  first container stands). Save to keep the order - no more moving them row by row.
- The Admin Overview shows the stack's name above its containers.

### ⚡ The mech's energy is a battery

Decided with the operator on 2026-09-23. The energy account is the mech's fuel, and the decay is
what it burns per day - so it no longer resets on a level-up.

- **Energy survives a level-up.** Until now it was reset to the surplus, exactly like the
  evolution account, so a mech stood almost empty the moment it climbed - and burned more per day
  from then on. Evolution still keeps only the surplus.
- **The battery holds the level's goal.** What does not fit is lost; the donation still counts in
  full towards evolution. The last level has no goal and no limit.
- **No more $1 bonus for hitting a goal exactly.** That dollar existed to make up for the energy
  the level-up wiped out, and it was the "+$1" in the bar's maximum. Both are gone. An
  ExactHitBonusGranted event in an existing log still counts - a rebuild does not take it away.
- **Every new release refuels an empty mech**: three days of the energy its level consumes,
  once per version, and only when the energy has run out.
- **A changed decay rate no longer rewrites the past.** Editing `decay.json` used to recompute
  the whole span since the last power change; the rate that a span was measured at now stays
  with it. A rate of 0 means 0 - the final level has one, and you may set one for any level.
- **Worth knowing after the update:** the mech's state is rebuilt from its event log whenever you
  delete a donation or DDC repairs a lagging snapshot. A log written before this release is then
  replayed under the new rules - energy surviving each level-up - so the power shown can jump
  once, upwards for most installations. Nothing is lost: the ledger is unchanged and the totals
  stay the same.

### ⏰ Scheduled tasks

The scheduler had never been read end to end by someone other than its author. Nine findings,
all of them about tasks quietly doing something other than what the panel showed.

- **A task interrupted by a DDC restart is not carried out twice.** The next run only moved
  after the Docker call returned, so a nightly restart at 03:00 that was cut short by DDC's own
  image update at 03:00:20 was started again at 03:01 - on a database that was still booting.
  A begun run is now written down before the action and is not repeated.
- **An edit made while a task runs survives the run.** The scheduler wrote the task it had
  loaded at the top of its cycle back over whatever was in the file by then: moving a task from
  03:00 to 05:00 while it ran left it at 03:00, and switching one off during its run switched it
  back on. Only what the run produced is written now.
- **A missed run no longer looks like a successful one.** When a recurring task's time passed
  while DDC was down, it was moved to its next occurrence - and the list went on showing the
  green badge of the last run that really happened, every morning, for as long as it kept being
  missed. It now says it was missed, and the time of the last real run stays put.
- **A donation message that was skipped is no longer recorded as sent.** With donations switched
  off by a premium key the task wrote itself down "as if it ran successfully", so the panel
  claimed a message nobody received, every second Sunday.
- **The task list no longer reports a state that was never saved.** The row was built before the
  write and sent whatever the write did, so a task whose deactivation could not be written
  appeared switched off while the scheduler went on holding it as active.
- **A broken cron expression no longer freezes a task.** `*/5 * * *` (four fields) was stored,
  and the panel explained that the task was off "because the time given is in the past" - about
  an expression that carries no time at all. It is refused at the save, with the reason.
- **The bot keeps answering while a task is saved.** Every write-back ran on the bot's own event
  loop - load, save and a lock, twice per task, on config directories that are often network
  mounts. For as long as the disk took, no button and no Discord heartbeat was answered.
- **Discord accepts 29 February for a yearly task.** It used to refuse it, or not, depending on
  whether the current year happened to be a leap year - while the calculation behind it has
  always handled the date properly.

### 🖥️ The panel and the donations, read end to end

Two more independent review passes, over the web panel's core and the whole
donation path. Seventeen findings; these are the ones you can see.

- **A panel tab opened before a change made in Discord no longer overwrites it.**
  The form carries the container info the page was rendered with, so saving
  anything in an old tab wrote that back - an info text edited in Discord in the
  meantime was reverted without a word. The panel now notices and leaves that
  container alone, and says which one.
- **A failed channel-permission write no longer discards your container edits.**
  Everything that can be written is written, and the message names both halves.
- **More than 50 channels are no longer silently dropped** - and their
  permission files are no longer deleted along with them.
- **A rule you just created no longer disappears** when an auto-action fires at
  the same moment.
- **Changing one setting no longer rolls a whole save back** when two requests
  overlap.
- **config.json keeps a current copy of the channel permissions again**, so the
  recovery path for lost channel files has something to recover from.
- **Donations**: the public "Broadcast Donation" button brakes like every other;
  a donation the ledger already took is never reported as failed (that invited a
  retry, which booked it twice); a retry is announced once, not twice; a donor
  called Müller is thanked as Müller and no longer as "Mller"; a donation that
  reached no channel, and a monthly appeal that reached nobody, say so instead
  of showing a green tick; one damaged line in the ledger no longer takes the
  whole donation history page down with it; and a too-large amount is refused
  with the actual limit instead of a bare error.
- **A clock correction backwards no longer locks the buttons.** After an NTP
  step back, every button you had used answered "please wait 3610 seconds" for
  the size of the jump.
- **The idle timeout says what it does.** It told you to log in again; with HTTP
  Basic a browser simply replays your credentials, so nothing was asked. With
  two-factor authentication switched on the timeout is real, and the message now
  says that instead.

### 🔍 The Docker layer and the bot's own commands, read end to end

Two more independent passes, over the Docker client and status cache (rebuilt
for v3.0 and never read by anyone but its author) and over the modules that
came out of the cog split. Thirteen findings.

- **A Docker query that timed out no longer empties the container list.** The
  panel showed no containers at all, with no error banner, and did it again
  after every refresh - DDC had not learned there were none, it had failed to
  ask.
- **Switching the Status Watchdog on now works without a restart.** Ticking the
  box and saving did nothing until the next restart, with no hint that one was
  needed - so the monitoring service alerted "DDC is down" about a bot that was
  running perfectly.
- **A container DDC cannot reach is no longer announced as "not found".** An
  auto-action rule firing while Docker was unreachable told you your container
  was gone and skipped the action.
- **"Not found" now means the last query said so**, not that one once did. After
  a container was recreated - which is what an Unraid auto-update does - a later
  unanswerable query could still be shown as a definite "not found".
- **The status display no longer blinks to "Loading".** The cache expired at the
  exact moment the refresh that replaces it started.
- **If more than 50 containers have to be left out, the same ones are left out.**
  The cut followed Docker's own listing order, so a container could vanish from
  the panel and come back without anything about it having changed - and the log
  now names what is missing.
- **/donate always answers.** It was the only command that said nothing at all
  when it failed - in a channel where the bot may not embed links, you saw
  Discord's "thinking" state and nothing else.
- **/donate with donations switched off** says so privately, instead of a "."
  flickering in the channel while you wait on a spinner.
- **The admin overview's buttons brake**, including the two that restart or stop
  every running container, and each has a slider in the panel.
- **Background loops that repeat survive a bad cycle.** Two did not, including
  the watchdog loop itself.
- **Adding an admin in Discord** no longer writes a list that a panel save has
  already overtaken.

### 🐛 Fixed (behaviour you may have seen before v3.0)

- **Discord, 2026-09-27:**
  - three action messages put the button label into a sentence ("could not be processed
    (Restart)", "was sent the (Restart)"); the action now heads the message, "**Valheim** ·
    Restart", with the sentence below it;
  - `/help` under the spam brake posted a public "." into the channel (the same dot had been
    taken out of `/donate` on 2026-09-23);
  - `/help` and the ❓ button were two separately written helps, both out of date - the ❓ one
    named two of seven commands and neither knew the container admin panel, 🔧 or ✕. One
    help serves both now, and a test fails when a registered command is missing from it;
  - a private panel whose ✕ would stand alone on a row (after a select, or after five buttons)
    closes itself after a minute instead; and the container picker's timer no longer deletes the
    admin panel the same message has turned into;
  - the info dialogs no longer strip `@`, `#` and backticks from the info text and the protected
    content ("#1", "@ 20:00", a stored "P@ss#1"); nothing pings since the bot sends with
    AllowedMentions.none(). Tags are still removed.
- **Panel, 2026-09-27:** the channel translation has its nav dot; the last short card of a tab
  (channel translation, Auto-Actions) now lights its dot, and the gap between two cards keeps the
  one above lit; the DeepL tier and the Azure region hide for the other providers (d-flex had
  beaten the inline style); a changed translation setting says it is unsaved, and leaving the
  page asks first.
- **Translations, 2026-09-27:** all 39 languages carry the texts that were still English (about
  8,600), German says "du" throughout, and every catalogue was read in full against the English
  - Malay (an Indonesian-to-Malay replace had broken it: "kandungana" 147 times for container)
  and Serbian (Latin script in a Cyrillic catalogue) were repaired. 240 sentences no code uses
  any more were removed from every catalogue, and a test keeps them from piling up again.

- **Channel translation, read end to end (2026-09-26):**
  - two-way pairs (A->B and B->A) and chains (A->B->C) translated nothing, silently;
  - the global switch reset "show original link" and "provider footer";
  - a deleted target channel or a lost "Send Messages" still paid the provider for every message
    and counted it; now the channel is checked first and only a posted translation counts;
  - every attachment was downloaded in full before its size was checked; a file over the target
    guild's upload limit is now linked instead;
  - DeepL got EN-GB/PT-PT as a SOURCE (400 on every message), Microsoft got "zh" (no such code),
    PT-PT became Brazilian, Google got "nb" for Norwegian;
  - a pair the bot stopped after five failures still showed its switch on - now it carries a
    badge, and saving it gives it another chance;
  - Microsoft Translator always sent the region "global", so a regional Azure key got 401 - there
    is a region field now;
  - a cut text ends in "…" instead of stopping mid-sentence.

- **A container DDC could not ask is no longer reported as offline.** A Docker query that timed
  out was counted as a successful "not running": the overview showed 🔴 and, with a watchdog rule,
  DDC would have alarmed about a container that never went down. The last known state now stays.
- **Big installations get their overviews back.** None of the three overview embeds limited its
  length, and Discord refuses a description over 4096 characters - measured with 200 containers,
  the Admin Overview built 6,662 and was refused, so no overview appeared at all. As many
  containers as fit are shown and the last line says how many are missing - measured with names
  of that length, the Admin Overview shows 120 of them whole and starts naming the rest at 125.
- **A long info text no longer hides a container's info.** The panel's 250-character limit was a
  browser hint only; a longer text made the Info button answer with an error. It is cut at the
  save (and in the embed, for files written by hand).
- **The Web UI password fields line up again** when a label needs two lines (German and others).
- **Your update interval is kept again.** The overview was edited every minute whatever interval
  was configured: a rate limit ("may we repost yet?") was read as a reason ("must we?"), which
  also meant the inactivity rule never got a look in.
- **Live Logs survive a recovered overview.** When DDC recreated an overview a moderator had
  deleted, it swept the channel without the filter that keeps Live Log and auto-action messages -
  and in a channel with both overviews it swept the other one away, which brought it back a
  minute later and swept the first out: one delete and one post per minute.
- **`/control` replaces its admin overview** instead of leaving the old one behind as a second,
  frozen panel with working buttons.
- **A channel switched between status and control mode** is rebuilt at once instead of keeping
  its old panel until the next restart.
- **Honest numbers in the overviews:** data older than one and a half refresh cycles says how old
  it is (that hint could never appear before), a container Docker says does not exist is no
  longer counted as "offline", containers whose details you switched off say so instead of
  showing "—%", and a missing mech animation is explained instead of leaving a broken image.
- **The panel says when a save did not work.** A container file it could not write (usually one
  left behind by a `docker exec` without `-u ddc`) was reported as saved; a mistyped channel ID
  silently deleted that channel's permissions; a heartbeat URL without `https://` disappeared
  without a word; and the info of containers the page did not show - custom text, protected
  content and password - was cleared on every save.
- **A changed language or timezone takes effect at once** again, instead of at the next restart.

### Other

- One source repository: the same build is pushed as `dockerdiscordcontrol/dockerdiscordcontrol`,
  `-linux`, `-mac` and `-windows`. The old platform tags (`:mac`, `:apple-silicon`, `:linux`,
  `:windows`) are discontinued since v2.4.
- `/health` reports whether the proxy or Docker itself is unreachable.
- The "Security Guide" button in the token modal opened a 404; it opens the guide now.

---

## v2.4.1 - 2026-09-22

Security patch. After the v2.4.0 release, GitHub's code scanner (CodeQL) flagged ten places.
Four were real and are fixed (reviews E56-E59); six were checked and are false positives, with
the reasons in `docs/quality/reviews/PASS_E_FIXED.md`. No config migration, no new settings, no
logout. Coming from v2.3.1 or earlier, read the v2.4.0 upgrade notes below first.

### 🔒 Security

- **Error answers without internal error text.** The translation test endpoint (stored API key
  cannot be decrypted) and saving admin container assignments (container list cannot be read)
  returned the raw exception message, which can name paths on the host. The answers now give a
  plain reason; the details are logged. (CodeQL #65, #64)
- **Setup page alerts are text, not HTML.** The first-time setup page inserted server and browser
  messages with `innerHTML`. They are now inserted as text, and the translated messages reach
  the page as JavaScript strings (`|tojson`), so escaped characters are not shown literally.
  (CodeQL #57)
- **`docker-publish.yml` limits its token.** The workflow had no top-level `permissions:` block,
  so its test job ran with the repository's default token rights. It now defaults to
  `contents: read`, and a test holds every workflow to a top-level block. (CodeQL #56)

### Testing

- 5,722 tests (7 new), each fix with a test that failed against the old code.

---

## v2.4.0 - 2026-09-22

Audit release. Every subsystem was reviewed, then a second pass looked specifically at what
changes for **existing installations** on upgrade. 141 findings were fixed, with 564 new
regression tests across 32 test modules.

A second wave (reviews E12-E55) added another 47 fixes and 35 more test modules before release.
The suite is now **5,715 tests**, and every source file in the project carries written evidence
that it was read - 184 of 184, up from the 22 the first wave had covered.

### ⚠️ Upgrade notes

- **You will be logged out once.** The Flask secret key is now stored permanently
  (`config/.flask_secret_key`) instead of being regenerated on every start, and the session
  cookie was renamed to `ddc_session`. Log in again and reload open browser tabs: the first save
  from a stale tab fails with a "session expired" message.
- **Long-dead scheduled tasks are paused, not resurrected.** A missed run used to stop a recurring
  task forever while the Web UI still showed it as active. That is fixed, but reviving months-old
  tasks would fire surprise restarts, so overdue tasks are deactivated once on first start and
  marked in the Web UI with their last run. Thresholds: daily > 2 days, weekly > 14 days,
  monthly > 62 days, yearly > 400 days, cron > twice its interval (at least 1 hour), everything
  else > 2 days. Re-enabling a task computes a fresh next run.
- **The monthly donation message works again** and posts to the configured channels on the 2nd
  Sunday of the month.
- **Migrated v1 installations:** on first start the settings actually in effect are folded into
  `config.json` once (a backup is written first, legacy files are renamed to `*.folded-<ts>`).
  Without this, a password or bot token could have been lost.
- **Your bot token on disk.** On most installations it is stored in plaintext in `config.json`,
  and upgrading does not change that. The **Encrypt token** button now really encrypts it; in
  earlier versions it reported success on v2 installations and changed nothing, so anyone who
  pressed it before still has a plaintext token and should press it again. Where the token was
  already stored encrypted, older versions also wrote a decrypted copy next to it (and into
  `config.json.bak`); that copy is removed on the next save. Nothing is encrypted automatically.
  If the token has sat on disk in plaintext, consider resetting it in the Discord developer portal.
- **Downgrading to v2.3.1:** the mech keeps working (snapshot format unchanged, the interim decay
  field is migrated out on load). But on installations migrated from v1, the one-time fold makes
  `config.json` authoritative while v2.3.1 reads only the old split files, so changed credentials or
  settings would silently fall back. The pre-fold state is in
  `config/backup_<timestamp>_settings_fold/`.

### Security

- The decrypted bot token is no longer written to `config.json`; a token that cannot be decrypted
  is repaired instead of dropped. Protected container-info passwords are no longer stored in
  plaintext either.
- CSRF is enforced for **all** blueprints; no route is exempt. Pages extending the base template
  attach the token automatically; rejected requests return a clear JSON reason. `/api/admin-users`
  was not covered before, so saving admin users always failed.
- The config save no longer accepts arbitrary posted fields (password hash, token, junk keys).
- Session cookie renamed to `ddc_session` with `SameSite=Lax`; the per-request global
  `SESSION_COOKIE_SECURE` switch was removed (it could lock out plain-HTTP LAN users).
- A short `DDC_ADMIN_PASSWORD` is accepted again. Otherwise a fresh install silently stayed in
  first-time-setup mode where `admin/setup` had full access. New passwords require 12 characters;
  existing ones keep working.
- Auto-action regex patterns are validated properly, and each search runs in a separate process
  with a hard 0.5 s budget, so a catastrophic pattern can no longer freeze the bot.

### Discord bot

- Status/Info/Help buttons acknowledge the interaction immediately, so "This interaction
  failed" (Unknown interaction / 10062) no longer appears.
- All Docker SDK calls run off the event loop; this caused repeated container timeouts and the
  flood of "SLOW batched processing" warnings.
- Auto-action rules with more than one container work again (they locked themselves out via the
  global cooldown), honour the "only if running" option, and post a notice when a rule is skipped.
- Stop All / Restart All respect each container's allowed actions and report what they skipped.
- Deleted or renamed containers show ❓ "not found" instead of staying "offline" forever.
- Status fetches run up to 6 in parallel; CPU% shows current load instead of an average since host
  boot. Overviews refresh at least every ~60 s even with a long cache duration.
- Fixed crashes in `/control` error paths, the status path for containers with hidden details, and
  overview building when the mech cache fails. Buttons on messages from the old version keep
  working.

### Scheduler & tasks

- Weekly tasks: the weekday was never written to `tasks.json`, so weekly tasks were dropped on the
  next load; `/schedule_weekly` also stored the wrong day (off by one). Abbreviations are accepted,
  numbers are 1 to 7 (Monday = 1).
- Cron tasks run at all. `croniter` was missing from the image, so they were created and then
  silently deactivated.
- A slightly late task still runs once; anything older is rescheduled instead of being stuck.
- Daily, weekly and yearly runs keep their local time across daylight-saving transitions.
- Scheduled stop/restart wait for the container's configured StopTimeout and are never sent twice.
- Many tasks due in the same minute all run. Yearly tasks no longer skip the current year; Feb 29
  is preserved in leap years.
- Tasks created from Discord use the configured timezone and are checked against the container's
  allowed actions; tasks created in the Web UI always run.

### Web UI

- "Change password" actually changes the password (it previously did nothing and stored the new
  password in plaintext).
- Enter in a text field no longer submits the config form to a 405 page and loses edits.
- Heartbeat (Status Watchdog) settings are saved. Every save used to switch them off.
- The mech difficulty slider loads its current state; saving no longer reports "Failed".
- Donations keep their cents; delete/restore uses a stable id instead of a list index; $0 returns
  a clear error instead of a 500.
- The last channel can finally be deleted.
- Server errors, expired sessions and failed deletes show the real message instead of a generic
  one.
- 118 previously untranslated bot and UI strings are available in all 40 languages, and 3 outdated
  texts were corrected. All 40 language files carry the same key set and the same placeholders.

### Mech & donations

- Power decay is settled on every change: a donation adds to the power you see instead of first
  paying off invisible decay debt. A mech at $0 shows as offline and is eligible for the one-time
  startup gift.
- Deleting or restoring a donation no longer shifts the displayed power or total.
- Level goals use the current member count and are not re-priced by a rebuild.
- A corrupt snapshot or a truncated line in the event log no longer blocks donations or silently
  resets the mech to level 1.
- Animation speed follows the real level.

### Deployment & startup

- New dependencies in the image: `croniter`, `psutil`.
- Docker `HEALTHCHECK` in the image. It ignores `HTTP(S)_PROXY`, so a container with a proxy
  configured no longer reports itself unhealthy (which could make autoheal restart it in a loop).
- `DDC_WEB_PORT` (default 9374) sets the Web UI port; a busy port is retried and reported clearly
  instead of crash-looping.
- An invalid bot token keeps the Web UI reachable and DDC restarts itself as soon as a new token
  is saved. Missing privileged intents are retried automatically (90 s, backing off to 15 min).
- An unwritable `logs` directory falls back to console logging instead of a restart loop.
- The entrypoint only fixes files the app user genuinely cannot use, instead of rewriting
  ownership of everything.
- An invalid `TZ` falls back to UTC with a warning instead of crashing.
- `docker stop` takes ~2 s instead of hitting the 10 s kill timeout.
- **Removed:** `scripts/start.sh` no longer offers the "Python (direct)" run mode. It referenced a
  gunicorn config that does not exist and started bot and web server as separate processes.
  Without Docker it now exits with a pointer to `scripts/rebuild.sh` / the Docker image.

### Follow-up fixes (the items the audit had deferred)

- **Auto-action cooldown is now explicit.** A rule's "Cooldown (Minutes)" always applied *per
  container*, while the code recorded a per-rule timestamp that nothing ever read. The rule
  dialog now has a scope selector: **Per container (default)** keeps the behaviour of every
  earlier release, **Per rule (all containers)** makes one trigger block the whole rule. Rules
  saved by older versions have no scope stored and keep the previous behaviour.
- **`tasks.json` is no longer rewritten on every cycle.** When invalid tasks were dropped, the
  cleanup was written back without checking whether the write succeeded. On a read-only or
  wrongly-owned config mount that repeated on every load. The result is now checked, the failure
  is logged once, and the same failing rewrite is not retried until the set of invalid tasks
  changes.
- **The scheduler no longer blocks the event loop when reading tasks.** `tasks.json` often lives
  on a network or SMB mount; it is now read in a worker thread.
- **Task lookups hand out a copy.** `find_task_by_id()` returned the cached object, so edits made
  in the Web UI leaked into the cache before (and regardless of whether) saving succeeded.
  Container task lists are returned as their own list for the same reason.
- **No absolute developer paths left in the code.** Three services fell back to
  `/Volumes/appdata/dockerdiscordcontrol/...` outside Docker, a path that existed on exactly one
  machine, and for log lookups it was even searched during normal operation. All three now derive
  the project root from their own location, so a checkout anywhere works.
- **Test coverage for the Discord layer.** Five cog modules were untested or barely tested,
  including both message listeners and the password guard for protected container info. They now
  sit between 60% and 93% (`translation_monitor` 91%, `control_helpers` 93%, `auto_action_monitor`
  88%, `autocomplete_handlers` 62%, `enhanced_info_modal_simple` 60%). Overall coverage is
  **71.3%** over 28880 statements with 4388 tests; `docker_control.py` and `control_ui.py` remain
  the weak spot at about 19%.

### Second wave (reviews E12-E55)

Two mechanical scans were written and run over all 183 source files, rather than over the 22 the
first wave had reached. Both were worked to the end.

**In Discord**

- **One container whose image was removed no longer empties the whole list** (reported on
  GitHub against v2.3.1). DDC looked up every container's image with a second request to
  Docker; when an image had been removed from the host - after an update that recreated a
  container, a `docker image prune`, or with the containerd image store - Docker answered
  404, and that single error failed the entire refresh. The web panel showed no containers,
  "Refresh" failed every time, and in Discord a running container was reported as not found.
  The image name is now read from the data Docker already sends with each container: that
  cannot fail this way, and it is one API call fewer per container per refresh.
- **A button or modal that fails now answers you.** py-cord's default handler for a view or modal
  error prints to stderr and never replies, so a failed press left the interaction spinning
  forever. All 25 views and 5 modals were rebased on a common class that logs and answers.
- **A slash command that fails now answers you too.** The error handler was registered for
  `on_command_error`, which is py-cord's **prefix**-command event - and DDC has no prefix
  commands. Slash command errors go to `application_command_error`, where the default prints to
  stderr. The cure had been installed on an event that never fires.
- **One bad cycle no longer ends a background loop.** py-cord retries a task loop only for a
  short list of network errors; anything else ends it permanently and the default handler is a
  bare `print()`. A single unexpected error stopped status updates until the next restart.
- **Start, stop and restart come back with a result** when Docker is unreachable, instead of
  raising. Nine call sites read the answer as "did it work" - the buttons, the admin overview's
  bulk actions, and the scheduled tasks at four in the morning.
- **A broken mech no longer hides the whole container list.**
- **A donor is never left looking at "Processing...".**
- **Every message DDC shows reaches the locale catalogues** - about 1,900 entries across the 40
  languages, for 89 user-facing texts that were English-only, including button labels and
  dropdown placeholders. A ratchet test now fails on the next untranslated string.
- **The container dropdowns page** past Discord's hard 25-option limit. An install with thirty
  containers could not reach five of them from Discord at all.

**In the web panel**

- **The server order you arrange survives saving.** The save read each container's position
  from a form field no template has ever rendered, so every save set every container to
  `order: 999`. The status messages kept their order (they read `server_order.json`); the admin
  overview and both container dropdowns lost it. The order now comes from `server_order`, which
  the page has always sent.
- **"Encrypt token" encrypts.** It looked for the token in the v1 files `bot_config.json` and
  `web_config.json`, which no v2 installation has, and reported success without doing anything.
  It now encrypts the token in `config.json` - checking first that it decrypts back to the same
  token, so the bot can still log in - and the security panel reports what is really stored.
  Encryption happens only when the button is pressed, never on its own at startup.
- **The log tabs answer with text instead of Flask's HTML error page** when Docker is unreachable
  and the log files are missing - which is the moment you open a log tab to find out why.
- **A changed protected-info password takes effect at once.**
- **A failed admin read can no longer erase the admins.**
- **What one channel decides no longer decides it for the others.**
- **A Discord message costs 0 config file reads instead of 2.** The translation monitor listens
  to every message and re-read `channel_translations.json` twice to work out the message was none
  of its business. Measured after deploying: 0.066 ms and 0 file opens per message, from 0.20 ms
  and 2 reads.
- **`_()` costs 0.2 us instead of 18.1 us.** It deep-copied the entire 361-key configuration to
  find out which language to use - once per label, per container, per line.
- **Importing one service no longer imports all of them.**

**Under the floor**

Findings with no symptom yet, each pinned so the first caller is not the one who finds out: the
Docker client pool, the container status service and `get_docker_stats`/`get_docker_info` all
raised where their own return types exist to carry a failure as a value. A stop timeout that went
missing without a word could have dropped a game server to a ten-second shutdown mid-save. Four
pieces of dead state that claimed to count loop health, and three dead log helpers of which one
would have reinstated an already-fixed defect if anyone had reconnected it.

**The tests themselves**

All 4,956 test functions were classified by what their assertions can constrain. Exactly one could
not fail - `assert True` under a test named after the clamping it was meant to check, guarding a
range that had already been wrong once. Five more checked less than their names claimed, including
a security test for path traversal whose only assertion was the return type; deleting the
validation outright left it green.

Then the guards were attacked from the other side: each fix was reverse-applied and the suite
re-run. 26 of 30 could be reverted cleanly, and all 26 turned a guard red. None survived.

Both tools are in the repository - `scripts/review/audit_assertion_strength.py` and
`scripts/review/revert_each_fix.sh` - because a result that cannot be reproduced is not one.

### Behaviour changes to be aware of

| Change | Effect |
|---|---|
| Stop All / Restart All | skip containers whose allowed actions exclude the action |
| Auto-actions "only if running" | now enforced: stopped containers are skipped, with a notice |
| Scheduled tasks from Discord | checked against allowed actions at run time |
| Old, long-dead tasks | paused once on upgrade (see upgrade notes) |
| Monthly donation message | starts posting again |
| Mech | decay debt cleared, startup gift may trigger, animation speed changes |
| CPU% in status | now current load, not an average since boot |
| New passwords | minimum 12 characters |
| Image name shown for a container | the reference the container was created with (e.g. `ich777/steamcmd:valheim`) instead of the image's first tag - usually identical; a container created without a tag now shows it without one |
| "Encrypt token" button | really encrypts the token in `config.json`; before, it reported success and changed nothing. Still only on request - nothing is encrypted at startup |
| Container order after saving | kept as arranged, instead of every container falling back to 999 |

---

## v2.3.1 - 2026-08-08

### Security

- Bumped **cryptography** from `48.x` to **`>=50.0.0`** to resolve **CVE-2026-69247** (GHSA-g6cj-pr64-35w5): a Bleichenbacher timing/error oracle exposed during PKCS#7 `EnvelopedData` decryption (High severity). The previous `<49.0.0` upper bound was widened to `<52.0.0` in line with the requirements policy so future CVE fixes are not blocked.
- Dependency-only patch — no functional changes. Rebuilt and re-released across all platform images.

---

## v2.3.0 - 2026-07-01

### Live game-server player counts

- NEW: Per-container **live player counts** for game servers, shown compactly behind the server name in the Discord status overview (`Name  3/8`) and in the per-container control box (`│ Players: 3/8`), queried via the `opengsq` library.
- NEW: **4 query protocols** — Source/A2S (most Steam survival/shooter games), Minecraft, Satisfactory (app token), Palworld (REST admin password). Token protocols require a per-server credential entered in the container's Info dialog.
- NEW: **Automatic support detection** — probes each online container across all published ports (transport-aware ordering, Steam-query range preferred), auto-detects Source vs Minecraft, and gates the per-server "Players" toggle to servers that actually answer. A 15-minute probe window (reset across downtime), permanent verdicts that survive restart, and a manual **"Test now"** re-check (3 tries, 60s apart) for slow-booting servers.
- NEW: **Guided setup** — the container name/image suggests the protocol, and token protocols make the Info button glow until a credential is entered (only while the player option is enabled).
- ADDED: `opengsq>=3.6.2` dependency (its only dependency, `aiohttp`, is already shipped).
- GUARANTEE: querying is fully non-blocking and best-effort — per-query timeouts, an overall enrichment budget, fire-and-forget support probing, and per-key atomic verdict persistence (no cross-process clobbering); a dead or slow game server never affects the Discord status loop.
- TESTS: **+102 unit tests** (query service, support lifecycle, config, enrichment). Hardened across three independent multi-agent code reviews.
- I18N: all new web-UI strings translated into all **40** supported languages.

---

## v2.2.4 - 2026-06-30

### Alpine 3.24 / Python 3.14 base bump

- CHANGED: Base image **Alpine 3.23.3 → 3.24**, which moves the runtime from **Python 3.12 → 3.14**.
- FIXED: SQLite advisories **CVE-2026-11822** / **CVE-2026-11824** (FTS5 memory corruption) — `sqlite-libs` 3.51.2-r0 → 3.53.2-r0 via the new base.
- CHANGED: `gevent` pinned **25.5.1 → 25.9.1** (25.5.1 has no cp314 wheel; 25.9.1 ships Python 3.14 wheels).
- VALIDATED: Full soak test against a live Discord server before release — the bot connects, fetches containers, and posts overviews with zero runtime errors on Python 3.14; all v2.2.3 fixes (by-ID overview delete, per-channel lock, persistence) work unchanged.

> **Not fixed (no upstream patch exists):** Alpine `busybox` **CVE-2025-60876** (Medium) is still marked "possibly vulnerable" in every Alpine branch (incl. edge). The Dockerfile already runs `apk upgrade`, so a future rebuild will pull the fix automatically once Alpine ships it.

---

## v2.2.3 - 2026-06-29

### Overview/Status message reliability & dependency security

#### 🐛 Duplicate overview messages

- FIXED: Long-lived overview/admin-overview messages (edited in place) were skipped by the
  age-limited channel cleanup once older than 30 days, so a regeneration could post a fresh
  overview on top of the stale one. The tracked overview is now deleted by its known ID first.
- FIXED: Concurrent posters (inactivity regeneration, event recreate, recovery, `/ss`,
  `/control`, initial send, channel hot-reload/teardown) could race and each post a message.
  Every delete+post path is now serialized by a per-channel `asyncio.Lock` with re-validation,
  so two paths can never produce a duplicate.
- NEW: Overview message IDs are persisted to `config/mech_state.json` and restored on startup,
  so a restart can delete the previous overview by ID instead of orphaning it. `save_state` is
  now atomic (temp file + `os.replace`), protecting all persisted state (mech expand/glvl) from
  corruption on a partial write.

#### ✨ Recreate overview below the bot's own messages

- FIXED: The "move overview to the bottom after activity" feature only triggered for foreign
  messages. The bot's own notifications (e.g. restart/update-watcher triggers) buried the
  overview permanently. The inactivity loop now distinguishes the bot's *managed* overview
  (already at the bottom) from a *stray* bot message and re-posts the overview beneath it —
  without ever treating the managed overview as foreign or disturbing in-place editing.
- NEW: Regeneration is skipped while a user is mid-interaction (e.g. expanding the mech).

#### 🔒 Dependencies

- FIXED: `cryptography` bumped to `>=48.0.1` (GHSA-537c-gmf6-5ccf — vulnerable OpenSSL bundled
  in the wheels for all versions `< 48.0.1`).

#### ⚠️ Upgrade note

On the **first restart after deploying this version**, `config/mech_state.json` does not yet
contain the new `channel_overview_message_ids` key, so a pre-existing overview older than 30
days may survive that first regeneration once. It is removed automatically on the next cycle
(self-healing); thereafter the persisted ID prevents duplicates across restarts.

---

## v2.2.2 - 2026-04-26

### Hardening, Performance & Test-Suite Sanitization

#### 🔒 Security Hardening

**Authentication & Sessions:**
- NEW: `/logout` endpoint clears session and forces Basic-Auth re-prompt
- NEW: Session idle-timeout (default 30 min, override via `DDC_SESSION_IDLE_TIMEOUT`)
- NEW: Setup-phase rate-limit (5 req/min) protects the bootstrap window
- NEW: 12-char password policy with complexity (only enforced on `/setup` — existing passwords unaffected)
- CHANGED: `SESSION_COOKIE_SAMESITE` from `Lax` to `Strict`
- CHANGED: `SESSION_REFRESH_EACH_REQUEST` from `True` to `False`

**API & Validation:**
- NEW: SSRF whitelist on Translation API: only `api.deepl.com`, `api-free.deepl.com`, `translation.googleapis.com`, `api.cognitive.microsofttranslator.com` accepted
- NEW: CSRF foundation via Flask-WTF (all blueprints exempted by default — infrastructure ready)
- NEW: `Flask-WTF>=1.2.1,<3.0.0` dependency
- FIXED: `eval()` in translation extraction script replaced with safe `ast.literal_eval()`

**Container & Build:**
- NEW: Alpine base image pinned to multi-arch digest `sha256:25109184c71bd…`
- NEW: `pids: 256` resource limit (fork-bomb protection)
- CHANGED: `requirements-test.txt` `docker` pinned to `==7.1.0` (prod-aligned)
- CHANGED: 17 dependencies gained upper-bound version constraints

#### ⚡ Performance & RAM

- NEW: Locale lazy-loading — initial RAM footprint ~5 MB → ~120 KB
- NEW: Animation disk cache LRU eviction at 200 MB (`DDC_ANIM_DISK_LIMIT_MB`)
- NEW: Waitress thread pool sized by CPU count (`DDC_WAITRESS_THREADS`, range 2..16)
- NEW: Request-scoped config caching (`flask.g._ddc_request_config`)
- NEW: 8 dataclasses migrated to `slots=True` for memory efficiency
- CHANGED: `TEMPLATES_AUTO_RELOAD` defaults to `False` in production (override via `FLASK_ENV=development`)

#### 🧹 Architecture / Bug Fixes

- CHANGED: gevent monkey-patching is now **opt-in** via `DDC_ENABLE_GEVENT=1` — fixes scheduler-vs-asyncio conflicts on default waitress runtime
- FIXED: Scheduler service hosted/standalone modes auto-detected — eliminates "Cannot start scheduler service in existing event loop" warning at boot
- FIXED: `import docker.errors` explicit (was silent `AttributeError` on docker daemon errors)
- FIXED: `pytz.UnknownTimeZoneError` properly caught with UTC fallback in scheduler runtime
- FIXED: `_debug_mode_lock` upgraded `Lock` → `RLock` (re-entry safety after gevent removal)
- NEW: `DDC_CONFIG_DIR`, `DDC_PROGRESS_DATA_DIR`, `DDC_METRICS_DIR` env vars for custom layouts and tests

#### 📋 Logging & Storage

- NEW: Bounded log growth: `discord.log` (10 MB × 5), `bot_error.log` (5 MB × 3), `user_actions.log` (5 MB × 3)
- NEW: Debug-Mode-Toggle UI shows container-restart-required hint (i18n key `web.logs.debug_level_restart_hint`)
- CHANGED: 31 misleading `[DEBUG INIT]` / `[SETUP DEBUG]` log lines in `cogs/docker_control.py` reduced from `INFO` to `DEBUG` level — `discord.log` no longer noisy at boot

#### ✅ Testing & Quality

- 518 tests pass single-pass in container (was 184 with 48 failing pre-audit)
- NEW: 5 dedicated test directories — `security/`, `performance/`, `storage/`, `infrastructure/`, `i18n/`
- NEW: 320+ tests covering all v2.2.2 changes
- NEW: 4 production bugs uncovered and fixed via test sanitization
- Test coverage gate: **27%** (will ratchet up over time)

#### 🧹 Cleanup

- 6 root-level proposal/plan markdown files moved to `docs/archive/{proposals,completed}/`
- Empty placeholder `tests/unit/services/docker/__init__.py` removed (was shadowing real `docker` PyPI package)
- Obsolete `commit_fix.sh` development helper removed
- `.gitignore` extended with `cached_animations/*.cache`, `cached_animations/*.webp`, `cached_displays/*.png|webp` patterns

#### ⚠️ Breaking Changes (Edge Cases)

| Change | Affected Users | Mitigation |
|---|---|---|
| **SSRF whitelist on Translation API** | Self-hosted DeepL / LibreTranslate users | Use one of the four whitelisted hostnames |
| **`SESSION_COOKIE_SAMESITE=Strict`** | Cross-site iframe usage (Organizr, Heimdall etc. with different domains) | Same eTLD+1 setup or open Web UI in a direct tab |
| **30-minute idle timeout** | Long-idle browser tabs | Override: `DDC_SESSION_IDLE_TIMEOUT=<seconds>` (floor 60) |
| **gevent now opt-in** | Legacy gunicorn dev scripts (`scripts/start.sh`) | Set `DDC_ENABLE_GEVENT=1` if needed; standard waitress runtime works without it |

#### 🆕 New Environment Variables

| Variable | Default | Purpose |
|---|---|---|
| `DDC_ENABLE_GEVENT` | unset (off) | Re-enable gevent monkey-patching |
| `DDC_SESSION_IDLE_TIMEOUT` | `1800` | Session idle timeout (seconds, floor 60) |
| `DDC_WAITRESS_THREADS` | auto | Web UI thread pool size (2..16) |
| `DDC_ANIM_DISK_LIMIT_MB` | `200` | Animation disk cache cap (0 disables) |
| `DDC_CONFIG_DIR` | `/app/config` | Override config directory |
| `DDC_PROGRESS_DATA_DIR` | (auto) | Override mech progress data directory |
| `DDC_METRICS_DIR` | (auto) | Override performance metrics directory |

#### 🔄 Upgrade Notes

Standard upgrade is a simple container restart — no manual migration needed:
1. Pull the new image (Community App auto-update or `docker compose pull`)
2. Restart the container
3. Existing config (`config/config.json` + `config/containers/*.json`) loads as before
4. Existing 6+ char passwords still work for login (12-char rule applies only to `/setup`)
5. Review the Breaking Changes table above if you use self-hosted translation, embedded iframes, or rely on long-idle sessions

---

## v2.1.2 - 2025-11-28

### Unraid/NAS Permission Fix + Mobile UI

#### 🔧 Permission Handling (Hardened)

**PUID/PGID Support:**
- NEW: PUID/PGID environment variables for custom user/group mapping
- NEW: Automatic permission fixing at container startup
- FIXED: Container failed to start on Unraid due to volume permission issues
- IMPROVED: Clear error messages with NAS-specific guidance

**Supported NAS Systems:**
| System | PUID | PGID |
|--------|------|------|
| Unraid | 99 | 100 |
| Synology | 1026 | 100 |
| TrueNAS | 568 | 568 |
| QNAP | 1000 | 1000 |

**Entrypoint Hardening:**
- Input validation for PUID/PGID (numeric, 1-65534)
- Handles UID/GID conflicts with existing system users
- Reuses existing groups if GID matches
- Graceful fallbacks for edge cases
- NFS `root_squash` handling

#### New Discord Command

- **`/addadmin`** - Add admin users directly from Discord
  - Opens modal to enter Discord User ID
  - In Control channels: Any user can add admins
  - In Status channels: Only existing admins can add new admins
  - Full German and French translations

#### 📱 Mobile UI Improvements

- Web UI now fully responsive on mobile devices
- Mech display stacks vertically on small screens
- Channel tables scroll horizontally on mobile
- Log buttons wrap properly on narrow screens
- Donation buttons stack with spacing on mobile

---

## v2.1.1 - 2025-11-27

### Hot-Reload & Bug Fixes

#### 🔥 Hot-Reload Configuration

Most settings now take effect immediately without container restart:

**Hot-Reload Supported:**
- Container selection, order, display names, actions
- Channel permissions and admin users list
- Web UI password, language, and timezone
- Spam protection settings

**Requires Restart:**
- Bot Token changes
- Guild ID changes

#### 🔒 Security & Permissions

- IMPROVED: Strict channel separation
  - `/ss` only works in status channels
  - `/control` only works in control channels
- FIXED: Missing permission check for `/control` command

#### 🐛 Bug Fixes

- FIXED: Channel config files saved with name instead of Discord ID
- FIXED: UpdateNotifier wrong method name (`mark_notification_shown`)
- FIXED: ConfigService missing `_get_default_channels_config` attribute
- IMPROVED: Recreation logic with better bot message detection
- IMPROVED: Safety checks for `bot.user` and `application_id`

---

## v2.1.0 - 2025-11-26

### Auto-Action System & Status Watchdog

#### 🤖 Auto-Action System (AAS)

Intelligent container automation that monitors Discord channels and triggers actions:

**Features:**
- Game Server Auto-Updates - Restart when update bots announce new versions
- 🔗 Universal Webhook Control - Trigger from CI/CD, monitoring, GitHub Actions
- 📝 Flexible Triggers - Keywords (with fuzzy search) or regex patterns
- 🛡️ Built-in Safety - Cooldowns, protected containers, atomic locking
- 🔒 Zero Attack Surface - Outbound only, no exposed APIs

**Technical Implementation:**
- State file migration with automatic key correction
- Atomic check-and-set for cooldowns (`acquire_execution_lock`)
- 500ms regex timeout protection (ReDoS prevention)
- Comprehensive input validation (Snowflake IDs, regex patterns, ranges)
- Form data preservation in Web UI

#### 🔔 Status Watchdog

Dead Man's Switch monitoring:
- Get alerts when DDC goes offline
- Simple setup with Healthchecks.io or Uptime Kuma
- Only outbound HTTPS pings - no tokens shared
- Compatible with 20+ monitoring services

#### 🏗️ Architecture Improvements

- Single-process architecture (removed supervisord & gunicorn)
- 65% RAM reduction - from ~200MB to 60-70MB typical usage
- Unified logging system with consistent formatting
- Service-first architecture with single point of truth
- Cleaner codebase with reduced complexity

---

## v2.0.0 - 2025-11-18

### Major Release - Complete Rewrite

Production-ready release with multi-language support, performance improvements, and security enhancements.

#### EVERYTHING via Discord

- Live Logs Viewer - Monitor container output in real-time
- Task System - Create, view, delete tasks (Once, Daily, Weekly, Monthly, Yearly)
- Container Info System - Custom info and password-protected info
- Public IP Display - Automatic WAN IP detection with custom port support
- Full container management (start, stop, restart, bulk operations)

#### 🌍 Multi-Language Support

- Full Discord UI translation in German, French, and English
- Complete language coverage for all buttons, messages, and interactions
- Dynamic language switching via Web UI settings
- 100% translation coverage across entire bot interface

#### 🤖 Mech Evolution System

- 11-stage Mech Evolution with animated WebP graphics
- Continuous power decay system for fair donation tracking
- Premium key system for power users
- Visual feedback with stage-specific animations

#### ⚡ Performance Improvements

- 16x faster Docker status cache (500ms → 31ms)
- 7x faster container processing through async optimization
- Smart queue system with fair request processing
- Ultra-compact image (less than 200MB RAM usage)

#### 🔒 Security & Infrastructure

- Alpine Linux 3.22.2 base (94% fewer vulnerabilities)
- Production-ready security hardening
- Enhanced token encryption and validation
- Flask 3.1.1 and Werkzeug 3.1.3 (all CVEs resolved)

#### 🔐 Security Fixes

Eight CodeQL security alerts resolved:
- DOM-based XSS vulnerabilities in Web UI (High)
- Information exposure through exceptions (Medium)
- Incomplete URL substring sanitization (Medium)

---

## Version History

Previous versions (v1.x) were development releases. Version 2.0.0 is the first production-ready release.

For detailed development history, see the repository commit history.
