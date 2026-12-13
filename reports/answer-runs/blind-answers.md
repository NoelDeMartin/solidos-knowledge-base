# Blind answer list
Score each answer with the seven categories of the Scoring sheet. The key is in key.json: do not open it until all answers are scored.

---

## Q1. In the current release, from the Databrowser, how do I get to the files and folders in my pod?

**Answer A**

Only the old interface is documented; not confirmed for the new interface (the new-interface route is not documented). In the legacy guide: click the Solid logo to show the Home view, then open the Folder view (view icons sit just below the header). The folders and data resources of the root folder appear as a tree that you navigate by expanding and collapsing. Alternatively, choose "Your storage" from the dropdown menu (opened by clicking your profile image, top right), which shows a folder view of your own WebID's storage. You must be logged in, and you only see what you have read permission for.

Sources cited: raw/user-guide-legacy/README.md

**Answer B**

Only the old interface is documented; not confirmed for the current (new) interface. Old-interface (legacy user guide) steps: if necessary, click the Solid logo to display the Home view, then display the Folder view. The folders and data resources in the root folder are shown as a tree, which you navigate by expanding and collapsing folders and resources. You can also type the URL of a folder or resource in the browser address bar to go straight to it. Alternatively, navigate to the pod's root URL and use the View icons below the header (e.g. Folder view).

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. In the old interface: navigate to the root URL of your pod in a web browser (e.g. https://suser.solidcommunity.net). You see the public data, and you can switch views with the View icons below the header, e.g. the Folder view. If needed, click the Solid logo to show the Home view, then open the Folder view. The folders and data resources in the root folder are shown as a tree that you navigate by expanding and collapsing. You can also type the URL of a folder or resource in the browser address bar. You only see data you have read access to.

Sources cited: raw/user-guide-legacy/README.md

---

## Q2. Does the current mashlib version display all my storages?

**Answer A**

Not documented for the current mashlib version or the new interface (the sources only record that mashlib 3.7.2 was published; nothing says how it displays storages). Only the old interface is documented; not confirmed for the new interface: there, "Your storage" always shows just the storage of your own WebID, not all storages. Further storages are displayed only if you add extra `space:storage` triples to your WebID profile, or log in at another person's Pod and authorize it; only resources readable with your WebID are shown.

Sources cited: raw/user-guide-legacy/README.md, raw/meetings/2026_11_25.md

**Answer B**

Not documented

Sources cited: none

**Answer C**

Not documented

Sources cited: none

---

## Q3. How do I display more of my own storages in SolidOS?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. In the old interface (menu item "Your storage"), there are two options for showing more storages: (1) add more triples with the same predicate to your WebID Profile Document, e.g. `:me space:storage <https://suser.solidcommunity.net> .` (the full URI of space:storage is <http://www.w3.org/ns/pim/space#storage>); only resources readable with your WebID will be visible. (2) Navigate to the other pod and log in; you are prompted to authorize that pod to access your pod, and if you authorize it, its store appears as a new option in the dropdown header menu.

Sources cited: raw/user-guide-legacy/README.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. Two options: (1) Add more triples with the predicate `space:storage` to your WebID profile document (profile/card), e.g. `:me space:storage <https://suser.solidcommunity.net> .`; the full predicate URI is `<http://www.w3.org/ns/pim/space#storage>`, so check the prefix. (2) Navigate to the other Pod and log in; you are prompted to authorize that Pod to access your Pod, and if you authorize it, its store appears as a new option in the dropdown header menu. Only resources readable with your WebID are visible.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented (the "Your storage" menu item); not confirmed for the new interface. Two options: (1) Add more storages in your WebID profile document (profile/card) with additional triples using the same predicate, e.g. `:me space:storage <https://suser.solidcommunity.net> .` The full URI of the predicate is <http://www.w3.org/ns/pim/space#storage>. You will only see resources readable with your WebID. (2) Navigate to a person's Pod and log in. You are asked to authorize that Pod to access your Pod; if you authorize it, that Pod's store appears as a new option in the dropdown header menu.

Sources cited: raw/user-guide-legacy/README.md

---

## Q4. How can I view a private resource?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. In the old interface, resources you create in your Pod can be defined as private and/or public, and links to them appear in the "Private things" and/or "Public things" panels for easy access. Otherwise, you can view any folder or resource you have access to: navigate to the containing folder, open the resource by clicking the expand icon next to it, then click the appropriate view icon. The Sharing view shows/updates who has permission to the resource.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. Log in (Log in button, choose identity provider, enter credentials); after login you can view all data in the Pod to which you have read permission. Navigate to the folder (Folder view) and open the resource with its expand icon. Resources you defined as private are also linked in the "Private things" panel ("Your stuff") for easy access. If you lack read access, the owner must grant it through the Sharing view.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. In the old interface, resources you create can be defined as private and/or public, and links to them are displayed in the "Private things" and "Public things" panels of "Your stuff" for easy access. You can also navigate to the folder containing the resource and open it by clicking the expand icon next to it; you can view any folder or resource to which you have access. The Sharing view shows and lets you update who has permission on the resource.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md

---

## Q5. Why can I not access someone's resource in their storage?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. Likely causes per the legacy guide: you are not logged in or lack read permission (you only see data you may read, and the owner controls access via the Sharing view); or, when viewing another person's Pod, the origin of that Pod has not been added as a trusted app on your own profile, or you have not authorized that Pod to access your Pod when prompted at login. Developer/PowerUser features there also need your preferences file (often /settings/prefs.ttl) to be world-readable.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. Possible reasons in the old interface: you can only view resources to which you have access (read permission); you will only see resources readable with your WebID. Sharing permissions on a resource can be set for specific users, groups, bots, authenticated agents, trusted apps or everyone, so you may not be in that list. When viewing another person's pod, you must add that pod's origin as a trusted app on your own profile, and to use Developer or PowerUser features your preferences file (often /settings/prefs.ttl) must be world-readable. When visiting another pod you are also prompted to authorize that pod to access your pod; without this the storage cannot be accessed and displayed.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. Possible reasons in the old interface: you can only view resources you have access to (readable with your WebID), and a resource's sharing permissions (Sharing view) control which users, groups, agents, trusted apps or everyone can access it; by default resources inherit permissions from the parent folder unless specific sharing is set. When viewing another person's pod, you must add that pod's origin as a trusted app on your own profile, and when logging into another pod you must authorize that pod to access your pod. Developer/Power User features there also require your preferences file (e.g. /settings/prefs.ttl) to be world-readable.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md

---

## Q6. Why can it happen that I do not see a specific view for a given type of resource?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. In the legacy databrowser guide, which view options are displayed depends on the type of resource selected and on your preferred role(s). If the resource is of a well-known type it opens automatically in the matching view; if not, you have to click the appropriate view icon yourself. Primary, Alternate and Developer views are grouped separately, so a given view may not be shown for your selected resource type or role. (Scope: old interface, legacy user guide.)

Sources cited: raw/user-guide-legacy/README.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. In the legacy user guide, the view options shown depend on the type of resource selected and on your preferred role(s). If the resource is of a well-known type it opens automatically in that view; if not, you must click the appropriate icon. Views are grouped as Primary, Alternate and Developer views, so a given view may simply not be offered for that resource type or role.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented for this; not confirmed for the new interface. In the legacy guide, the views offered depend on the type of resource selected and on the user's selected role(s): by default only the standard social views are available, and advanced views appear only if an optional advanced role is selected in Preferences (a browser refresh is needed for role changes to take effect). If a resource is of a well-known type it opens automatically in its view, otherwise the user clicks the appropriate icon. An exception may be made to the views shown for a resource if it makes sharing easier. How this works in the new interface is not documented (the 2026-11 meeting only notes that the pane list is finite and strictly controlled in the SolidOS codebase, and that pane registration order affects which pane renders a type).

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/appendix/userroles.md, raw/meetings/2026_11_25.md

---

## Q7. Can SolidOS display docx files now?

**Answer A**

Not confirmed as available. Scope: new interface, team meeting of 2026-11-25. A contributor implemented Word (.docx) rendering using a dynamically imported package called "docx viewer", in the human-readable pane. The team then decided docx rendering should be moved to a dedicated office pane in a separate branch, kept open for several releases, and not included in the grant work goal for now. Concerns were also raised that docx cannot be edited with the source pane and that deleting docx files is difficult. The sources do not say it is released.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

Not confirmed as released (new interface, 2026-11). In the 2026-11-25 meeting a contributor reported adding Word (.docx) support to the human-readable pane (using a dynamically imported 'docx viewer' package), with a pull request out for review. The key decisions then say docx rendering should be moved to a dedicated office pane in a separate branch, kept open for several releases and not part of the grant work goal; the detailed discussion records this as a proposal needing more discussion. The sources do not say the docx support has been merged or released.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

New interface (meeting of 2026-11-25): .docx rendering was implemented in the human-readable pane using a dynamically imported "docx viewer" package. The team decided it should be moved to a dedicated office pane in a separate branch, kept open for several releases, and not included in the grant work goal for now. The passages do not state that docx display is part of a released version, so whether it works now is not confirmed. Open concerns: docx is not a text type, cannot be edited with source, and a deletion problem was noted.

Sources cited: raw/meetings/2026_11_25.md

---

## Q8. Why is human readable pane not rendering videos?

**Answer A**

Scope: new interface, team meeting of 2026-11-25. A contributor had moved video (and image) handling into the human-readable pane and deleted the separate pane files, but this was not merged. The team decided that image and video must be moved back into their own panes. The human-readable pane was meant for things the browser can handle by itself (e.g. HTML via iframe); video is different, and a separate pane gives control over start/stop controls. A separate video pane was already registered above it and always rendered video first. Merging or splitting panes is postponed until dynamically loadable panes are worked on.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

New interface (meeting of 2026-11-25): the human-readable pane was originally meant for things the browser can handle by itself (for example HTML via iframe). Video needs control over start/stop, so it belongs in a separate pane. A contributor had moved video and image into the human-readable pane and deleted the separate pane files, but the team decided image and video must be moved back into their own panes as before. Consolidation is postponed until dynamically loadable panes are worked on. So video is meant to be rendered by the separate video pane, not the human-readable pane.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

In the new interface (2026-11 meeting), the human-readable pane is meant for things the browser can handle by itself (via iframe, e.g. HTML) and text content types; the browser cannot handle video well and a separate pane is wanted for control such as start/stop. A separate video pane registered above the human-readable pane always rendered video first, even though the human-readable pane already listed video as an allowed type. An attempt to move video and image into the human-readable pane was reversed: video and image are restored as their own panes, with merging postponed until dynamically loadable panes are worked on.

Sources cited: raw/meetings/2026_11_25.md

---

## Q9. What does the source-pane do?

**Answer A**

Scope: mixed interface. The source-pane is a Solid-compatible source code editor for the solid-panes system, extracted from the solid-panes monolith. It can create a new source code file and display and edit an existing one. For data files (such as Turtle) the syntax is checked before saving. After selecting it as a view of a file, the pen icon switches to editing mode, the check mark saves, and cancel (X) aborts editing. It returns a headless source-pane-source-provider and loads SourceEditorCard only when Source is selected, to be mounted beneath solid-ui-file-explorer-provider. JavaScript files (.js, .mjs, .cjs) offer and prefer Source. If the lazy-loaded editor fails to start, it shows an error state with a Try again action.

Sources cited: raw/docs/source-pane/README.md

**Answer B**

Scope: mixed interface (source-pane README). The source pane is a Solid-compatible source code editor for the solid-panes system, extracted from the solid-panes monolithic repository. It lets you create (mint) a new source code file and display and edit an existing one. For data files such as Turtle, the syntax is checked before saving. After selecting the pane as a view of a file, the pen icon switches to editing mode, the check mark saves, and the cancel (X) button aborts editing. It returns a headless source-pane-source-provider and loads SourceEditorCard only when Source is selected, to be mounted beneath solid-ui-file-explorer-provider. JavaScript files (.js, .mjs, .cjs) offer and prefer Source. If the lazy-loaded editor fails to start, it shows solid-ui-error-state with a Try again action.

Sources cited: raw/docs/source-pane/README.md

**Answer C**

The source pane is a Solid-compatible source code editor for the solid-panes system, extracted from the solid-panes monolithic repository. It can mint a new source code file and display and edit an existing one. Once selected as a view of a file, the pen icon switches to editing mode, the check mark saves the file back and the X cancels; data files such as Turtle are syntax-checked before saving. JavaScript files (.js, .mjs, .cjs) offer and prefer Source even if MIME metadata is missing or the file is typed as an LDP container. It returns a headless source-pane-source-provider, lazy-loads SourceEditorCard only when selected, and is mounted beneath solid-ui-file-explorer-provider; on startup failure it shows an error with a user-triggered Try again. (Scope: README, mixed interface; the legacy guide's Source view likewise displays and edits the source of data resources.)

Sources cited: raw/docs/source-pane/README.md, raw/user-guide-legacy/views/source/userguide.md

---

## Q10. What bundler does SolidOS stack use?

**Answer A**

Scope: mixed interface. Only the source-pane README gives a tech stack: JavaScript, Vite, Eslint, SolidOS. So Vite is the tool listed for the source-pane; the passage does not label it a bundler or state a bundler for the whole SolidOS stack. A bundler for the wider SolidOS stack is not documented in the passages.

Sources cited: raw/docs/source-pane/README.md

**Answer B**

Vite. The source-pane README lists Vite in its tech stack (JavaScript, Vite, Eslint, SolidOS), with a dev server on localhost:5173 and settings in vite.config.mts. The 2026-11 meeting also lists 'migrate all repos to vite' among next steps, which suggests not all repositories use Vite yet. Documented only for the source-pane package; the wider stack's bundler is not otherwise documented.

Sources cited: raw/docs/source-pane/README.md, raw/meetings/2026_11_25.md

**Answer C**

Scope: mixed interface. The source-pane's tech stack lists JavaScript, Vite, Eslint and SolidOS, so Vite is the bundler/build tool listed there. The passages do not state a bundler for the whole SolidOS stack, so this is only confirmed for the source-pane.

Sources cited: raw/docs/source-pane/README.md

---

## Q11. Why would an error message appear if I try to save a HTML page?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. HTML is one of the data resources that can be viewed and edited in the Source view. When you save, the source is syntax checked based on the type of data resource. If it is valid it is saved; otherwise an error message describes the issue, and it must be corrected before the resource can be saved. You also need write access to the resource to save edits. The source-pane README (mixed scope) likewise says the syntax of an edited data file is checked before it is saved back.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/docs/source-pane/README.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. In the legacy Source view, saving an edited data resource (e.g. Turtle, HTML) first syntax-checks the source. If it is valid it is saved; otherwise an error message describes the issue, which must be corrected before the resource can be saved. Saving also requires write access to the resource. The source-pane README (mixed interface) likewise says the syntax of a data file is checked before it is saved back, but names only Turtle as an example, not HTML.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/docs/source-pane/README.md

**Answer C**

Only the old interface is documented (legacy Source view user guide); not confirmed for the new interface. When you save from the Source view, the source is syntax checked according to the type of data resource. If it is valid it is saved; otherwise an error message describes the issue and it must be corrected before the resource can be saved. Saving also requires write access to the resource. The source-pane README (mixed scope) similarly says data files such as Turtle are syntax-checked before saving, but does not mention HTML specifically.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/docs/source-pane/README.md

---

## Q12. How can I view a Turtle file?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. Navigate to the resource, open it with the expand icon, and select the Source view (alternate view: displays the source of a text file). Turtle is named as a data resource that can be viewed and edited via the Source view. The Developer views Data, Data as N3 and RDF/XML can also display the resource. The source-pane README (mixed scope) says the Source pane displays and edits an existing file.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/user-guide-legacy/README.md, raw/docs/source-pane/README.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. In the legacy SolidOS Databrowser, navigate to the resource and select the Source view; the source of data resources such as Turtle is then displayed (it can also be edited via the edit icon). The source-pane README (mixed interface) says that once the source pane is selected as a view of a file, the pen icon switches to editing mode, and that Turtle is syntax-checked before saving.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/docs/source-pane/README.md

**Answer C**

Only old-interface (legacy user guide) and mixed-scope material is documented; not confirmed for the new interface. In the legacy databrowser: navigate to the resource and open it with the expand icon, then pick a view icon. The Source view (an alternate view) displays the source of a text file, and data resources such as Turtle can be viewed and edited there. Developer views (Data, Data as N3, RDF/XML) can also display the resource. The source-pane README (mixed scope) says that once the source pane is selected as the view of a file, the pen icon switches to editing mode.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/user-guide-legacy/README.md, raw/docs/source-pane/README.md

---

## Q13. Can I see JSON in a color coded syntax in SolidOS next release?

**Answer A**

New interface (meeting of 2026-11-25): a contributor reported finishing work on JSON that is colour-coded and refreshed, with a PR out for review. Whether it ships in the next release is not confirmed: the next release is to happen only when the file explorer is completely finished, regardless of the state of other things.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

Not confirmed for a specific release. New interface (team meeting 2026-11-25): a contributor reported having worked on JSON, described as colour-coded and refreshed, as part of the human-readable pane work. A PR was out for review. The passages do not say that this will ship in the next release.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

Not confirmed. In the 2026-11-25 meeting (new interface) a contributor reported working on JSON in the human-readable pane (colour-coded and refreshed), with a pull request out for review. No source says this work is merged or part of the next release. The meeting says the next release (3.2.0) happens only once the file explorer is completely finished, so whether the colour-coded JSON ships in it is not documented.

Sources cited: raw/meetings/2026_11_25.md

---

## Q14. What text content types can human readable pane render?

**Answer A**

New interface (meeting of 2026-11-25): the human-readable pane includes HTML, Markdown, JSON, plain text and an iframe (the iframe displays HTML and another type whose name is ambiguous in the transcript). PDF (redesigned) and Markdown improvements were decided to stay in the pane for now. Word (.docx) rendering was also added, but it was questioned as not a text content type and proposed to move to a separate office pane. The intended idea is that the pane holds only text content types.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

New interface, 2026-11-25 meeting: a contributor confirmed the human-readable pane includes HTML, Markdown, JSON, plain text and an iframe (the iframe displays HTML), plus one further format whose name is ambiguous in the transcript. The PDF redesign and Markdown improvements stay in the pane for now. Word (.docx) support was also added, but docx is proposed to move to a dedicated office pane. A maintainer said the idea was for the pane to hold only text content types.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

New interface (team meeting 2026-11-25): the human-readable pane includes HTML, Markdown, JSON, plain text, and an iframe (which displays HTML), plus an item transcribed ambiguously as "Zocally". Word (.docx) rendering and a PDF redesign were also added, but docx was questioned as not being a text content type. The meeting decided image and video go back into their own panes, while the Markdown improvements and PDF redesign can stay for now.

Sources cited: raw/meetings/2026_11_25.md

---

## Q15. What text content types does human readable pane not render?

**Answer A**

No text content type is documented as excluded. The meeting (2026-11-25, new interface) only says that video and image must be moved back into their own separate panes, so the human-readable pane does not render them (they are not text types). Word (.docx) is not a text content type and was proposed to move to a dedicated office pane. Excel rendering was not added. Markdown and PDF stay in the pane for now, with dedicated panes possibly considered later.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

Not documented

Sources cited: none

**Answer C**

No source lists text content types the pane does not render. The 2026-11-25 meeting (new interface) decided image and video go back to their own separate panes (so they are not in the human-readable pane). Word (.docx) is not a text content type and is proposed to move to a dedicated office pane, though that needed more discussion. Dedicated Markdown or PDF panes may be considered later, but those stay in the human-readable pane for now.

Sources cited: raw/meetings/2026_11_25.md

---

## Q16. What new content types can SolidOS display?

**Answer A**

New interface (team meeting 2026-11-25, scope: new, current): the human-readable pane includes HTML, Markdown, JSON, plain text and an iframe (which shows HTML and a further type transcribed as "Zocally", spelling uncertain). Markdown improvements and a PDF redesign were added to that pane. Image and video were to be moved back into their own separate panes (decision), so they are displayed by dedicated panes. The passages do not say which of these types are newly supported rather than already supported.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

New interface (2026-11 team meeting): Word (.docx) support was newly added to the human-readable pane (via a dynamically imported "docx viewer" package; PR out for review). Proposal, not a decision to be finalised: move docx into a dedicated office pane in a separate branch. Other work in the same pane improves already-listed types: a PDF redesign, colour-coded refreshed JSON, Markdown improvements. Image and video are being moved back into their own separate panes. Excel rendering was considered but not done. Whether this is released is not documented.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

New interface (meeting of 2026-11-25): the human-readable pane includes HTML, Markdown, JSON, plain text and an iframe (which displays HTML), plus a transcription-ambiguous "Zocally" entry. Markdown handling was improved and PDF was redesigned there. Image and video were moved into the human-readable pane but the decision was that they must be moved back into their own separate panes. The sources do not label any of these types explicitly as "newly added".

Sources cited: raw/meetings/2026_11_25.md

---

## Q17. Is there a chat functionality in the file explorer?

**Answer A**

Not documented for the new interface or the file explorer: the file explorer passages (source pane integration, 2026-11-25 meeting) do not mention chat. Only the old interface is documented; not confirmed for the new interface or file explorer. In the legacy databrowser user guide, Chat (a short chat session) and Long Chat (a multi-day chat session) exist as views for resources and as resource types you can create in a folder.

Sources cited: raw/user-guide-legacy/README.md

**Answer B**

Not documented

Sources cited: none

**Answer C**

Not documented for the new file explorer: the sources do not define the file explorer's features, and the 2026-11 meeting does not tie any chat feature to it. Only the old interface is documented (not confirmed for the new interface): the legacy Folder view shows the resources in a container as a tree, and from a folder you can create Chat (short chat) or Long Chat (multi-day chat) resources with the Create icon; these open in their own Chat views.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/appendix/userroles.md, raw/meetings/2026_11_25.md

---

## Q18. Why do I need access to a resource?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. Access/permission determines what you can do with a resource: you can view the contents of folders and data resources to which you have access (read access to navigate), create new resources only in folders where you have create access, delete resources only where you have delete permission, and save edits in the Source view only with write access. Solid lets you control who can access folders and resources and with what permission (read, create, update, delete). You also must log in to reach your own data and data shared with you.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md, raw/user-guide-legacy/views/source/userguide.md, raw/user-guide-legacy/views/underthehood/userguide.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. In the legacy user guide, access determines what you can do: you can view the contents of folders and data resources to which you have access, navigate data to which you have read access, and delete resources only if you have delete permission. Sharing permissions on a resource can be set to give access to specific users, groups, bots, authenticated agents, trusted applications or everyone. Resources inherit their parent folder's permissions by default.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md, raw/user-guide-legacy/views/underthehood/userguide.md

**Answer C**

Only the old interface is documented (legacy user guide); not confirmed for the new interface. Access determines what you can do with a resource: you can view the contents of folders and data resources to which you have access, you need write access to save edits in the Source view, and you need delete permission to delete a resource. Access is granted through the sharing permissions of a resource, which can be given to specific users, groups, bots, authenticated agents, trusted applications, or everyone. Third-party applications also have to be added as trusted before they can access data in your Pod.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md, raw/user-guide-legacy/views/underthehood/userguide.md, raw/user-guide-legacy/views/source/userguide.md

---

## Q19. How do I delete a resource?

**Answer A**

New interface: the 2026-11 meeting only plans to move Delete "out of internal and into the 3 dot menu"; steps and whether it is done are not documented. Only the old interface has steps (not confirmed for the new interface): you need delete permission and, under Preferences, the Power user and Developer user types. Open the resource, click the Under the Hood icon, hover left of the Refresh icon until a red Remove icon appears, click it, then confirm with the Delete file button. Refresh the browser to see the deletion in the Folder view.

Sources cited: raw/meetings/2026_11_25.md, raw/user-guide-legacy/views/underthehood/userguide.md, raw/user-guide-legacy/README.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. In the legacy databrowser, you need delete permission on the resource. Navigate to and open the resource, click the Under the Hood icon, hover to the left of the Refresh icon in the displayed panel so the Remove icon appears, click Remove, then confirm by clicking the "Delete file" button. Refresh the browser for the deletion to show in the Folder view.

Sources cited: raw/user-guide-legacy/views/underthehood/userguide.md, raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented (legacy user guide); not confirmed for the new interface. You need delete permission for the resource. 1) Navigate to and open the resource. 2) Click the Under the Hood icon. 3) In the displayed panel, hover to the left of the Refresh icon so a Remove icon appears. 4) Click the Remove icon. 5) Confirm by clicking the "Delete file" button. Tip: refresh your browser for the deletion to show in the Folder view.

Sources cited: raw/user-guide-legacy/views/underthehood/userguide.md

---

## Q20. Why do I need context free functionality?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. The legacy guide says that via context-free functionality you can access and maintain resources within your own account even after navigating to a different Pod. It is reached from the dropdown menu under your Profile photo (top right), or partly by clicking the Solid logo in the header and choosing a tab. No further rationale is given.

Sources cited: raw/user-guide-legacy/README.md

**Answer B**

Only the old interface is documented (legacy user guide); not confirmed for the new interface. Context-free functionality lets you access and maintain resources within your own account even if you have navigated to a different Pod. It is reached from the profile-photo dropdown menu in the top-right corner (or via the Solid logo tabs) and includes things like your profile, "Your stuff" (links to your private and public things) and Preferences, such as managing trusted applications.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. In the legacy user guide, context-free functionality lets you access and maintain resources within your own account even if you have navigated to a different Pod. It is reached via the Profile photo dropdown menu (or the Solid logo tabs) and includes your profile, Your stuff (links to private/public things), and Preferences such as managing trusted applications (which must be added to the allowlist before using third-party apps).

Sources cited: raw/user-guide-legacy/README.md

---

## Q21. How does SolidOS decide which pane to show for a selected item?

**Answer A**

Not documented

Sources cited: none

**Answer B**

New interface (meeting 2026-11-25): the documentation is only partial. Each pane implements an interface (name, icon, label, render function) and is registered, at compile time or runtime. The human-readable pane lists the content types it allows, but a separate video pane "registered above it" always rendered video first, so registration order determines which pane takes a type first. The full selection algorithm is not documented in these passages.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

No complete rule is documented for the new interface; only individual rules are. (2026-11 meeting, new interface) Pane registration order matters: a separate video pane registered above the human-readable pane always rendered video first, even though the human-readable pane also listed video. (Source-pane README, mixed interface) JavaScript files (.js, .mjs, .cjs) offer and prefer the Source pane even when MIME metadata is missing or the server types the file as an LDP container. For the general rule, only the old interface is documented; not confirmed for the new interface: the available views depend on the resource type and the user's selected role(s) (Default, Developer, Power User), and a resource of a well-known type is opened automatically in its view, otherwise the user clicks the appropriate icon; an exception may be made if it makes sharing easier.

Sources cited: raw/meetings/2026_11_25.md, raw/docs/source-pane/README.md, raw/user-guide-legacy/README.md, raw/user-guide-legacy/appendix/userroles.md

---

## Q22. Why is there a tree file structure shown on the left side of the file explorer?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. The legacy user guide says the Folder view displays the resources within a container in a tree view, and that the folders and data resources in the root folder are shown as a tree you navigate by expanding and collapsing. It does not state why the tree sits on the left side. For the new file explorer, no passage explains the tree layout.

Sources cited: raw/user-guide-legacy/README.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. The legacy user guide says the folder and data resources in the root folder are displayed as a tree so you can navigate through the data you can read, by expanding and collapsing folders and data resources. It does not mention a left side placement or the new file explorer. Scope: old interface, legacy user guide.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Not documented

Sources cited: none

---

## Q23. Can I switch to a different pane for the same resource?

**Answer A**

Yes, per the mixed-scope source-pane docs (not confirmed specifically for the new interface). Panes act as selectable views of a resource: the source pane is described as a view of a file that you select, its editor loads only when Source is selected, and for JavaScript files it "offers and prefers" Source. The passages do not describe the switching UI in the new interface.

Sources cited: raw/docs/source-pane/README.md

**Answer B**

Yes, as documented for the old interface only; not confirmed for the new interface. In the legacy guide, for a selected resource you click the icon of the desired view (primary, alternate such as About, Folder, Source, Sharing, Under the Hood, and developer views such as Data, N3, RDF/XML, depending on resource type and your roles); the icons are toggle buttons, and clicking again closes the view. For the new interface, the source-pane README (mixed) only says the user selects Source as a view of a file, and the editor loads only when Source is selected; a general view/pane switcher for the new interface is not documented.

Sources cited: raw/user-guide-legacy/README.md, raw/docs/source-pane/README.md

**Answer C**

Only indirectly documented, and the scope is mixed (not clearly new interface). The source-pane README speaks of selecting the Source pane "as a view of a file", loading the editor only when Source is selected, and JavaScript files offering and preferring Source. This implies a resource can be viewed through different panes/views, but the passages do not describe a switching control or procedure for the new interface.

Sources cited: raw/docs/source-pane/README.md

---

## Q24. Which mashlib release will contain the docx release?

**Answer A**

Not documented

Sources cited: none

**Answer B**

Not documented

Sources cited: none

**Answer C**

Not documented

Sources cited: none

---

## Q25. Why do some files open automatically and some not?

**Answer A**

Only the old interface documents the general rule; not confirmed for the new interface. In the legacy guide, if the selected resource is of a well-known type it opens automatically in that view; otherwise you click the appropriate icon. The mixed-scope source-pane docs add one case: JavaScript files (.js, .mjs, .cjs) offer and prefer Source even when the server omits MIME metadata or wrongly types the file as an LDP container.

Sources cited: raw/user-guide-legacy/README.md, raw/docs/source-pane/README.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. According to the legacy user guide, if the selected resource is of a well-known type, it is automatically opened in that view; if not, you click the appropriate icon to choose a view. Scope: old interface, legacy user guide.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. In the legacy guide, if the selected resource is of a well-known type it is opened automatically in its view; otherwise you click the appropriate icon. Which views are offered also depends on the resource type and the user's selected role(s); an exception may be made if it makes sharing easier. For example, the address book should be displayed automatically (if not, click its icon).

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/appendix/userroles.md, raw/user-guide-legacy/views/addressbook/userguide.md
