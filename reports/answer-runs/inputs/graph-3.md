# Answering task

Answer using only the passages below. Give the file paths you used. If the passages do not answer the question, say 'Not documented'. Each passage lists its scope (interface, version, status); say which scope the answer applies to. You also get graph facts. Each fact cites a raw file and an evidence quote; cite the raw file, never the graph. A fact whose source is config/taxonomy.ttl is a link between concepts, not a claim from a source: do not use it as evidence. Answer scope: if the passages answer the question for the new interface, give only that answer and leave out the old-interface one. If only old-interface material answers it, say so explicitly (for example 'Only the old interface is documented; not confirmed for the new interface') and still give that answer, even if you are not sure it is still correct. Say 'Not documented' only when no passage answers it for either interface. Never present old-interface material as new-interface behaviour.

Format: a short answer (at most 250 words), then a line 'Sources:' with the raw file paths you used, or the single word 'Not documented' when no passage answers the question for either interface.

Use only the text of this file. Do not open any other file, do not search the repository, and do not use outside knowledge about SolidOS. Answer every question independently.

---

## Question 11

Why would an error message appear if I try to save a HTML page?

### Passages

[1] raw/user-guide-legacy/views/source/userguide.md > Source View User Guide > Save / Cancel [interface=old, status=legacy]
## Save / Cancel
To save edits to the source:
1. Click <img src="https://solidos.github.io/solid-ui/src/icons/noun_1180158.svg" alt="Continue" width="16"> below the Source view panel.
2. Based on the type of data resource being edited, the source will be syntax checked and: 
    1. If valid, the resource will be saved. 
    2. Otherwise, an error message is displayed describing the issue. The issue will need to be corrected before the resource can be saved.

_**Tips:**_
* _To cancel and discard any edits, click <img src="https://solidos.github.io/solid-ui/src/icons/noun_1180156.svg" alt="Cancel" width="16"> below the Source view panel._
* _You need write access to the data resource to save edits._

[2] raw/docs/source-pane/README.md > source-pane > File explorer integration > Editor startup failures [interface=mixed, status=mixed]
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

[3] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 2. Discussion: Human-Readable Pane & Consolidation [interface=new, status=current, date=2026-11-25]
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

[4] raw/user-guide-legacy/views/source/userguide.md > Source View User Guide > Introduction [interface=old, status=legacy]
## Introduction
The source of data resources (e.g., Turtle, HTML, etc.) can be viewed and edited via the Source view.

[5] raw/docs/source-pane/README.md > source-pane [interface=mixed, status=mixed]
# source-pane

Solid-compatible source code editor for [solid-panes](https://github.com/solid/solid-panes) system

Extracted from the solid-panes monolithic repository.

The source code allows one to mint a new source code file
and display and edit an existing one.

If the user edits a data file (such as turtle format) then
the syntax is checked before they save it back.

Once selected this pane as a view of a file, then the pen icon allows to switch to editing mode, and the check mark button allows the file to be saved back.

Editing can be aborted by the cancel(X) button.

### Graph facts

- Source pane --uses--> solid-ui-error-state  (source: raw/docs/source-pane/README.md [interface=mixed, status=mixed]; evidence: "the source pane shows")
- Source pane --renders--> HTML  (source: raw/user-guide-legacy/views/source/userguide.md [interface=old, status=legacy]; evidence: "The source of data resources (e.g., Turtle, HTML, etc.) can be viewed and edited via the Source view")
- Source pane --renders--> Source code file  (source: raw/docs/source-pane/README.md [interface=mixed, status=mixed]; evidence: "The source code allows one to mint a new source code file")
- Human-readable pane --renders--> HTML  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Source pane --renders--> Turtle  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Create a text files (e.g., Turtle, JSON, RDF, ShEx and SHACL shapes, etc.)")
- Source pane --renders--> JSON  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Create a text files (e.g., Turtle, JSON, RDF, ShEx and SHACL shapes, etc.)")
- Source pane --renders--> Resource  (source: raw/user-guide-legacy/appendix/userroles.md [interface=old, status=legacy]; evidence: "Display the source of a resource")
- Save source --partOf--> Source pane  (source: raw/user-guide-legacy/views/source/userguide.md [interface=old, status=legacy]; evidence: "To save edits to the source: 1. Click")
- Source pane --relatedTo--> solid-panes  (source: raw/docs/source-pane/README.md [interface=mixed, status=mixed]; evidence: "Extracted from the solid-panes monolithic repository.")
- Human-readable pane --renders--> JSON  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Save source --requires--> Write access  (source: raw/user-guide-legacy/views/source/userguide.md [interface=old, status=legacy]; evidence: "You need write access to the data resource to save edits")
- Write access --relatedTo--> Resource  (source: raw/user-guide-legacy/views/source/userguide.md [interface=old, status=legacy]; evidence: "You need write access to the data resource to save edits")

---

## Question 12

How can I view a Turtle file?

### Passages

[1] raw/user-guide-legacy/views/source/userguide.md > Source View User Guide > Introduction [interface=old, status=legacy]
## Introduction
The source of data resources (e.g., Turtle, HTML, etc.) can be viewed and edited via the Source view.

[2] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Viewing your Data [interface=old, status=legacy]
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

[3] raw/docs/source-pane/README.md > source-pane [interface=mixed, status=mixed]
# source-pane

Solid-compatible source code editor for [solid-panes](https://github.com/solid/solid-panes) system

Extracted from the solid-panes monolithic repository.

The source code allows one to mint a new source code file
and display and edit an existing one.

If the user edits a data file (such as turtle format) then
the syntax is checked before they save it back.

Once selected this pane as a view of a file, then the pen icon allows to switch to editing mode, and the check mark button allows the file to be saved back.

Editing can be aborted by the cancel(X) button.

[4] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Creating new Data [interface=old, status=legacy]
### Creating new Data
You can create new folders and data within any Pod folder to which you have create access.

To create a new folder or data resource:
1. [Navigate](#Navigation) to the folder in which you want to create the new resource.
2. Click the <img src="https://solidos.github.io/solid-ui/src/icons/noun_34653_green.svg" alt="Create" width="16"> icon for the folder.
3. Several icons are displayed showing the types of resource that can be created:
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_99101.svg" alt="Address Book" width="16" > [Address Book](./views/addressbook/userguide.md). List of contacts.
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_346319.svg" alt="Chat" width="16">   [Chat](./views/chat/userguide.md). A short chat session.
    * <img src="https://solidos.github.io/solid-ui/src/icons/dokieli-logo.png" alt="Dokieli" width="16" > [Dokieli](https://dokie.li/). Clientside editor for decentralised article publishing, annotations and social interactions.
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_973694_expanded.svg" alt="Folder" width="16" > Folder. A named folder.
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_1689339.svg" alt="Long Chat" width="16" > [Long Chat](./views/longchat/userguide.md). A multi-day chat session.
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_66617.svg" alt="Meeting" width="16" > [Meeting](./views/meeting/userguide.md).
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_79217.svg" alt="Note Pad" width="16" > [Note Pad](./views/notepad/userguide.md). A multi-user notepad.
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_346777.svg" alt="Scheduled Event" width="16" > [Scheduled Event](./views/scheduledevent/userguide.md).
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_109873.svg" alt="Source" width="16" > [Source](./views/source/userguide.md). Create a text files (e.g., Turtle, JSON, RDF, ShEx and SHACL shapes, etc.).
4. Select the type of resource you want to create.
5. Enter the name of the new resource, and click the <img src="https://solidos.github.io/solid-ui/src/icons/noun_1180158.svg" alt="Continue" width="16" > Continue button.
6. The selected resource will be created in the folder.

_**Tip:** The filename extension of Dokieli documents must be `.html`._

_**Tip:** Drag and drop a file onto the <img src="https://solidos.github.io/solid-ui/src/icons/noun_34653_green.svg" alt="Create" width="16"> button, and it will be uploaded to that folder._

[5] raw/docs/source-pane/README.md > source-pane > File explorer integration [interface=mixed, status=mixed]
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

### Graph facts

- Source pane --renders--> Turtle  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Create a text files (e.g., Turtle, JSON, RDF, ShEx and SHACL shapes, etc.)")
- Source pane --renders--> Resource  (source: raw/user-guide-legacy/appendix/userroles.md [interface=old, status=legacy]; evidence: "Display the source of a resource")
- Source pane --renders--> HTML  (source: raw/user-guide-legacy/views/source/userguide.md [interface=old, status=legacy]; evidence: "The source of data resources (e.g., Turtle, HTML, etc.) can be viewed and edited via the Source view")
- Source pane --renders--> Source code file  (source: raw/docs/source-pane/README.md [interface=mixed, status=mixed]; evidence: "The source code allows one to mint a new source code file")
- Source pane --uses--> source-pane-source-provider  (source: raw/docs/source-pane/README.md [interface=mixed, status=mixed]; evidence: "The pane returns a headless")
- Source pane --uses--> SourceEditorCard  (source: raw/docs/source-pane/README.md [interface=mixed, status=mixed]; evidence: "loads `SourceEditorCard` only when Source is selected")
- Source pane --uses--> File explorer provider  (source: raw/docs/source-pane/README.md [interface=mixed, status=mixed]; evidence: "Mount the returned pane beneath")
- Source pane --renders--> JavaScript files  (source: raw/docs/source-pane/README.md [interface=mixed, status=mixed]; evidence: "JavaScript files (`.js`, `.mjs`, `.cjs`) offer and prefer Source")
- Folder view --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "The folder and data resources in the root folder are displayed as a tree")
- Source pane --renders--> Text file  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display the source of a text file")
- Data as N3 --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display the resource in Notation3 (N3) language")
- RDF/XML --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display the resource as RDF/XML")

---

## Question 13

Can I see JSON in a color coded syntax in SolidOS next release?

### Passages

[1] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Accessing data [interface=old, status=legacy]
## Accessing data

To access the data stored in a Solid Pod via the SolidOS:

1. In a web browser, navigate to the root Uniform Resource Locator (URL) for the Pod you want to access (e.g., [`https://suser.solidcommunity.net`](https://suser.solidcommunity.net)):
2. You will see a view of the public data within the Pod:

    <img src="./assets/Public_Home.png" alt="Home View (Public)" width="1024" style="border: 1; border-style:solid; border-color: rgb(200,200,200)">

You can see different views of the data by clicking the various View icons just below the header. For example, the Folder view:

<img src="./assets/Public_Folder.png" alt="Folder View (Public)" width="1024" style="border: 1; border-style:solid; border-color: rgb(200,200,200)">

_**Tip:** To return to the default View, click the Solid icon in the top-left corner of the SolidOS._

_**Notes:**_
* _When viewing another person's pod, make sure to add the origin of that pod as a trusted app on your own profile._
* _When viewing another person's pod, if you want to make use of Developer or PowerUser features, you need to set your preferences file (often found at `/settings/prefs.ttl` in your pod) to be world-readable._

[2] raw/user-guide-legacy/views/sharing/userguide.md > Sharing View User Guide > View [interface=old, status=legacy]
## View
To display the Sharing view for a folder or data resource:
1. In the [SolidOS Databrowser](./../../README.md), navigate to the resource.
2. Select the <img src="https://solidos.github.io/solid-ui/src/icons/padlock-timbl.svg" alt="Sharing" width="16" > Sharing view.
3. The Sharing settings for the selected resource are displayed:

<img src="Sharing_View.png" alt="Sharing" width="1024" style="border: 1; border-style:solid; border-color: rgb(200,200,200)">

For each of the Sharing groups - Owners, Editors, Posters, Submitters, Viewers, the Sharing view displays the group members and the assigned permissions.

_**Tip:** Clicking the <img src="https://solidos.github.io/solid-ui/src/originalIcons/go-to-this.png" alt="Sharing" width="16"> Goto icon next to the user's Profile image/name will display the user's profile._

[3] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 1. Sharon's Update [interface=new, status=current, date=2026-11-25]
##### 1. Sharon's Update
- Sharon reports she has:
  - Finished the **human-readable panes**.
  - Completed a **PDF redesign**.
  - Worked on **JSON** (colour-coded and refreshed).
  - Added **Word (.docx) support**.
  - Fixed a few bugs.
- She has a **PR out** for review and wants to discuss technical topics later.

[4] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Creating new Data [interface=old, status=legacy]
### Creating new Data
You can create new folders and data within any Pod folder to which you have create access.

To create a new folder or data resource:
1. [Navigate](#Navigation) to the folder in which you want to create the new resource.
2. Click the <img src="https://solidos.github.io/solid-ui/src/icons/noun_34653_green.svg" alt="Create" width="16"> icon for the folder.
3. Several icons are displayed showing the types of resource that can be created:
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_99101.svg" alt="Address Book" width="16" > [Address Book](./views/addressbook/userguide.md). List of contacts.
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_346319.svg" alt="Chat" width="16">   [Chat](./views/chat/userguide.md). A short chat session.
    * <img src="https://solidos.github.io/solid-ui/src/icons/dokieli-logo.png" alt="Dokieli" width="16" > [Dokieli](https://dokie.li/). Clientside editor for decentralised article publishing, annotations and social interactions.
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_973694_expanded.svg" alt="Folder" width="16" > Folder. A named folder.
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_1689339.svg" alt="Long Chat" width="16" > [Long Chat](./views/longchat/userguide.md). A multi-day chat session.
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_66617.svg" alt="Meeting" width="16" > [Meeting](./views/meeting/userguide.md).
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_79217.svg" alt="Note Pad" width="16" > [Note Pad](./views/notepad/userguide.md). A multi-user notepad.
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_346777.svg" alt="Scheduled Event" width="16" > [Scheduled Event](./views/scheduledevent/userguide.md).
    * <img src="https://solidos.github.io/solid-ui/src/icons/noun_109873.svg" alt="Source" width="16" > [Source](./views/source/userguide.md). Create a text files (e.g., Turtle, JSON, RDF, ShEx and SHACL shapes, etc.).
4. Select the type of resource you want to create.
5. Enter the name of the new resource, and click the <img src="https://solidos.github.io/solid-ui/src/icons/noun_1180158.svg" alt="Continue" width="16" > Continue button.
6. The selected resource will be created in the folder.

_**Tip:** The filename extension of Dokieli documents must be `.html`._

_**Tip:** Drag and drop a file onto the <img src="https://solidos.github.io/solid-ui/src/icons/noun_34653_green.svg" alt="Create" width="16"> button, and it will be uploaded to that folder._

[5] raw/user-guide-legacy/views/source/userguide.md > Source View User Guide > View [interface=old, status=legacy]
## View
To display the Source view for a folder or data resource:
1. In the [SolidOS Databrowser](./../../README.md), navigate to the resource.
2. Select the <img src="https://solidos.github.io/solid-ui/src/icons/noun_109873.svg" alt="Source" width="16" > Source view.
3. The source for the selected resource is displayed:

<img src="Source_View.png" alt="Source" width="1024" style="border: 1; border-style:solid; border-color: rgb(200,200,200)">

### Graph facts

- Pod --requires--> Trusted application  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "make sure to add the origin of that pod as a trusted app on your own profile")
- Developer --requires--> Preferences file  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "if you want to make use of Developer or PowerUser features, you need to set your preferences file")
- Power User --requires--> Preferences file  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "if you want to make use of Developer or PowerUser features, you need to set your preferences file")
- Pod --partOf--> SolidOS  (source: config/taxonomy.ttl, taxonomy link)
- SolidOS --relatedTo--> Pod  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "create, share and collaborate on data stored within Solid Pods")
- Trusted application --relatedTo--> Pod  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "list them as trusted to access data within your Pod")
- Human-readable pane --renders--> JSON  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Next release --requires--> File explorer  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "Only when the file explorer is completely finished, regardless of the state of other things")
- Power User --renders--> Note Pad  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "View additional SolidOS views such as")
- Folder view --renders--> Container  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "The folder and data resources in the root folder are displayed as a tree")
- Folder view --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "The folder and data resources in the root folder are displayed as a tree")
- Source pane --renders--> JSON  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Create a text files (e.g., Turtle, JSON, RDF, ShEx and SHACL shapes, etc.)")

---

## Question 14

What text content types can human readable pane render?

### Passages

[1] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 2. Discussion: Human-Readable Pane & Consolidation [interface=new, status=current, date=2026-11-25]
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

[2] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 3. Discussion: Word (.docx) Rendering [interface=new, status=current, date=2026-11-25]
##### 3. Discussion: Word (.docx) Rendering
- **Alain** asks how the docx rendering was done. Sharon used a package called **"docx viewer"** (dynamically imported).
- **Alain's concern:** docx is not a text content type—it's a very specific XML, not readable by normal XML, and **cannot be edited with source**. He questions whether it belongs in the human-readable pane or should have its own pane.
- **Timea** notes it depends on the user group: to a user, a docx is just a Word document; to a developer, it's a different structure. She suggests **testing it on a staging/test server** and deciding afterward.
- Sharon notes it's **easy to make a pane**—not a lot of code to render a Word document—and she can do it if needed.
- **Alain** asks about Excel rendering. Sharon says she almost did it but held back, though packages exist for Microsoft-related rendering and simple Excel rendering.
- **Timea's guidance:** The focus should be on **finishing the UX of SolidOS with its current features**, not adding features. Every change comes with expectations (e.g., if a separate office pane is added, users will expect Excel, Google Drive presentations, etc.).
- **Timea's proposal:** Start a **dedicated pane for office rendering** in a **separate branch**, move docx out of the human pane into it, and leave that branch feature **open for a few releases** (needs more discussion, more formats, proper testing). She would **not even pull this into the grant work goal** for now.
- **Alain** notes docx has a special difficulty: they are **not able to delete it** (an XML issue raised a few years ago). Sharon says she hasn't tried deleting it but will test and remove it if needed.

[3] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 4. Melvin's Update: Dynamic Panes [interface=new, status=current, date=2026-11-25]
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

[4] raw/meetings/2026_11_25.md > SolidOS Team Meeting > Technical discussion > Key Decisions (Full Meeting) [interface=new, status=current, date=2026-11-25]
### Key Decisions (Full Meeting)

1. **Image and video panes** will be restored as separate panes; the consolidation is postponed until dynamic panes are implemented.
2. **Markdown and PDF improvements** stay in the human-readable pane for now.
3. **Word (.docx) rendering** should be moved to a **dedicated office pane in a separate branch**, kept open for several releases, and **not included in the grant work goal** at this time.
4. **Focus** remains on finishing SolidOS UX with current features—not adding new features.
5. **Dynamic panes timeline:** The team will look into dynamic loading panes **next year before the Solid Symposium (May)**, with a showcase goal.
6. **Make staging the default branch** on GitHub for all repos (after a few more days checking side effects)—nothing changes for current developers; it helps newcomers (PRs auto-target staging) and enables Dependabot.
7. **Stepwise dependency updates:** Alain does **minor** dependency updates on staging now; **major production dependencies** (especially TypeScript) deferred. Development dependencies are not a concern at this stage.
8. **Next release (3.2.0)** only when the **file explorer is completely finished**; all ticket focus goes to file explorer.
9. **Documentation** proceeds in parallel (must be handwritten, not AI-generated).
10. **End-to-end tests** should eventually run in orchestration before test-server deployment, failing the deployment on error—approached stepwise.

[5] raw/docs/source-pane/README.md > source-pane > File explorer integration [interface=mixed, status=mixed]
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

### Graph facts

- Human-readable pane --renders--> HTML  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Human-readable pane --renders--> Markdown  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Human-readable pane --renders--> JSON  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Human-readable pane --renders--> Plain text  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Human-readable pane --doesNotRender--> Video  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "video should remain a separate pane")
- Video pane --renders--> Video  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "a separate video pane (registered above it) always rendered video first")
- Image pane --renders--> Image  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "Image and video must be moved back into their own panes as before")
- Human-readable pane --renders--> PDF  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "PDF redesign) can stay in the human-readable pane for now")
- Image pane --plannedFor--> Dynamic panes  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "the consolidation is postponed until dynamic panes are implemented")
- Video pane --plannedFor--> Dynamic panes  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "the consolidation is postponed until dynamic panes are implemented")
- Human-readable pane --partOf--> Pane  (source: config/taxonomy.ttl, taxonomy link)
- Image pane --partOf--> Pane  (source: config/taxonomy.ttl, taxonomy link)

---

## Question 15

What text content types does human readable pane not render?

### Passages

[1] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 2. Discussion: Human-Readable Pane & Consolidation [interface=new, status=current, date=2026-11-25]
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

[2] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 3. Discussion: Word (.docx) Rendering [interface=new, status=current, date=2026-11-25]
##### 3. Discussion: Word (.docx) Rendering
- **Alain** asks how the docx rendering was done. Sharon used a package called **"docx viewer"** (dynamically imported).
- **Alain's concern:** docx is not a text content type—it's a very specific XML, not readable by normal XML, and **cannot be edited with source**. He questions whether it belongs in the human-readable pane or should have its own pane.
- **Timea** notes it depends on the user group: to a user, a docx is just a Word document; to a developer, it's a different structure. She suggests **testing it on a staging/test server** and deciding afterward.
- Sharon notes it's **easy to make a pane**—not a lot of code to render a Word document—and she can do it if needed.
- **Alain** asks about Excel rendering. Sharon says she almost did it but held back, though packages exist for Microsoft-related rendering and simple Excel rendering.
- **Timea's guidance:** The focus should be on **finishing the UX of SolidOS with its current features**, not adding features. Every change comes with expectations (e.g., if a separate office pane is added, users will expect Excel, Google Drive presentations, etc.).
- **Timea's proposal:** Start a **dedicated pane for office rendering** in a **separate branch**, move docx out of the human pane into it, and leave that branch feature **open for a few releases** (needs more discussion, more formats, proper testing). She would **not even pull this into the grant work goal** for now.
- **Alain** notes docx has a special difficulty: they are **not able to delete it** (an XML issue raised a few years ago). Sharon says she hasn't tried deleting it but will test and remove it if needed.

[3] raw/meetings/2026_11_25.md > SolidOS Team Meeting > Technical discussion > Key Decisions (Full Meeting) [interface=new, status=current, date=2026-11-25]
### Key Decisions (Full Meeting)

1. **Image and video panes** will be restored as separate panes; the consolidation is postponed until dynamic panes are implemented.
2. **Markdown and PDF improvements** stay in the human-readable pane for now.
3. **Word (.docx) rendering** should be moved to a **dedicated office pane in a separate branch**, kept open for several releases, and **not included in the grant work goal** at this time.
4. **Focus** remains on finishing SolidOS UX with current features—not adding new features.
5. **Dynamic panes timeline:** The team will look into dynamic loading panes **next year before the Solid Symposium (May)**, with a showcase goal.
6. **Make staging the default branch** on GitHub for all repos (after a few more days checking side effects)—nothing changes for current developers; it helps newcomers (PRs auto-target staging) and enables Dependabot.
7. **Stepwise dependency updates:** Alain does **minor** dependency updates on staging now; **major production dependencies** (especially TypeScript) deferred. Development dependencies are not a concern at this stage.
8. **Next release (3.2.0)** only when the **file explorer is completely finished**; all ticket focus goes to file explorer.
9. **Documentation** proceeds in parallel (must be handwritten, not AI-generated).
10. **End-to-end tests** should eventually run in orchestration before test-server deployment, failing the deployment on error—approached stepwise.

[4] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 4. Melvin's Update: Dynamic Panes [interface=new, status=current, date=2026-11-25]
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

[5] raw/docs/source-pane/README.md > source-pane > File explorer integration [interface=mixed, status=mixed]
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

### Graph facts

- Human-readable pane --renders--> HTML  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Human-readable pane --renders--> Markdown  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Human-readable pane --renders--> JSON  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Human-readable pane --renders--> Plain text  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "includes: Zocally (transcription ambiguity), HTML, Markdown, JSON, plain text, and iframe")
- Human-readable pane --doesNotRender--> Video  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "video should remain a separate pane")
- Video pane --renders--> Video  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "a separate video pane (registered above it) always rendered video first")
- Image pane --renders--> Image  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "Image and video must be moved back into their own panes as before")
- Human-readable pane --renders--> PDF  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "PDF redesign) can stay in the human-readable pane for now")
- Image pane --plannedFor--> Dynamic panes  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "the consolidation is postponed until dynamic panes are implemented")
- Video pane --plannedFor--> Dynamic panes  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "the consolidation is postponed until dynamic panes are implemented")
- Human-readable pane --partOf--> Pane  (source: config/taxonomy.ttl, taxonomy link)
- Image pane --partOf--> Pane  (source: config/taxonomy.ttl, taxonomy link)
