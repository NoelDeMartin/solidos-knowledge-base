# Blind answer list
Score each answer with the seven categories of the Scoring sheet. The key is in key.json: do not open it until all answers are scored.

---

## Q1. In the current release, from the Databrowser, how do I get to the files and folders in my pod?

**Answer A**

Only the old interface is documented; not confirmed for the new interface (no source describes this for the current release). Old interface: log in, open the dropdown menu in the top-right corner (click your profile photo) and select "Your storage"; a folder view of your storage (an overview of all resources in your Pod) is displayed. Alternatively, click the Solid logo to show the Home view, then open the Folder view; the folders and data resources in the root folder are shown as a tree that you expand and collapse. You only see resources you have read access to.

Sources cited: raw/user-guide-legacy/README.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface (legacy user guide). Click the Solid logo if necessary to display the Home view, then display the Folder view. The folders and data resources in the root folder are shown as a tree, which you navigate by expanding and collapsing folders and resources. You can also enter the URL of a folder or resource in the browser address bar to go directly to it. To open another pod, navigate to its root URL; you see the public data and can switch views with the icons below the header.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented (legacy user guide); not confirmed for the current/new interface. In the old Databrowser: if necessary click the Solid logo to show the Home view, then open the Folder view (the folder icon below the header). The folders and data resources in the root folder are shown as a tree, which you navigate by expanding and collapsing folders. Tip: you can also enter the URL of a folder or resource in the browser address bar to go straight to it. You can also start by navigating to the root URL of the pod in a browser and then choosing the Folder view icon.

Sources cited: raw/user-guide-legacy/README.md

---

## Q2. Does the current mashlib version display all my storages?

**Answer A**

Not documented for the current mashlib / new interface: the sources only record that mashlib 3.7.2 was published and say nothing about storages. Only the old interface is documented; not confirmed for the new interface: the "Your storage" menu item always shows only the storage of your own WebID (your personal storage), even when you are visiting another Pod. Further storages appear only if you add them (extra space:storage triples in your profile, or logging in at another person's Pod and authorizing access), and only resources readable with your WebID are visible.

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

Not documented

Sources cited: none

**Answer B**

Only the old interface is documented; not confirmed for the new interface. Two options: (1) Add more triples with the same predicate to your WebID profile document, e.g. `:me space:storage <https://suser.solidcommunity.net> .` (full predicate URI <http://www.w3.org/ns/pim/space#storage>; make sure the prefix is correct). Only resources readable with your WebID will be visible. (2) Navigate to the other Pod and log in; you are prompted to authorize that Pod to access your Pod (required, otherwise your storage cannot be displayed). If you authorize it, the other store appears as a new option in the dropdown header menu.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented (legacy user guide, "Your storage" menu item); not confirmed for the new interface. Two options: (1) Add more storage triples to your WebID profile document (profile/card), using the same predicate as your existing storage, e.g. `:me space:storage <https://suser.solidcommunity.net> .` The full URI of space:storage is <http://www.w3.org/ns/pim/space#storage>. You will only see resources readable with your WebID in those pods. (2) Navigate to the other pod and log in; you are prompted to authorize that pod to access your pod. If you authorize, the new pod's store appears as a new option in the dropdown header menu.

Sources cited: raw/user-guide-legacy/README.md

---

## Q4. How can I view a private resource?

**Answer A**

Only the old interface is documented; not confirmed for the new interface (legacy user guide). Resources you define as private are linked in the "Private things" panel (and public ones in "Public things") for easy access. Otherwise, navigate to the folder containing the resource, open it by clicking the expand icon next to it, and click the appropriate view icon (e.g. Source, Folder, Sharing). You can view any folder or data resource to which you have access. The Sharing view shows and updates who has permissions on the resource.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md, raw/user-guide-legacy/views/source/userguide.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. You must log in (Log in button, choose your identity provider/WebID, enter username and password); after login you can view the data to which you have read permission. Navigate to the folder, open the resource (expand icon) and pick a view. Resources you defined as private are also linked in the "Private things" panel ("Your stuff"). The Sharing view shows/updates who has read, create, update or delete permission on a resource.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md

**Answer C**

Only the old interface is documented (legacy user guide); not confirmed for the new interface. Resources you define as private are linked in the "Private things" panel (under "Your stuff") for easy access. Otherwise navigate to the folder containing the resource and open it by clicking the expand icon next to it; you can view it if you have access to it. The Sharing view (padlock icon) shows and lets you update who has which permissions (Owners, Editors, Posters, Submitters, Viewers) on the resource. The Source view shows the source of a text file.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md, raw/user-guide-legacy/views/source/userguide.md

---

## Q5. Why can I not access someone's resource in their storage?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. Likely causes: you are not logged in or your WebID lacks read permission for that resource (you only see data you have read access to, and sharing permissions are set per resource by the owner via the Sharing view); and when viewing another person's pod, you need to add that pod's origin as a trusted app on your own profile. Developer/Power User features on another person's pod also need your preferences file (often /settings/prefs.ttl) to be world-readable.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md

**Answer B**

Only the old interface is documented (legacy user guide); not confirmed for the new interface. Possible reasons from the guide: you can only view folders and resources to which you have access, and you will only see resources readable with your WebID; sharing permissions for a resource can be set for specific users, groups, bots, authenticated agents, trusted apps or everyone, so you may not have been granted access. When viewing another person's pod, you must add that pod's origin as a trusted app on your own profile, and you must authorize the other pod to access your pod when you log in. For Developer or PowerUser features, your preferences file (often /settings/prefs.ttl) must be world-readable.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface (legacy user guide). Likely causes: you can only view resources you have access to (readable with your WebID); the resource's sharing permissions (Owners, Editors, Posters, Submitters, Viewers, specific users, groups, authenticated agents, trusted apps, or everyone) may not grant you access, and resources inherit permissions from the parent folder unless specific sharing is set. When viewing another person's pod, you must add that pod's origin as a trusted app on your own profile, and you are prompted to authorize the other pod to access yours. For Developer or Power User features, your preferences file (often /settings/prefs.ttl) must be world-readable.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/sharing/userguide.md

---

## Q6. Why can it happen that I do not see a specific view for a given type of resource?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. In the legacy databrowser, which views are offered depends on the type of resource selected and on your preferred role(s). If the resource is of a well-known type it opens automatically in the matching view; otherwise you have to click the appropriate icon. Views are grouped as Primary, Alternate and Developer views, so some (e.g. Developer views) may only appear for certain roles. Editing in Source view also needs write access.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/source/userguide.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. In the legacy Databrowser user guide, which view options are displayed depends on the type of resource selected and on your preferred role(s). If the resource is of a well-known type it opens automatically in that view; if not, you have to click the appropriate icon. Developer views, for example, are role-dependent. Scope: old interface, legacy user guide.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. In the legacy guide, the view options shown depend on the type of resource selected and on the user's selected role(s). By default all users get the standard social views; advanced views appear only if an optional advanced role is selected in Preferences (a browser refresh is needed for role changes to take effect). A resource of a well-known type opens automatically in its view, otherwise you click the appropriate icon. An exception may be made to the views shown for a resource if it makes sharing easier. For the new interface, the 2026-11 meeting only shows that pane choice also depends on registration order: a separate video pane registered above the human-readable pane always rendered video first. A complete rule for the new interface is not documented.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/appendix/userroles.md, raw/meetings/2026_11_25.md

---

## Q7. Can SolidOS display docx files now?

**Answer A**

New interface (meeting of 2026-11-25): a contributor implemented Word (.docx) rendering using a dynamically imported package called "docx viewer", and it was discussed as sitting in the human-readable pane. The team decided, however, that docx rendering should move to a dedicated office pane in a separate branch, kept open for several releases and not included in the grant work goal for now. The sources do not say that docx display has been released, so it is not confirmed as generally available. Docx also cannot be edited with the source pane, and deleting docx files was reported as a problem.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

Partly, and not settled. In the 2026-11 meeting (new interface), a contributor reported finishing Word (.docx) support in the human-readable pane (using a dynamically imported 'docx viewer' package), with a pull request out for review. The meeting then decided docx rendering should move to a dedicated office pane in a separate branch, kept open for several releases and not part of the grant work goal; the detailed discussion records this as a proposal needing more discussion. A maintainer also said docx is not a text content type. No source confirms that docx display is released.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

Not confirmed as a released feature. Per the 2026-11-25 team meeting (new interface, current), docx rendering was implemented in the human-readable pane using a dynamically imported "docx viewer" package. The team then decided that docx rendering should be moved to a dedicated office pane in a separate branch, kept open for several releases, and not included in the grant work goal for now. The sources do not say it is available in a release. Scope: new interface, meeting of 2026-11-25.

Sources cited: raw/meetings/2026_11_25.md

---

## Q8. Why is human readable pane not rendering videos?

**Answer A**

New interface (meeting of 2026-11-25): the human-readable pane is meant for things the browser can handle by itself (e.g. HTML via iframe) and, per a maintainer, for text content types. Video is different, as the browser does not handle it well and start/stop controls are wanted, so video should remain a separate pane. A separate video pane, registered above the human-readable pane, always rendered video first. A contributor had moved video and image into the human-readable pane, but the team decided they must be moved back into their own panes; consolidation is postponed until dynamic panes. The human-readable pane covers HTML, Markdown, JSON, plain text, iframe and PDF.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

Per the 2026-11-25 team meeting (new interface, current): a contributor had moved the video and image panes into the human-readable pane, but the team decided this must be reverted. The human-readable pane was meant for things the browser can handle by itself (e.g. HTML via iframe) and, per a maintainer, text content types. Video is different: the browser does not handle it well and control over start/stop is wanted, so video stays in its own separate pane, and image and video panes are restored as separate panes (consolidation postponed until dynamic panes). A separate video pane registered above the human-readable pane always rendered video first. Scope: new interface, 2026-11-25.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

By decision (2026-11 meeting, new interface), video is not meant to be rendered by the human-readable pane. That pane was meant for things the browser can handle by itself (via iframe, e.g. HTML) or text content types. The browser cannot handle video well and a pane is wanted that controls start/stop, so video stays in its own separate video pane. Earlier, the human-readable pane already listed video as an allowed type, but a separate video pane registered above it always rendered video first. A contributor moved video and image into the human-readable pane, but the meeting decided to move them back into their own panes; merging or splitting is postponed until dynamically loadable panes are worked on.

Sources cited: raw/meetings/2026_11_25.md

---

## Q9. What does the source-pane do?

**Answer A**

The source-pane is a Solid-compatible source code editor for the solid-panes system, extracted from the solid-panes monolithic repository. It lets you mint a new source code file and display and edit an existing one. When a data file (such as Turtle) is edited, the syntax is checked before it is saved back. Once the pane is selected as a view of a file, the pen icon switches to editing mode, the check mark saves, and the cancel (X) button aborts editing. It returns a headless source-pane-source-provider and loads SourceEditorCard (the lazy-loaded editor) only when Source is selected, and it is mounted beneath solid-ui-file-explorer-provider. JavaScript files (.js, .mjs, .cjs) offer and prefer Source. Scope: mixed interface.

Sources cited: raw/docs/source-pane/README.md

**Answer B**

Scope: mixed interface. The source-pane is a Solid-compatible source code editor for the solid-panes system, extracted from the solid-panes monolithic repository. It lets you mint a new source code file and display and edit an existing one. When a data file (such as Turtle) is edited, the syntax is checked before saving. Once selected as a view of a file, the pen icon switches to editing mode, the check mark saves, and cancel (X) aborts editing. It integrates with the file explorer (headless source-pane-source-provider, loading SourceEditorCard only when Source is selected), prefers Source for JavaScript files (.js, .mjs, .cjs), and shows an error state with a Try again action if the lazy-loaded editor fails to start.

Sources cited: raw/docs/source-pane/README.md

**Answer C**

The source pane is a Solid-compatible source code editor for the solid-panes system. It can create (mint) a new source code file and display and edit an existing one. Once selected as a view of a file, the pen icon switches to editing mode, the check mark saves the file back, and the X cancels editing. Data files such as Turtle are syntax checked before saving. JavaScript files (.js, .mjs, .cjs) offer and prefer Source even if MIME metadata is missing or the server types them as LDP containers. It is a headless provider that loads SourceEditorCard only when Source is selected, mounted beneath solid-ui-file-explorer-provider, and shows a 'Try again' error state if the editor fails to start. (The legacy guide calls the equivalent the Source view.)

Sources cited: raw/docs/source-pane/README.md, raw/user-guide-legacy/views/source/userguide.md

---

## Q10. What bundler does SolidOS stack use?

**Answer A**

Scope: mixed interface. The only bundler-related information is in the source-pane README, whose tech stack lists JavaScript, Vite, Eslint and SolidOS, so the source-pane uses Vite. The passages do not state which bundler the overall SolidOS stack uses.

Sources cited: raw/docs/source-pane/README.md

**Answer B**

Vite. The source-pane README lists its tech stack as JavaScript, Vite, Eslint and SolidOS, with a Vite dev server (vite.config.mts) and npm run build. The 2026-11 meeting also lists 'migrate all repos to vite' among next steps, so other repositories were not all on Vite at that time. Which bundler each other SolidOS package uses is not documented.

Sources cited: raw/docs/source-pane/README.md, raw/meetings/2026_11_25.md

**Answer C**

Only partly documented. The source-pane README (mixed scope) lists Vite in its tech stack (JavaScript, Vite, Eslint, SolidOS) and builds with npm run build. The passages do not state which bundler the whole SolidOS stack uses.

Sources cited: raw/docs/source-pane/README.md

---

## Q11. Why would an error message appear if I try to save a HTML page?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. In the old Source view, the source is syntax checked based on the type of data resource being edited when you save. If it is valid, it is saved; otherwise an error message describes the issue, and the issue must be corrected before the resource can be saved. HTML is named as a resource type viewable and editable via the Source view. You also need write access to the resource to save edits. The source-pane README (mixed scope) likewise says the syntax of an edited data file (such as turtle) is checked before it is saved back. Scope: old interface, legacy user guide.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/docs/source-pane/README.md

**Answer B**

Because the source is syntax checked when you save. Based on the type of data resource being edited (the legacy guide names Turtle and HTML as examples), a valid source is saved; otherwise an error message describes the issue and it must be corrected before the resource can be saved. You also need write access to the resource to save edits. The source-pane README (mixed interface) confirms the syntax check before saving for data files such as Turtle, but does not name HTML. Only the old interface (legacy Source view) explicitly documents the HTML case; not confirmed for the new interface. Separately, if the lazy-loaded source editor fails to start, the source pane shows an error state with a 'Try again' action; the file is not changed.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/docs/source-pane/README.md

**Answer C**

Only the old interface (legacy user guide, Source view) documents this; not confirmed for the new interface. When you save edits in the Source view, the source is syntax checked according to the type of data resource. If it is valid it is saved; otherwise an error message describes the issue and it must be corrected before the resource can be saved. The guide also notes you need write access to the data resource to save edits. The current source-pane README (mixed scope) only says that for data files such as Turtle the syntax is checked before saving; it does not mention HTML. It also says that if the editor fails to start, an error state with a 'Try again' action is shown, and that such a startup failure does not change the file.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/docs/source-pane/README.md

---

## Q12. How can I view a Turtle file?

**Answer A**

Only the old interface is documented for the steps; not confirmed for the new interface. In the old SolidOS Databrowser: navigate to the folder containing the file, open the resource with the Expand icon, then click an appropriate view icon. The Source view (Alternate Views, 'Display the source of a text file') shows the source of data resources such as Turtle, and it can also be edited. Developer Views also exist: Data, Data as N3 (Notation3), and RDF/XML. Clicking an icon again closes the view. The source-pane README (mixed scope) says that once the Source pane is selected as the view of a file, the pen icon switches to editing mode, and that Turtle edits are syntax checked before saving.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/user-guide-legacy/README.md, raw/docs/source-pane/README.md

**Answer B**

Use the Source view/pane. Only the old interface is documented explicitly; not confirmed for the new interface: in the SolidOS Databrowser, navigate to the resource, select the Source view icon, and the source of the resource (for example Turtle) is displayed; you can then edit it with the edit icon. The source-pane README (mixed interface) likewise says the source pane displays and edits existing files, and that once the pane is selected as the view of a file, the pen icon switches to editing mode.

Sources cited: raw/user-guide-legacy/views/source/userguide.md, raw/docs/source-pane/README.md

**Answer C**

Scope: source-pane README (mixed interface). Select the source pane as the view of the file. The source pane can display and edit an existing source file, and for data files such as Turtle the syntax is checked before saving. The pen icon switches to editing mode, the check mark saves, and the cancel (X) button aborts editing. The new interface's other ways of viewing Turtle are not documented. Only the old interface documents the rest: in the legacy Databrowser, expand the resource and click the Source icon (Source view), or use the Developer views Data, Data as N3 or RDF/XML.

Sources cited: raw/docs/source-pane/README.md, raw/user-guide-legacy/views/source/userguide.md, raw/user-guide-legacy/README.md

---

## Q13. Can I see JSON in a color coded syntax in SolidOS next release?

**Answer A**

Not confirmed. Scope: new interface, team meeting of 2026-11-25 (current). A contributor reported having worked on JSON (colour-coded and refreshed) and having a PR out for review. However, the next release (3.2.0) will only happen when the file explorer is completely finished, regardless of other things, so the sources do not say that the colour-coded JSON will be in the next release.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

Scope: new interface, team meeting of 2026-11-25. In that meeting a contributor reported having worked on JSON (colour-coded and refreshed) in the human-readable pane, with a PR out for review. The passages do not state that it is included in the next release, so a release commitment is not documented.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

Not confirmed. In the 2026-11-25 meeting (new interface) a contributor reported working on JSON (colour-coded and refreshed) in the human-readable pane, with a pull request out for review. Whether it will be in the next release is not documented. The next release (3.2.0) is to happen only once the file explorer is completely finished, and no date or content list is given.

Sources cited: raw/meetings/2026_11_25.md

---

## Q14. What text content types can human readable pane render?

**Answer A**

Scope: new interface, team meeting of 2026-11-25 (current). A contributor confirmed the human-readable pane includes HTML, Markdown, JSON, plain text, and an iframe (which displays HTML), plus a transcription-ambiguous item ('Zocally') in the transcript. The pane also includes PDF (redesigned), and Markdown and PDF improvements stay in it for now. Word (.docx) rendering was also added, but docx was questioned as not being a text content type and is to be moved to a dedicated office pane in a separate branch. The original idea was for the pane to hold text content types (and things the browser can handle itself, e.g. via iframe).

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

New interface, per the 2026-11-25 meeting: HTML, Markdown, JSON (colour-coded and refreshed), plain text and an iframe (which displays HTML); a contributor also listed one further format whose name is ambiguous in the transcript. A PDF redesign was also done, and Markdown and PDF improvements stay in the pane for now. Word (.docx) support was added but is proposed to move to a dedicated office pane, since a maintainer said docx is not a text content type. The intended idea was a pane for text content types or things the browser handles itself via iframe.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

Scope: new interface, team meeting of 2026-11-25 (status current). The human-readable pane includes HTML, Markdown, JSON and plain text, plus an iframe that displays HTML (and another item transcribed ambiguously as 'Zocally'). Markdown improvements and a PDF redesign were also kept in the pane for now. Word (.docx) support was added, but it was questioned as not being a text content type and may be moved to a dedicated office pane. Image and video were decided to be moved back into their own panes.

Sources cited: raw/meetings/2026_11_25.md

---

## Q15. What text content types does human readable pane not render?

**Answer A**

Not documented as a list of text types. Scope: new interface, team meeting of 2026-11-25 (current). The passages name no text content type that the pane excludes. They only name non-text content that is not (or should not be) rendered there: video and images (decision: moved back into their own separate panes), and Word (.docx), which is to move to a dedicated office pane in a separate branch. Excel rendering was not added.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

Not documented

Sources cited: none

**Answer C**

No list of text content types that the pane does not render is documented. What the 2026-11-25 meeting (new interface) records as not belonging in the pane: image and video, which go back to their own separate panes (video because the browser does not handle it well); and Word (.docx), which is not a text content type and is proposed to move to a dedicated office pane. Excel rendering was not added. Dedicated Markdown or PDF panes may be considered later, but they currently stay in the human-readable pane.

Sources cited: raw/meetings/2026_11_25.md

---

## Q16. What new content types can SolidOS display?

**Answer A**

Scope: new interface, meeting of 2026-11-25 (status current). The human-readable pane covers HTML, Markdown, JSON, plain text and iframe content (the iframe displays HTML), and the passage mentions a PDF redesign and Markdown improvements staying in that pane. Image and video were briefly moved into it, but the decision was to move them back into their own separate panes. The passages do not say which of these types are "new" compared with earlier releases.

Sources cited: raw/meetings/2026_11_25.md

**Answer B**

New interface (2026-11 team meeting): Word (.docx) rendering was added (via a dynamically imported "docx viewer" package) in the human-readable pane; the decision is to move it to a dedicated office pane in a separate branch, kept open for several releases and not in the grant work goal. The human-readable pane also covers HTML, Markdown, JSON (colour-coded, refreshed), plain text, iframe and a redesigned PDF view. Image and video are restored as their own separate panes. Excel rendering was considered but not done. No other new content types are documented.

Sources cited: raw/meetings/2026_11_25.md

**Answer C**

Scope: new interface (team meeting, 2026-11-25, current). The human-readable pane includes HTML, Markdown, JSON, plain text, an iframe (which displays HTML) and a transcription-ambiguous "Zocally" type. Markdown improvements and a PDF redesign were made there and can stay for now. Image and video were briefly moved into this pane, but the decision was to move them back into their own separate panes. The sources do not label any of these types as "new" relative to earlier releases, so no definitive list of new content types is documented.

Sources cited: raw/meetings/2026_11_25.md

---

## Q17. Is there a chat functionality in the file explorer?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. In the legacy databrowser user guide, Chat (a short chat session) and Long Chat (a multi-day chat session) are views that can be created in a folder and used to view a chat resource. For the new file explorer, the sources only describe the Source pane mounting under the file explorer provider and the file explorer being finished for the next release; they do not mention chat there.

Sources cited: raw/user-guide-legacy/README.md, raw/docs/source-pane/README.md, raw/meetings/2026_11_25.md

**Answer B**

Only the old interface is documented; not confirmed for the new file explorer. In the legacy databrowser, Chat (a short chat session) and Long Chat (a multi-day chat session) are listed among the Primary Views for a resource. The new-interface passages (the file explorer integration of the source pane and the 2026-11-25 action items) do not mention chat in the file explorer.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Not documented

Sources cited: none

---

## Q18. Why do I need access to a reyource?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. Solid controls who can access folders and data resources in a Pod and with what permission (read, create, update and/or delete). You can view the contents of folders and data resources only if you have access (read access to navigate), you need create access in a folder to create new resources, and delete permission to delete one. You must also log in to reach your data and data you have permission to access.

Sources cited: raw/user-guide-legacy/views/sharing/userguide.md, raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/underthehood/userguide.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. In Solid you control who can access folders and data resources in your Pod and what permission they have (read, create, update and/or delete). Access determines what you can do with a resource: viewing requires access, creating new data requires create access in the folder, and deleting requires delete permission. Third-party applications also need to be on the trusted-application allowlist to access data in your Pod.

Sources cited: raw/user-guide-legacy/views/sharing/userguide.md, raw/user-guide-legacy/README.md, raw/user-guide-legacy/views/underthehood/userguide.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. Solid lets you control who can access folders and data resources in your Pod and with what permission (read, create, update and/or delete). Access to a resource can be given to specific users, groups, bots, authenticated agents, trusted applications, or everyone. The passages do not state a single reason for why you need access beyond these permissions governing what you can do with the resource.

Sources cited: raw/user-guide-legacy/views/sharing/userguide.md

---

## Q19. How do I delete a resource?

**Answer A**

Only the old interface is documented; not confirmed for the new interface (the 2026-11 meeting only lists moving Delete out of the internal view into the 3-dot menu as a planned item; no new steps are documented). Old interface: you need delete permission on the resource, and for Under the Hood access set Power user and Developer under User types in Preferences. Navigate to and open the resource, click the Under the Hood icon, hover to the left of the Refresh icon until the red Remove icon appears, click it, then confirm with the Delete file button. Refresh the browser for the deletion to show in the Folder view.

Sources cited: raw/user-guide-legacy/views/underthehood/userguide.md, raw/user-guide-legacy/README.md, raw/meetings/2026_11_25.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. You can delete a folder or data resource if you have delete permission, via the Under the Hood view: 1) Navigate to and open the resource. 2) Click the Under the Hood icon. 3) In the panel, hover to the left of the Refresh icon so a red Remove icon appears. 4) Click Remove. 5) Confirm by clicking the Delete file button. Refresh the browser for the deletion to show in the Folder view.

Sources cited: raw/user-guide-legacy/views/underthehood/userguide.md, raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. You can delete folder and data resources for which you have delete permission. Navigate to and open the resource, click the Under the Hood icon, hover to the left of the Refresh icon in the displayed panel until a Remove icon appears, click it, then confirm by clicking the Delete file button. Refresh your browser for the deletion to show in the Folder view.

Sources cited: raw/user-guide-legacy/views/underthehood/userguide.md

---

## Q20. Why do I need context free functionality?

**Answer A**

Only the old interface is documented; not confirmed for the new interface. The legacy guide says context-free functionality lets you access and maintain resources within your own account even if you have navigated to a different Pod. It is reached from the profile-photo dropdown (or the Solid logo tabs) and includes showing your profile, your stuff (private/public things), and Preferences (roles, trusted applications, deleting your account). No further rationale is given.

Sources cited: raw/user-guide-legacy/README.md

**Answer B**

Only the old interface is documented; not confirmed for the new interface. Context-free functionality lets you access and maintain resources within your own account even if you have navigated to a different Pod. It is reached from the dropdown menu under your Profile photo (top right), or by clicking the Solid logo in the header and then the appropriate tab. Examples include Your stuff (links to your private and public things) and managing trusted applications.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. Context-free functionality lets you access and maintain resources within your own account via SolidOS even when you have navigated to a different Pod. It is reached from the Profile photo dropdown in the top-right corner (or the Solid logo tabs) and includes showing/editing your profile, Your stuff (private/public things), Preferences (role, trusted applications, deleting your account) and your storage.

Sources cited: raw/user-guide-legacy/README.md

---

## Q21. How does SolidOS decide which pane to show for a selected item?

**Answer A**

Not documented

Sources cited: none

**Answer B**

The full selection algorithm is not documented for the new interface. What is documented (new interface, meeting 2026-11-25): a pane is defined by an interface of name, icon, label and render function, and panes are registered (at compile time or runtime). Registration order matters: a separate video pane registered above the human-readable pane always rendered video first, even though the human-readable pane also listed video as an allowed type. For the source pane (mixed scope), JavaScript files (.js, .mjs, .cjs) offer and prefer Source even when the server omits MIME metadata or wrongly types the file as an LDP container.

Sources cited: raw/meetings/2026_11_25.md, raw/docs/source-pane/README.md

**Answer C**

The sources give no complete description of the selection mechanism, only individual rules. New interface (2026-11 meeting): registration order matters. A human-readable pane already listed video as an allowed type, but a separate video pane registered above it always rendered video first. Panes are added to a pane registry (at compile time or at runtime via dynamic imports); the list of panes is currently finite and strictly controlled in the SolidOS codebase. Source-pane README (mixed interface): JavaScript files (.js, .mjs, .cjs) offer and prefer Source, even when MIME metadata is absent or the server types the file as an LDP container. A complete, general selection algorithm for the new interface is not documented.

Sources cited: raw/meetings/2026_11_25.md, raw/docs/source-pane/README.md

---

## Q22. Why is there a tree file structure shown on the left side of the file explorer?

**Answer A**

Not documented

Sources cited: none

**Answer B**

Only the old interface is documented; not confirmed for the new interface. The legacy user guide says the folder and data resources are displayed as a tree so you can navigate through the data you can read, by expanding and collapsing folders and resources. It does not say why the tree is on the left side, and no passage explains the tree layout of the new file explorer.

Sources cited: raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. In the legacy guide, the Folder view displays the resources within the container in a tree-view: the folders and data resources of the root folder are shown as a tree, which the user navigates by expanding and collapsing folders and data resources. The sources do not say why a tree is shown on the left side of the new file explorer, and the placement on the left is not documented for either interface.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/appendix/userroles.md

---

## Q23. Can I switch to a different pane for the same resource?

**Answer A**

Yes, as far as the passages show (source-pane docs, mixed scope; not confirmed in detail for the new interface). The file explorer integration says the source pane loads its editor only when Source is selected, and that JavaScript files "offer and prefer" Source, which implies a resource can be shown in more than one pane and the user can select among them. Once Source is selected as the view of a file, the pen icon switches to editing mode, the check mark saves, and X cancels editing.

Sources cited: raw/docs/source-pane/README.md

**Answer B**

Only the old interface is documented in full; not confirmed for the new interface. In the legacy guide, depending on the resource type and your selected role(s), several view (pane) icons are offered for a resource (primary, alternate such as Source, Sharing, Folder, and developer views); you click the appropriate icon to view the resource in the desired manner, and the icons are toggle buttons (click again to close the view). The source-pane README (mixed interface) likewise says the user selects Source as a view of a file. How switching works in the new interface is not documented.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/appendix/userroles.md, raw/docs/source-pane/README.md

**Answer C**

Yes, as far as the passages show. Scope: mixed interface (source-pane README). In the file explorer, the source pane loads its editor card only when Source is selected, which implies you can select Source as a view of a file; once selected, the pen icon switches to editing mode. The passages do not describe a general pane-switching mechanism for the new interface. Only the old interface documents it in more detail (not confirmed for the new interface): the legacy guide lists Primary, Alternate and Developer views as icons that are toggle buttons; click the icon again to close the view.

Sources cited: raw/docs/source-pane/README.md, raw/user-guide-legacy/README.md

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

Only the old interface is documented for the general rule; not confirmed for the new interface. In the legacy user guide, if the selected resource is of a well-known type, it opens automatically in that view; if not, the user clicks the appropriate icon to choose a view. For the source pane (mixed scope), JavaScript files (.js, .mjs, .cjs) offer and prefer Source even when the server omits MIME metadata or wrongly types the file as an LDP container.

Sources cited: raw/user-guide-legacy/README.md, raw/docs/source-pane/README.md

**Answer B**

Scope: mixed/new interface (source-pane README; 2026-11-25 meeting, current). Which pane is used depends on the file type and on pane registration order. For example, the source pane offers and prefers Source for JavaScript files (.js, .mjs, .cjs) even if the server omits MIME metadata or wrongly types the file as an LDP container. In the meeting, a separate video pane registered above the human-readable pane always rendered video first. The passages give no complete rule for which files open automatically. Only the old interface documents this explicitly (not confirmed for the new interface): if the selected resource is of a well-known type it opens automatically in that view; if not, you click the appropriate icon.

Sources cited: raw/docs/source-pane/README.md, raw/meetings/2026_11_25.md, raw/user-guide-legacy/README.md

**Answer C**

Only the old interface is documented; not confirmed for the new interface. In the legacy guide, if the selected resource is of a well-known type, it is automatically opened in that view; if not, the user clicks the appropriate icon. Which views are offered depends on the resource type and on the user's selected role(s) (an exception may be made if it makes sharing easier). The source-pane README (mixed interface) adds that JavaScript files (.js, .mjs, .cjs) offer and prefer Source. The reason for the behaviour in the new interface is not documented.

Sources cited: raw/user-guide-legacy/README.md, raw/user-guide-legacy/appendix/userroles.md, raw/docs/source-pane/README.md
