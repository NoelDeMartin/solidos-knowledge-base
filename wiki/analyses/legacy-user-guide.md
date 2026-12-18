---
type: analysis
title: Legacy user guide (old interface feature map)
description: Feature and naming map of the legacy SolidOS Databrowser Frontend user guide, which describes the old interface, with the old names stated and the gaps for the new interface.
sources:
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/user-guide-legacy/_source.md
  - resource: ../../raw/user-guide-legacy/_manifest.csv
  - resource: ../../raw/user-guide-legacy/appendix/userroles.md
  - resource: ../../raw/user-guide-legacy/views/addressbook/userguide.md
  - resource: ../../raw/user-guide-legacy/views/chat/userguide.md
  - resource: ../../raw/user-guide-legacy/views/friends/userguide.md
  - resource: ../../raw/user-guide-legacy/views/longchat/userguide.md
  - resource: ../../raw/user-guide-legacy/views/meeting/userguide.md
  - resource: ../../raw/user-guide-legacy/views/notepad/userguide.md
  - resource: ../../raw/user-guide-legacy/views/profile/userguide.md
  - resource: ../../raw/user-guide-legacy/views/scheduledevent/userguide.md
  - resource: ../../raw/user-guide-legacy/views/sharing/userguide.md
  - resource: ../../raw/user-guide-legacy/views/source/userguide.md
  - resource: ../../raw/user-guide-legacy/views/underthehood/userguide.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "legacy user guide repository commit 9b7b02b (2022-11-19); software version of the described interface not stated"
  period: 2022-04/2022-11
  interface: old
---

# Legacy user guide (old interface feature map)

The legacy guide is the user guide of the "SolidOS Databrowser Frontend" from the SolidOS userguide repository, snapshotted at commit 9b7b02b dated 2022-11-19 and marked `interface: old`, `status: legacy` [src: raw/user-guide-legacy/_source.md]. The README was last changed 2022-11-17 and the view pages 2022-04-21 [src: raw/user-guide-legacy/_manifest.csv]. The 24 screenshots of the guide are not in the snapshot, so icon and layout details cannot be read [src: raw/user-guide-legacy/_source.md].

**How to read this page.** Every name below is the old-interface name, the name used in the guide for the interface it describes. The guide does not say what these features are called or look like in the new interface; wherever a name differs in the new interface, the guide gives no information, so the new interface is "not documented" by this source. Per the answer scope rule, use this page for questions about the old interface or panes that are still old, and say so. Authority: the legacy guide ranks below current docs, meetings and changelog [src: raw/user-guide-legacy/_source.md]. Concept pages are linked where a taxonomy label matches an old name (a match by label, not a statement that the behaviour is the same).

## Name map (old-interface names)

| Old-interface name (this guide) | Taxonomy concept that carries this label | Note |
|---|---|---|
| Your storage | [Storage menu item](../concepts/storage-menu-item.md) (altLabels "Storage", "Your storage") | The new-interface name is not given here; the taxonomy lists "Storage" as the other label. Which interface uses which is not documented by this guide. |
| Your stuff, with panels "Private things" and "Public things" | [Dashboard](../concepts/dashboard.md) (altLabel "Your stuff") | |
| Show your profile / Edit your profile (menu items) | [Profile pane](../concepts/profile-pane.md) (altLabel "Profile view") | |
| Preferences, with Role and Trusted applications | [Preference pane](../concepts/preference-pane.md) | |
| Address Book | [Contacts pane](../concepts/contacts-pane.md) (altLabel "Address book") | |
| Friends (view of `foaf:knows`) | [Social pane](../concepts/social-pane.md) (altLabel "Friends pane") | |
| Chat (short), Long Chat | [Chat pane](../concepts/chat-pane.md) (altLabels "Chat", "Long chat") | |
| Issue Tracker | [Issue tracker](../concepts/issue-tracker.md) | |
| Source (view) | [Source pane](../concepts/source-pane.md) (altLabel "Source view") | |
| Sharing (view) | [Manage access](../concepts/manage-access.md) (altLabel "Sharing view") | |
| Slideshow | [Image pane](../concepts/image-pane.md) (match by function, not by label) | |
| Video | [Video pane](../concepts/video-pane.md) (match by function) | |
| Folder (view), "tree" | [File tree](../concepts/file-tree.md) / [Container](../concepts/container.md) (altLabel "Folder") | |
| Views (also "panes") | [Pane](../concepts/pane.md) (altLabel "View") | The guide says views are also known as panes [src: raw/user-guide-legacy/appendix/userroles.md] |
| Dropdown menu behind the profile photo, top right | [Account menu](../concepts/account-menu.md) (altLabel "user menu") | |

Sources for the names: the README sections and view pages listed below.

## Introduction and accessing data

SolidOS is described as "your de-facto default interface to Solid"; navigating to a pod root URL shows its public data; views are chosen with icons below the header, and clicking the Solid icon top-left returns to the default view. When viewing another person's pod you must add that pod's origin as a trusted app on your own profile, and for Developer or Power User features there you must make your preferences file (often `/settings/prefs.ttl`) world-readable [src: raw/user-guide-legacy/README.md] (old interface).

## Log in and log out

Click **Log in**, then in the "Select your Identity Provider" dialog enter a WebID and click **Go** or pick a provider from the list; a server-specific Login dialog follows (the form varies with the server version). Log out via the dropdown behind the profile image, **Log out** [src: raw/user-guide-legacy/README.md] (old interface). How login looks in the new interface: not documented here; see [authentication and fetching](authentication-and-fetching.md) for the developer side.

## Pod functionality

- **Navigation.** The Solid logo shows the Home view; the Folder view shows folders and resources as a tree with expand and collapse; a folder URL can be typed in the browser address bar [src: raw/user-guide-legacy/README.md] (old interface).
- **Viewing data.** Open a resource by its expand icon. View options depend on the resource type and your role(s). Each icon is a toggle button; dragging a resource name to the tab bar opens it in a new tab [src: raw/user-guide-legacy/README.md] (old interface).
  - Primary views: Address Book, Chat, Dokieli (client-side editor for article publishing), Friends, Issue Tracker, Long Chat, Meeting, Note Pad, Scheduled Event, Slideshow.
  - Alternate views: About, Folder, Source, Sharing, Under the Hood.
  - Developer views: Data, Data as N3, RDF/XML.
- **Creating data.** Click the Create icon of a folder and pick: Address Book, Chat, Dokieli (file name must end in `.html`), Folder, Long Chat, Meeting, Note Pad, Scheduled Event, Source (text files such as Turtle, JSON, RDF, ShEx and SHACL shapes). Dropping a file on the Create button uploads it to that folder [src: raw/user-guide-legacy/README.md] (old interface).
- **Deleting data.** Done in the Under the Hood view [src: raw/user-guide-legacy/README.md] (old interface). In the new interface, see [Delete](../concepts/delete.md) (not documented by this guide).

## Context-Free Functionality

This is a README section name. It says that via SolidOS you can reach and maintain resources within your own account even after navigating to a different pod. Access it through the dropdown behind your profile photo, or by clicking the Solid logo in the header and then a tab [src: raw/user-guide-legacy/README.md] (old interface). Variants of the term for searching: "context-free", "context free", "contextfree". Its subsections:

- **Show your profile.** Shows your public profile as others see it, in the Profile view.
- **Your stuff.** Resources created in your pod (for example address books) can be marked private and/or public; links then appear under the **Private things** and **Public things** panels. The Address Book tools "Public Link to this Address Book" and "Personal Note of this Address Book" and the Meeting options "Public link to this meeting" and "Personal note of this meeting" feed these panels [src: raw/user-guide-legacy/README.md; raw/user-guide-legacy/views/addressbook/userguide.md; raw/user-guide-legacy/views/meeting/userguide.md] (old interface).
- **Preferences.** Reached via the Solid logo and the Preferences tab, or the dropdown. It holds: **Role** (default users see all standard social views; optional Developer role shows Data, N3 and RDF views; optional Power User role shows additional views such as Note Pad and Meeting; a browser refresh is needed after changes); **Manage your trusted applications** (an allowlist table with Add by Application URL and Access Modes, Update, Delete); **Delete your Solid account** (redirects to the server's delete page; all data is deleted and cannot be restored) [src: raw/user-guide-legacy/README.md] (old interface).
- **Edit your profile.** Public profile: photos by drag and drop, contact information (addresses, phones, emails), public contacts by dropping WebIDs on the target icon, and background and highlight colours [src: raw/user-guide-legacy/README.md] (old interface).
- **Your storage.** A menu item opening an overview of the resources in your own pod's storage, always your WebID's storage even when visiting another pod. To see another storage: (1) add more `space:storage` triples to your WebID profile document (full URI `http://www.w3.org/ns/pim/space#storage`), or (2) visit the other pod, log in and authorise it; it then appears as an extra option in the header dropdown [src: raw/user-guide-legacy/README.md] (old interface; "Your storage" is the old name, per the taxonomy "Storage" is the other label of [Storage menu item](../concepts/storage-menu-item.md); which interface uses which is not documented by this guide).

## View pages

Each page is one file under `views/`. Four of the eleven files contain only a title and a one-line description: **Chat**, **Long Chat**, **Note Pad** (called "Notepad" in the file path) and **Scheduled Event** [src: raw/user-guide-legacy/views/chat/userguide.md; raw/user-guide-legacy/views/longchat/userguide.md; raw/user-guide-legacy/views/notepad/userguide.md; raw/user-guide-legacy/views/scheduledevent/userguide.md]. For those four the guide gives no usage instructions beyond the one-line descriptions in the README and appendix: Chat is "a short chat session" (used by the Meeting view), Long Chat "a multi-day chat session", Note Pad "a multi-user notepad", Scheduled Event has no description beyond its name and the appendix entry "Schedule: a scheduled event" [src: raw/user-guide-legacy/README.md; raw/user-guide-legacy/appendix/userroles.md]. New-interface behaviour of Chat, Notepad and Scheduled Event: not documented.

- **Address Book** (old interface). Maintain contacts and groups. Contact details open in the Profile view, where they can be edited; search bar at the top; **New Contact** (a contact must belong to at least one group); delete by hovering and using the Remove icon; groups: **New Group**, delete group, per-group sharing ("Set specific sharing for the group", "Stop specific sharing for this group") with sharing groups Owners, Editors, Posters, Submitters and Viewers. Tools: sharing of the address book, Check Individual Card Access for Selected Groups, Find Duplicate Cards, Find Individuals with no Group, Public Link to this Address Book, Personal Note of this Address Book, Load Main Index, Statistics [src: raw/user-guide-legacy/views/addressbook/userguide.md].
- **Friends** (old interface). From **Show your profile**, click the Friends icon to list friends (the `foaf:knows` predicate); a friend's profile opens in a new tab; add a friend by dragging the icon left of the WebID in the browser address bar onto the list (use the whole WebID including `#me`); remove via the Remove icon on hover [src: raw/user-guide-legacy/views/friends/userguide.md]. The guide describes this as drag and drop in the old interface; for the new interface's friends list (drop target on the social pane) see [Social pane](../concepts/social-pane.md) and the solid-panes README [src: raw/docs/solid-panes/README.md] (new/current, not from the legacy guide).
- **Profile** (old interface). Shows the public profile of a WebID and its public friends. Icons: About, Contact view, Person view, public friends with a link to the profile as basic data resource, Source, Under the Hood. If you have edit permission you can edit in the Contact and Person views, add friends by dragging a WebID onto the Basic Information target, and remove friends via hover [src: raw/user-guide-legacy/views/profile/userguide.md].
- **Meeting** (old interface; also "Meetulater"). Schedule a meeting with attendees and capture information: title, location, start and end dates, comments, optional tools; background colour of tabs; Public link and Personal note. Attendees are added by dragging a WebID onto the tab bar, which creates an **Attendees** tab. Tools that can be added: Participants, Schedule Poll, Agenda (stated as currently disabled), Shared Notes (a multi-user Note Pad), Chat, Actions (an Issue Tracker), Video Call (depends on browser iFrame rules and camera permissions), Sharing, Meeting. Meeting materials by URL can be dropped onto the tab bar and shown in an iFrame [src: raw/user-guide-legacy/views/meeting/userguide.md].
- **Sharing** (old interface). Controls who can access folders and data resources and with which permission (read, create, update, delete). Sharing groups: Owners, Editors, Posters, Submitters, Viewers. By default resources inherit the parent folder's permissions; use "Set the sharing of folder contents separately from the sharing for the folder" and "Stop specific sharing for this folder/file". Custom sharing adds a User, Group, Everyone, Authenticated Agent, Bot or Trusted Applications entity, moves entities between groups by drag and drop and removes them with the Remove icon [src: raw/user-guide-legacy/views/sharing/userguide.md]. See [Manage access](../concepts/manage-access.md) and [Access control](../concepts/access-control.md) for the taxonomy concepts; the new interface's sharing is not documented by this guide.
- **Source** (old interface). View and edit the source of a data resource (for example Turtle or HTML); edit and save buttons below the panel; saved only if syntax-checked as valid and you have write access; cancel discards edits [src: raw/user-guide-legacy/views/source/userguide.md]. See [Source pane](../concepts/source-pane.md).
- **Under the Hood** (old interface). Shows information about the resource, including its URL and how it could be edited directly, and allows deletion. The prerequisite is to log in, open Preferences from the profile image menu and select both _Power user_ and _Developer_ under "User types". To delete: open the resource, click the Under the Hood icon, hover left of the Refresh icon to reveal the Remove icon, click it and confirm with **Delete file**; refresh the browser for the deletion to show in the Folder view [src: raw/user-guide-legacy/views/underthehood/userguide.md]. The README names this icon "Under the Hood" and says it gives access to 'under the hood' functionality; the solid-panes README lists an "internals pane" for URI and HTTP fetch history, whose relation to Under the Hood is not documented [src: raw/user-guide-legacy/README.md; raw/docs/solid-panes/README.md].

## Roles appendix

The appendix explains that views (panes) shown for a resource depend on the user's roles, to avoid overwhelming new users; an exception may be made for views that make sharing easier; roles are stored in the settings file, private by default. Its table of views and user types [src: raw/user-guide-legacy/appendix/userroles.md] (old interface):

- **Default:** Address Book, Basic Preferences, Chat - Long, Dokieli, Folder, Home, Profile, Sharing, Social, Source, Trusted Applications, Video.
- **Power User:** Chat - Short, Form, Issue Tracker, Meeting, Note Pad, Playlist, Schedule, Slideshow.
- **Developer:** Data, N3, RDF/XML, Under the Hood.

The solid-panes README (a current source) says roles are used to limit the number of panes presented to new users, linking to the userguide repository; whether roles still exist in the new interface is not documented by the legacy guide [src: raw/docs/solid-panes/README.md].

## Inconsistencies inside the guide

- The README's Role section links "Meeting" to the Notepad page, while the appendix links it to the Meeting page [src: raw/user-guide-legacy/README.md; raw/user-guide-legacy/appendix/userroles.md].
- The README lists Under the Hood among the Alternate views while the appendix classifies it as a Developer view; the Under the Hood page itself requires both Power user and Developer roles [src: raw/user-guide-legacy/README.md; raw/user-guide-legacy/appendix/userroles.md; raw/user-guide-legacy/views/underthehood/userguide.md].
- The README's Slideshow and the appendix agree on the function, but the appendix classes Slideshow as Power User while the README lists it among Primary views without a role [same sources].

## Related

[solidos](../concepts/solidos.md), [pane](../concepts/pane.md), [storage menu item](../concepts/storage-menu-item.md), [dashboard](../concepts/dashboard.md), [repositories](repositories.md), [authentication and fetching](authentication-and-fetching.md).
