# Answering task

Answer using only the passages below. Give the file paths you used. If the passages do not answer the question, say 'Not documented'. Each passage lists its scope (interface, version, status); say which scope the answer applies to. Answer scope: if the passages answer the question for the new interface, give only that answer and leave out the old-interface one. If only old-interface material answers it, say so explicitly (for example 'Only the old interface is documented; not confirmed for the new interface') and still give that answer, even if you are not sure it is still correct. Say 'Not documented' only when no passage answers it for either interface. Never present old-interface material as new-interface behaviour.

Format: a short answer (at most 250 words), then a line 'Sources:' with the raw file paths you used, or the single word 'Not documented' when no passage answers the question for either interface.

Use only the text of this file. Do not open any other file, do not search the repository, and do not use outside knowledge about SolidOS. Answer every question independently.

---

## Question 21

How does SolidOS decide which pane to show for a selected item?

### Passages

[1] raw/meetings/2026_11_25.md > SolidOS Team Meeting > Technical discussion > Topic for Sharon: [interface=new, status=current, date=2026-11-25]
### Topic for Sharon:

* Sharing pane set default and folder and only content
 - activate in staging as is
 - ownership - state can sometimes can also be a owner.. put a discussion up for community.. different acp levels...
 - owner lock and owner - keep owner
 - Translation document... 
 - PeopleSearch web component - configurable
 - Manage Access (only friends and Contacts public/private for add) NO CATALOG
 - Poster change to commenter
 - Submitter change to Appender
 - Owner Lock = Admin
 - Create User documentation...(search box for add explain this...) put under solid-ui documentation and do it in the same PR very crude... know all the details...
 - Make Search longer like the size of the viewer and add a border around the input like the viewer
 - in share section add delete icon and when clicked add Remove inside the combobox..
 - General Access Area...
 - Try to make General access public/logged in a dropdown...
 - Add advanced to top right or a toggle... under header... the default is folder and contents... don't specify.. when you activate the advance add another column folder opions.... 
 - Need to change the enter it will go to shared with area... 
* Delete, moving it out of internal and into the 3 dot menu
* Showing folders and files based on permissions, what did we decide
* Copy url with drag/drop… do we want to add it how do we want to handle if someone copies something with the same name…
* File names…. The space between the Caps (there is a ticket someone created for this)
* Setting public/private indexes in the 3 dot menu... this can be last, but I would really like for us to have this after learning that we can set anything and I can see how it is really beneficial for sharing with others. We can make sure to cover this when deleting files...

---
Transcript and summary made with AI

[2] raw/docs/source-pane/README.md > source-pane [interface=mixed, status=mixed]
# source-pane

Solid-compatible source code editor for [solid-panes](https://github.com/solid/solid-panes) system

Extracted from the solid-panes monolithic repository.

The source code allows one to mint a new source code file
and display and edit an existing one.

If the user edits a data file (such as turtle format) then
the syntax is checked before they save it back.

Once selected this pane as a view of a file, then the pen icon allows to switch to editing mode, and the check mark button allows the file to be saved back.

Editing can be aborted by the cancel(X) button.

[3] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 6. Pane Hosting & Security Questions [interface=new, status=current, date=2026-11-25]
##### 6. Pane Hosting & Security Questions
- **Timea** asks follow-up questions about where dynamically loaded panes are hosted—users shouldn't need to host panes on their own server. How is this handled?
- **Melvin** explains it's all URL-based (documented in links sent to the mailing list). Three implementation methods:
  1. **Server startup:** Add panes when starting the server via a panes CLI switch.
  2. **Query string:** User specifies a pane URL; the browser asks "Do you want to load this pane from this origin?" If yes, the browser remembers it—**acknowledged as a security problem, but acceptable for prototyping**.
  3. **Tool index (Angelo's idea):** A screen lets you add a pane or app to look at a type. PodOS is more app-oriented, SolidOS more pane-oriented, but either works. Users control it and can pull panes in.
- **Melvin** acknowledges the question of how to make this **uniform, secure, and well-defined** has not been done yet—that's the next stage. **Tim** suggested developers signing panes with reviews/endorsements (e.g., team-reviewed, five-star ratings). It doesn't have to be a monolithic app store—could be distributed endorsements.

[4] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > 13. Tim's Preference View Pane Work [interface=new, status=current, date=2026-11-25]
#### 13. Tim's Preference View Pane Work
- **Alain** reports **Tim has made a PR**; Tim and Timea are pair programming on it. Tim started work on the **preference view pane**.
- Tim suggested seeing if **Claude** could take input from a figure. Couldn't give Claude the figure directly, so he took a screenshot. Claude's output (in the issue) was impressive—it fixed things, changed colours where the design had a bunch of different colours, and deliberately did not do things not yet done (though Tim hasn't figured out what those are). Using Claude with instructions from the design was impressive.
- **Timea** thanks and will look at the PR next week.

[5] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 4. Melvin's Update: Dynamic Panes [interface=new, status=current, date=2026-11-25]
##### 4. Melvin's Update: Dynamic Panes
- **Melvin** gives a quick update (he has to leave soon):
  - He's been working on an **interface document between JavaScript and panes**, defining what a pane's interface is: **name, icon, label, and render function**.
  - From this interface, developers can write their own panes from scratch and integrate them into SolidOS.
  - **Dynamic panes** become just implementing that interface and registering it—either at **compile time** or **runtime** (via dynamic imports in JavaScript).
  - Three registration methods are working:
    1. **Panes CLI switch** at server startup.
    2. **Query string** (e.g., `?pane=` with a URL; if the URL matches the signature, the pane is pulled in).
    3. **Tool index** (borrowed from Angelo's PodOS work)—similar to a type index, allowing users to associate panes/apps with their account.
  - Next stage is **testing**; documentation and links are on the Solid main mailing list.
  - He's also been working on a **theme similar to Nextcloud** called **Commons**, still in prototyping.

---

## Question 22

Why is there a tree file structure shown on the left side of the file explorer?

### Passages

[1] raw/docs/source-pane/README.md > source-pane > File explorer integration [interface=mixed, status=mixed]
## File explorer integration

The pane returns a headless `source-pane-source-provider` and loads
`SourceEditorCard` only when Source is selected. Mount the returned pane beneath
`solid-ui-file-explorer-provider` (using `composeExplorer`) so the provider and
card receive the shared store, resource URI and editor registration contract.
The editor waits for both the subscribed explorer context and fetched content;
either may arrive after its first render. Context accessors used by Lit lifecycle
change checks must also be reactive properties.

JavaScript files (`.js`, `.mjs`, `.cjs`) offer and prefer Source even when a
server omits MIME metadata or erroneously types the file as an LDP container.

[2] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Navigation [interface=old, status=legacy]
### Navigation

SolidOS allows you to navigate through the data to which you have read access.

1. If necessary, click the Solid logo to display the <img src="https://solidos.github.io/solid-ui/src/icons/noun_547570.svg" alt="Home" width="16" > Home view.
2. Display the <img src="https://solidos.github.io/solid-ui/src/icons/noun_973694_expanded.svg" alt="Folder" width="16" > Folder view.
3. The folder and data resources in the root folder are displayed as a tree.
4. Nagivate through the tree by <img src="https://solidos.github.io/solid-ui/src/originalIcons/tbl-expand-trans.png" alt="Expand" width="16" >expanding and <img src="https://solidos.github.io/solid-ui/src/originalIcons/tbl-collapse.png" alt="Collapse" width="16" >collapsing folders and data resources.

_**Tip:** You can enter the URL for a folder or data resource in the web browser address bar to navigate directly to that resource._

[3] raw/user-guide-legacy/views/underthehood/userguide.md > Under the Hood View User Guide > Deleting the Resource [interface=old, status=legacy]
## Deleting the Resource
You can delete existing folder and data resources to which you have delete permission.

To delete an existing data resource:
1. Navigate to and open the resource you want to delete.
2. Click on the <img src="https://solidos.github.io/solid-ui/src/originalIcons/tango/22-emblem-system.png" alt="Under the Hood" width="16" height="16"> Under the Hood icon.
3. In the displayed panel, hover your mouse cursor to the left of the <img src="https://solidos.github.io/solid-ui/src/icons/noun_479395.svg" alt="Refresh" width="16"> Refresh icon. A <img src="https://solidos.github.io/solid-ui/src/icons/noun_2188_red.svg" alt="Remove" width="16"> Remove icon will become visible:
4. Click the <img src="https://solidos.github.io/solid-ui/src/icons/noun_2188_red.svg" alt="Remove" width="16"> Remove  icon to delete the resource.
5. Confirm the deletion by clicking the **Delete file** button.

_**Tip:** You need to refresh your web browser for the deletion to be visible in the Folder view._

[4] raw/meetings/2026_11_25.md > SolidOS Team Meeting > Technical discussion > Action Items (Full Meeting) [interface=new, status=current, date=2026-11-25]
### Action Items (Full Meeting)

- **Alain:** Research GitHub default-branch switch side effects (tags, GH Pages, release notes) with AI; report next week. Look at end-to-end test repo and assess plausibility of adding to orchestrator. Do minor dependency updates on staging. Publish mashlib 3.7.2 (done). Ask about a meeting tomorrow (can't).
- **Timea & Alain:** Both check the tagging/release-notes behavior on main vs. staging; chat on findings.
- **Timea:** Recategorize the GitHub release-plan tickets, narrow to file explorer, and tag with **"320 next"**. Develop documentation strategy. Work on **RDF forms in solid-ui**. Review Tim's preference view PR next week. Bring Angelo into the dynamic panes/PodOS discussion for the grant. Applied to Solid Symposium (one proposal); applying with Angelo and Noel for a second proposal on pod app tooling today (last day).
- **Sharon:** Full steam ahead on **file explorer**; ensure all tickets tagged for next release. Possibly freshen the **pad pane** and move it to **WebSockets**. Help with documentation once Timea has a strategy.
- **Melvin:** Document the three dynamic pane registration options in technical detail (code, side effects) for Timea. Expected next week. Working on Commons theme prototyping. Next: PodOS type index.
- **Team:** Preference pane work continues.
- **Timea & Sharon:** Meet after a 5–10 minute break for ~30 minutes to discuss technical topics; second meeting to be recorded and sent to Alain.

---

[5] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Viewing your Data [interface=old, status=legacy]
### Viewing your Data
You can view the contents of any folders and/or data resources to which you have access. 

To view an existing folder or data resource:
1. [Navigate](#Navigation) to the folder containing the resource.
2. Open the resource by clicking the <img src="https://solidos.github.io/solid-ui/src/originalIcons/tbl-expand-trans.png" alt="Expand" width="16" > icon next to the resource.
3. Depending upon the type of resource selected and your preferred [role(s)](#role), different view options can be displayed:
    * Primary Views:
        If the selected resource is of a well-known type, it will automatically be opened in that view. If not, click the appropriate icon.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_99101.svg" alt="Address Book" width="16" > [Address Book](./views/addressbook/userguide.md). List of personal contacts.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_346319.svg" alt="Chat" width="16" > [Chat](./views/chat/userguide.md). A short chat session.
        * <img src="https://solidos.github.io/solid-ui/src/icons/dokieli-logo.png" alt="Dokieli" width="16" > [Dokieli](https://dokie.li/). Clientside editor for decentralised article publishing, annotations and social interactions.
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/foaf/foafTiny.gif" alt="Friends" width="16" > [Friends](./views/friends/userguide.md). Maintain a list of your friends.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_97839.svg" alt="Issue Tracker" width="16" >  [Issue Tracker](https://github.com/solidos/issue-pane/blob/main/README.md). A flexible issue tracking system. To configure an issue tracker, follow the [configuration](https://github.com/solidos/issue-pane/blob/main/Documentation/Configuration.md) instructions. 
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_1689339.svg" alt="Long Chat" width="16" > [Long Chat](./views/longchat/userguide.md). A multi-day chat session.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_66617.svg" alt="Meeting" width="16" > [Meeting](./views/meeting/userguide.md). Meeting details.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_79217.svg" alt="Note Pad" width="16" > [Note Pad](./views/notepad/userguide.md). A multi-user notepad.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_346777.svg" alt="Scheduled Event" width="16" > [Scheduled Event](./views/scheduledevent/userguide.md).
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_138712.svg" alt="Slideshow" width="16" > Slideshow. Display a slideshow of the images contained within the container.
    * Alternate Views:
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/about.png" alt="About" width="16"> About. Display information regarding the resource.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_973694_expanded.svg" alt="Folder" width="16" > Folder. Display the resources within the container in a tree-view.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_109873.svg" alt="Source" width="16"> [Source](./views/source/userguide.md). Display the source of a text file.
        * <img src="https://solidos.github.io/solid-ui/src/icons/padlock-timbl.svg" alt="Sharing" width="16" > [Sharing](./views/sharing/userguide.md). Display/update the sharing permissions for the resource.
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/tango/22-emblem-system.png" alt="Under the Hood" width="16"> [Under the Hood](./views/underthehood/userguide.md). Access 'under the hood' functionality regarding the resource.
    * Developer Views:
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/rdf_flyer.24.gif" alt="Data" width="16" > Data. Display the resource using a Data view.
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/w3c/n3_smaller.png" alt="Data as N3" width="16" > Data as N3. Display the resource in Notation3 (N3) language. For more details on N3, click [here](https://www.w3.org/TeamSubmission/n3/).
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/22-text-xml4.png" alt="RDF/XML" width="16" > RDF/XML. Display the resource as RDF/XML.
4. Click the appropriate icon to view the resource in the desired manner.

_**Tip:** Each of the icons are toggle buttons. Click the icon again to close the view._

_**Tip:** To view a single resource in a new browser tab, click-and-drag a displayed resource name to the browser tab bar._

---

## Question 23

Can I switch to a different pane for the same resource?

### Passages

[1] raw/docs/source-pane/README.md > source-pane [interface=mixed, status=mixed]
# source-pane

Solid-compatible source code editor for [solid-panes](https://github.com/solid/solid-panes) system

Extracted from the solid-panes monolithic repository.

The source code allows one to mint a new source code file
and display and edit an existing one.

If the user edits a data file (such as turtle format) then
the syntax is checked before they save it back.

Once selected this pane as a view of a file, then the pen icon allows to switch to editing mode, and the check mark button allows the file to be saved back.

Editing can be aborted by the cancel(X) button.

[2] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 2. Discussion: Human-Readable Pane & Consolidation [interface=new, status=current, date=2026-11-25]
##### 2. Discussion: Human-Readable Pane & Consolidation
- **Timea** asks how the human-readable pane is referred to in code and what it encompasses.
- **Sharon** confirms it includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe. The iframe displays HTML and Zocally.
- Sharon explains she **moved video and image panes into the human-readable pane** based on an older ticket, a conversation with **Alon**, and the observation that the human-readable pane already listed video as an allowed type—but a separate video pane (registered above it) always rendered video first.
- She **deleted the separate image and video pane files** (nothing merged yet—up for discussion).
- **TimBL** explains the original logic: the human-readable pane was for things the **browser can handle by itself** (via iframe, e.g., HTML). Video is different—the browser can't handle it well, and they likely want **control over start/stop controls**, so video should remain a **separate pane**.
- **Alain** says the general idea was for the human-readable pane to contain only **text content types** (HTML and text—hence docx, Markdown, HTML). Adding more isn't necessarily an issue, but he leans toward keeping it text-focused.
- **Timea** prefers to **postpone the decision** on merging/splitting panes until they work on **dynamically loadable panes**. In a dynamic-pane context, an application might only need video/image panes and not HTML, so dedicated panes make sense.
- **Alain agrees**, adding that video may have different rendering types and users may want to replace video/image panes with alternatives. **TimBL agrees** with Alain and Timea.
- **Decision:** Image and video must be **moved back** into their own panes as before. Everything else Sharon added/changed (Markdown improvements, PDF redesign) can stay in the human-readable pane for now, with dedicated Markdown/PDF panes possibly considered later during the dynamic panes discussion.

[3] raw/meetings/2026_11_25.md > SolidOS Team Meeting > Technical discussion > Topic for Sharon: [interface=new, status=current, date=2026-11-25]
### Topic for Sharon:

* Sharing pane set default and folder and only content
 - activate in staging as is
 - ownership - state can sometimes can also be a owner.. put a discussion up for community.. different acp levels...
 - owner lock and owner - keep owner
 - Translation document... 
 - PeopleSearch web component - configurable
 - Manage Access (only friends and Contacts public/private for add) NO CATALOG
 - Poster change to commenter
 - Submitter change to Appender
 - Owner Lock = Admin
 - Create User documentation...(search box for add explain this...) put under solid-ui documentation and do it in the same PR very crude... know all the details...
 - Make Search longer like the size of the viewer and add a border around the input like the viewer
 - in share section add delete icon and when clicked add Remove inside the combobox..
 - General Access Area...
 - Try to make General access public/logged in a dropdown...
 - Add advanced to top right or a toggle... under header... the default is folder and contents... don't specify.. when you activate the advance add another column folder opions.... 
 - Need to change the enter it will go to shared with area... 
* Delete, moving it out of internal and into the 3 dot menu
* Showing folders and files based on permissions, what did we decide
* Copy url with drag/drop… do we want to add it how do we want to handle if someone copies something with the same name…
* File names…. The space between the Caps (there is a ticket someone created for this)
* Setting public/private indexes in the 3 dot menu... this can be last, but I would really like for us to have this after learning that we can set anything and I can see how it is really beneficial for sharing with others. We can make sure to cover this when deleting files...

---
Transcript and summary made with AI

[4] raw/docs/source-pane/README.md > source-pane > File explorer integration [interface=mixed, status=mixed]
## File explorer integration

The pane returns a headless `source-pane-source-provider` and loads
`SourceEditorCard` only when Source is selected. Mount the returned pane beneath
`solid-ui-file-explorer-provider` (using `composeExplorer`) so the provider and
card receive the shared store, resource URI and editor registration contract.
The editor waits for both the subscribed explorer context and fetched content;
either may arrive after its first render. Context accessors used by Lit lifecycle
change checks must also be reactive properties.

JavaScript files (`.js`, `.mjs`, `.cjs`) offer and prefer Source even when a
server omits MIME metadata or erroneously types the file as an LDP container.

[5] raw/docs/source-pane/README.md > source-pane > Contribute > Dev Server [interface=mixed, status=mixed]
### Dev Server

Start a dev server:

```shell script
npm start
```

Visit `http://localhost:5173/` to render the pane in a local sandbox. Adjust the settings in `vite.config.mts` to provide different defaults.

---

## Question 24

Which mashlib release will contain the docx release?

### Passages

[1] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > NLNet Grant Priorities & Release Planning > 1. Dependency Update Release [interface=new, status=current, date=2026-11-25]
##### 1. Dependency Update Release
- **Timea** states: from the NLNet grant perspective, they are **full steam ahead on the file explorer**—the next big goal. However, they need a **dependency update release** on all repos—**not done for a year**. It needs a dedicated mashlib release **without any features or further developments**.
- **Dilemma:** Do the file explorer, release mashlib, then do the dependency update release—or switch to the dependency update release now, then continue with file explorer?
- **Alain** asks why separate them. **Timea's rationale:** It will likely introduce **major releases** to some repos (big changes). If something breaks, she wants the topic **completely separated** so they don't have to test "is it the dependency update or the file explorer changes?" Separating concerns makes the release goal easier. But it takes time away from the time-sensitive file explorer (~**1–2 months** to finish).

[2] raw/meetings/2026_11_25.md > SolidOS Team Meeting > Technical discussion > Action Items (Full Meeting) [interface=new, status=current, date=2026-11-25]
### Action Items (Full Meeting)

- **Alain:** Research GitHub default-branch switch side effects (tags, GH Pages, release notes) with AI; report next week. Look at end-to-end test repo and assess plausibility of adding to orchestrator. Do minor dependency updates on staging. Publish mashlib 3.7.2 (done). Ask about a meeting tomorrow (can't).
- **Timea & Alain:** Both check the tagging/release-notes behavior on main vs. staging; chat on findings.
- **Timea:** Recategorize the GitHub release-plan tickets, narrow to file explorer, and tag with **"320 next"**. Develop documentation strategy. Work on **RDF forms in solid-ui**. Review Tim's preference view PR next week. Bring Angelo into the dynamic panes/PodOS discussion for the grant. Applied to Solid Symposium (one proposal); applying with Angelo and Noel for a second proposal on pod app tooling today (last day).
- **Sharon:** Full steam ahead on **file explorer**; ensure all tickets tagged for next release. Possibly freshen the **pad pane** and move it to **WebSockets**. Help with documentation once Timea has a strategy.
- **Melvin:** Document the three dynamic pane registration options in technical detail (code, side effects) for Timea. Expected next week. Working on Commons theme prototyping. Next: PodOS type index.
- **Team:** Preference pane work continues.
- **Timea & Sharon:** Meet after a 5–10 minute break for ~30 minutes to discuss technical topics; second meeting to be recorded and sent to Alain.

---

[3] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > 11. Alain's Update [interface=new, status=current, date=2026-11-25]
#### 11. Alain's Update
- **Alain** published **mashlib 3.7.2**. He had difficulties with **NPM**:
  - NPM was very slow; there's an automatic internal approval that takes **5–10 minutes** before a package can be reused.
  - When publishing mashlib, he had to publish folder pane then solid panes, waiting for each approval; sometimes it failed because his process didn't wait long enough.
  - He also used the ability to publish an **interim version from staging** for the first time—previously he used pre-releases, but now he can publish the current latest instead. Resolved; working now.
- **Sharon** asks whether the issue was code-related or a fluke. **Alain** says it's not the code—it's the **orchestrator** usage and NPM itself (possibly overloaded, speculating **due to AI** pushing lots of packages). He accidentally published two fake releases (not visible), but this is resolved.
- **Timea** says she had the same issue and thanks Alain for the release.

[4] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 10. Grant Pressure & Deployment Debate [interface=new, status=current, date=2026-11-25]
##### 10. Grant Pressure & Deployment Debate
- **Timea** explains her caution: the team spent 15 minutes bickering about DocX, and the **NLNet grant is almost three months late** (should have finished three months ago; they have a 5–6 month extension, half already gone). **A third of the grant money remains** to be accessed through achieving goals. Even 20 lines of code generate extra work delaying deployment and release.
- **Melvin's counter-argument:** Dynamic panes would make deployment and release processes go to **almost zero**—developers create and test panes themselves in real time, removing the burden of releases, deployment, and dependency updates (which have taken a lot of time over the past year—thanks to LM for his work). It enables faster development and is **backwards compatible**—you can change just one pane on top of existing mashlib (e.g., his demo added a calendar view button to Solid meetings while everything else remained current mashlib). It's not a clean-room rewrite.
- **Timea** acknowledges they may be creating a **bottleneck** for SolidOS development but says it's a **turning-point decision** requiring careful thought. She needs Melvin to document the **three options**, how the lines of code theoretically look, and the side effects of each.
- **Melvin** agrees to write a document covering the three ways and send it to her.
- **Timea** wants to bring **Angelo** into the discussion directly for PodOS (needed for the grant anyway). She notes the ecosystem discussion will take time. She's glad to finally be discussing it in a meeting.

[5] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 3. Discussion: Word (.docx) Rendering [interface=new, status=current, date=2026-11-25]
##### 3. Discussion: Word (.docx) Rendering
- **Alain** asks how the docx rendering was done. Sharon used a package called **"docx viewer"** (dynamically imported).
- **Alain's concern:** docx is not a text content type—it's a very specific XML, not readable by normal XML, and **cannot be edited with source**. He questions whether it belongs in the human-readable pane or should have its own pane.
- **Timea** notes it depends on the user group: to a user, a docx is just a Word document; to a developer, it's a different structure. She suggests **testing it on a staging/test server** and deciding afterward.
- Sharon notes it's **easy to make a pane**—not a lot of code to render a Word document—and she can do it if needed.
- **Alain** asks about Excel rendering. Sharon says she almost did it but held back, though packages exist for Microsoft-related rendering and simple Excel rendering.
- **Timea's guidance:** The focus should be on **finishing the UX of SolidOS with its current features**, not adding features. Every change comes with expectations (e.g., if a separate office pane is added, users will expect Excel, Google Drive presentations, etc.).
- **Timea's proposal:** Start a **dedicated pane for office rendering** in a **separate branch**, move docx out of the human pane into it, and leave that branch feature **open for a few releases** (needs more discussion, more formats, proper testing). She would **not even pull this into the grant work goal** for now.
- **Alain** notes docx has a special difficulty: they are **not able to delete it** (an XML issue raised a few years ago). Sharon says she hasn't tried deleting it but will test and remove it if needed.

---

## Question 25

Why do some files open automatically and some not?

### Passages

[1] raw/docs/source-pane/README.md > source-pane > File explorer integration > Editor startup failures [interface=mixed, status=mixed]
### Editor startup failures

If the lazy-loaded editor fails to start, the source pane shows
`solid-ui-error-state` with a user-triggered **Try again** action and expandable
technical details. The original error (including its stack when available) and
resource URI are logged to the console. The error belongs to the pane that
requested the editor; late failures from detached panes do not replace another
pane's status.

Retry may recover a temporary download failure. A module evaluation failure may
remain cached by the browser and require a page refresh. The pane never reloads
automatically, because other panes may contain unsaved work. A startup failure
does not change the file.

For intermittent reports such as `Cannot read properties of undefined (reading
'call')`, collect the console stack and failed JavaScript requests in the
Network panel. This wording alone does not identify the cause: generated
decorator code and the host bundler's module runtime both contain `.call()`.
Check missing/blocked chunks, responses that contain HTML instead of
JavaScript, and mixed bundle versions before concluding it is an authentication
or caching problem. Deploy related bundles together and keep assets needed by
already-open pages available during updates.

[2] raw/meetings/2026_11_25.md > SolidOS Team Meeting > Technical discussion > Topic for Sharon: [interface=new, status=current, date=2026-11-25]
### Topic for Sharon:

* Sharing pane set default and folder and only content
 - activate in staging as is
 - ownership - state can sometimes can also be a owner.. put a discussion up for community.. different acp levels...
 - owner lock and owner - keep owner
 - Translation document... 
 - PeopleSearch web component - configurable
 - Manage Access (only friends and Contacts public/private for add) NO CATALOG
 - Poster change to commenter
 - Submitter change to Appender
 - Owner Lock = Admin
 - Create User documentation...(search box for add explain this...) put under solid-ui documentation and do it in the same PR very crude... know all the details...
 - Make Search longer like the size of the viewer and add a border around the input like the viewer
 - in share section add delete icon and when clicked add Remove inside the combobox..
 - General Access Area...
 - Try to make General access public/logged in a dropdown...
 - Add advanced to top right or a toggle... under header... the default is folder and contents... don't specify.. when you activate the advance add another column folder opions.... 
 - Need to change the enter it will go to shared with area... 
* Delete, moving it out of internal and into the 3 dot menu
* Showing folders and files based on permissions, what did we decide
* Copy url with drag/drop… do we want to add it how do we want to handle if someone copies something with the same name…
* File names…. The space between the Caps (there is a ticket someone created for this)
* Setting public/private indexes in the 3 dot menu... this can be last, but I would really like for us to have this after learning that we can set anything and I can see how it is really beneficial for sharing with others. We can make sure to cover this when deleting files...

---
Transcript and summary made with AI

[3] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Viewing your Data [interface=old, status=legacy]
### Viewing your Data
You can view the contents of any folders and/or data resources to which you have access. 

To view an existing folder or data resource:
1. [Navigate](#Navigation) to the folder containing the resource.
2. Open the resource by clicking the <img src="https://solidos.github.io/solid-ui/src/originalIcons/tbl-expand-trans.png" alt="Expand" width="16" > icon next to the resource.
3. Depending upon the type of resource selected and your preferred [role(s)](#role), different view options can be displayed:
    * Primary Views:
        If the selected resource is of a well-known type, it will automatically be opened in that view. If not, click the appropriate icon.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_99101.svg" alt="Address Book" width="16" > [Address Book](./views/addressbook/userguide.md). List of personal contacts.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_346319.svg" alt="Chat" width="16" > [Chat](./views/chat/userguide.md). A short chat session.
        * <img src="https://solidos.github.io/solid-ui/src/icons/dokieli-logo.png" alt="Dokieli" width="16" > [Dokieli](https://dokie.li/). Clientside editor for decentralised article publishing, annotations and social interactions.
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/foaf/foafTiny.gif" alt="Friends" width="16" > [Friends](./views/friends/userguide.md). Maintain a list of your friends.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_97839.svg" alt="Issue Tracker" width="16" >  [Issue Tracker](https://github.com/solidos/issue-pane/blob/main/README.md). A flexible issue tracking system. To configure an issue tracker, follow the [configuration](https://github.com/solidos/issue-pane/blob/main/Documentation/Configuration.md) instructions. 
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_1689339.svg" alt="Long Chat" width="16" > [Long Chat](./views/longchat/userguide.md). A multi-day chat session.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_66617.svg" alt="Meeting" width="16" > [Meeting](./views/meeting/userguide.md). Meeting details.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_79217.svg" alt="Note Pad" width="16" > [Note Pad](./views/notepad/userguide.md). A multi-user notepad.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_346777.svg" alt="Scheduled Event" width="16" > [Scheduled Event](./views/scheduledevent/userguide.md).
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_138712.svg" alt="Slideshow" width="16" > Slideshow. Display a slideshow of the images contained within the container.
    * Alternate Views:
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/about.png" alt="About" width="16"> About. Display information regarding the resource.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_973694_expanded.svg" alt="Folder" width="16" > Folder. Display the resources within the container in a tree-view.
        * <img src="https://solidos.github.io/solid-ui/src/icons/noun_109873.svg" alt="Source" width="16"> [Source](./views/source/userguide.md). Display the source of a text file.
        * <img src="https://solidos.github.io/solid-ui/src/icons/padlock-timbl.svg" alt="Sharing" width="16" > [Sharing](./views/sharing/userguide.md). Display/update the sharing permissions for the resource.
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/tango/22-emblem-system.png" alt="Under the Hood" width="16"> [Under the Hood](./views/underthehood/userguide.md). Access 'under the hood' functionality regarding the resource.
    * Developer Views:
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/rdf_flyer.24.gif" alt="Data" width="16" > Data. Display the resource using a Data view.
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/w3c/n3_smaller.png" alt="Data as N3" width="16" > Data as N3. Display the resource in Notation3 (N3) language. For more details on N3, click [here](https://www.w3.org/TeamSubmission/n3/).
        * <img src="https://solidos.github.io/solid-ui/src/originalIcons/22-text-xml4.png" alt="RDF/XML" width="16" > RDF/XML. Display the resource as RDF/XML.
4. Click the appropriate icon to view the resource in the desired manner.

_**Tip:** Each of the icons are toggle buttons. Click the icon again to close the view._

_**Tip:** To view a single resource in a new browser tab, click-and-drag a displayed resource name to the browser tab bar._

[4] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 7. Timea's Use Case & Implementation Details [interface=new, status=current, date=2026-11-25]
##### 7. Timea's Use Case & Implementation Details
- **Timea** likes the idea of opening file types with specific apps—e.g., all certain file types open with **LiquidChat** (an app by Jackson she's a fan of).
- **Melvin** clarifies you can do that now; the three methods are optional, not all required.
  - **Server-level** is easiest/safest: the person starting the server chooses which panes go in the registry.
  - Everything is URL-based; the URL has JavaScript with the functions: **name, icon, render, label**.
- **Melvin** notes the implementation is very easy—**10–20 lines**—and he's put in a pull request for mashlib. Dynamic panes were first raised in **2019**, then again in **2022**; now they're very close. Implemented in **JSS**; patch for **mashlib** exists; next is **PodOS** with a type index.

[5] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 2. Discussion: Human-Readable Pane & Consolidation [interface=new, status=current, date=2026-11-25]
##### 2. Discussion: Human-Readable Pane & Consolidation
- **Timea** asks how the human-readable pane is referred to in code and what it encompasses.
- **Sharon** confirms it includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe. The iframe displays HTML and Zocally.
- Sharon explains she **moved video and image panes into the human-readable pane** based on an older ticket, a conversation with **Alon**, and the observation that the human-readable pane already listed video as an allowed type—but a separate video pane (registered above it) always rendered video first.
- She **deleted the separate image and video pane files** (nothing merged yet—up for discussion).
- **TimBL** explains the original logic: the human-readable pane was for things the **browser can handle by itself** (via iframe, e.g., HTML). Video is different—the browser can't handle it well, and they likely want **control over start/stop controls**, so video should remain a **separate pane**.
- **Alain** says the general idea was for the human-readable pane to contain only **text content types** (HTML and text—hence docx, Markdown, HTML). Adding more isn't necessarily an issue, but he leans toward keeping it text-focused.
- **Timea** prefers to **postpone the decision** on merging/splitting panes until they work on **dynamically loadable panes**. In a dynamic-pane context, an application might only need video/image panes and not HTML, so dedicated panes make sense.
- **Alain agrees**, adding that video may have different rendering types and users may want to replace video/image panes with alternatives. **TimBL agrees** with Alain and Timea.
- **Decision:** Image and video must be **moved back** into their own panes as before. Everything else Sharon added/changed (Markdown improvements, PDF redesign) can stay in the human-readable pane for now, with dedicated Markdown/PDF panes possibly considered later during the dynamic panes discussion.
