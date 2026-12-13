# Answering task

Answer using only the passages below. Give the file paths you used. If the passages do not answer the question, say 'Not documented'. Each passage lists its scope (interface, version, status); say which scope the answer applies to. Answer scope: if the passages answer the question for the new interface, give only that answer and leave out the old-interface one. If only old-interface material answers it, say so explicitly (for example 'Only the old interface is documented; not confirmed for the new interface') and still give that answer, even if you are not sure it is still correct. Say 'Not documented' only when no passage answers it for either interface. Never present old-interface material as new-interface behaviour.

Format: a short answer (at most 250 words), then a line 'Sources:' with the raw file paths you used, or the single word 'Not documented' when no passage answers the question for either interface.

Use only the text of this file. Do not open any other file, do not search the repository, and do not use outside knowledge about SolidOS. Answer every question independently.

---

## Question 16

What new content types can SolidOS display?

### Passages

[1] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Creating new Data [interface=old, status=legacy]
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

[4] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Navigation [interface=old, status=legacy]
### Navigation

SolidOS allows you to navigate through the data to which you have read access.

1. If necessary, click the Solid logo to display the <img src="https://solidos.github.io/solid-ui/src/icons/noun_547570.svg" alt="Home" width="16" > Home view.
2. Display the <img src="https://solidos.github.io/solid-ui/src/icons/noun_973694_expanded.svg" alt="Folder" width="16" > Folder view.
3. The folder and data resources in the root folder are displayed as a tree.
4. Nagivate through the tree by <img src="https://solidos.github.io/solid-ui/src/originalIcons/tbl-expand-trans.png" alt="Expand" width="16" >expanding and <img src="https://solidos.github.io/solid-ui/src/originalIcons/tbl-collapse.png" alt="Collapse" width="16" >collapsing folders and data resources.

_**Tip:** You can enter the URL for a folder or data resource in the web browser address bar to navigate directly to that resource._

[5] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide [interface=old, status=legacy]
# SolidOS Databrowser Frontend User Guide

- [SolidOS Databrowser Frontend User Guide](#solidos-databrowser-frontend-user-guide)
  - [Introduction](#introduction)
  - [Accessing data](#accessing-data)
  - [Log In](#log-in)
  - [Log Out](#log-out)
  - [Pod Functionality](#pod-functionality)
    - [Navigation](#navigation)
    - [Viewing your Data](#viewing-your-data)
    - [Creating new Data](#creating-new-data)
    - [Deleting existing Data](#deleting-existing-data)
  - [Context-Free Functionality](#context-free-functionality)
    - [Show your profile](#show-your-profile)
    - [Your stuff](#your-stuff)
    - [Preferences](#preferences)
      - [Role](#role)
      - [Manage your trusted applications](#manage-your-trusted-applications)
        - [Add](#add)
        - [Update](#update)
        - [Delete](#delete)
      - [Delete your Solid account](#delete-your-solid-account)
    - [Edit your profile](#edit-your-profile)
    - [Your storage](#your-storage)

---

## Question 17

Is there a chat functionality in the file explorer?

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

[2] raw/user-guide-legacy/views/chat/userguide.md > Chat View User Guide [interface=old, status=legacy]
# Chat View User Guide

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

[5] raw/user-guide-legacy/views/meeting/userguide.md > Meeting View User Guide > Add Tools [interface=old, status=legacy]
## Add Tools
In addition to the basic meeting information and tools, you can add more tools to the meeting to capture additional details:
1. Click the <img src="https://solidos.github.io/solid-ui/src/icons/noun_19460_green.svg" alt="Add" width="16"> icon below the displayed meeting.
2. Several icons are displayed showing the tools that can be added:
    - <img src="https://solidos.github.io/solid-ui/src/icons/noun_339237.svg" alt="Participants" width="16"> Participants. Lists everyone who has joined the meeting.
    - <img src="https://solidos.github.io/solid-ui/src/icons/noun_346777.svg" alt="Schedule Poll" width="16"> Schedule Poll. Setup a poll of users on when to schedule another meeting.
    - <img src="https://solidos.github.io/solid-ui/src/icons/noun_48218.svg" alt="?" width="16"> Agenda. Setup a meeting agenda. _**Note:** This functionality is currently disabled._
    - <img src="https://solidos.github.io/solid-ui/src/icons/noun_79217.svg" alt="Shared Tools" width="16"> Shared Notes. A shared multi-user [Note Pad](./../notepad/userguide.md).
    - <img src="https://solidos.github.io/solid-ui/src/icons/noun_346319.svg" alt="Chat" width="16"> [Chat](./../chat/userguide.md). A short chat session. 
    - <img src="https://solidos.github.io/solid-ui/src/icons/noun_17020.svg" alt="Actions" width="16"> Actions. [Issue Tracker](https://github.com/solidos/issue-pane/blob/main/README.md) to track issues and action itens.
    - <img src="https://solidos.github.io/solid-ui/src/icons/noun_260227.svg" alt="Video Call" width="16"> Video Call. Conduct a video call for the meeting. _**Note:** The availability of this functionality is dependent upon your web browser [iFrame](https://www.w3.org/TR/2011/WD-html5-20110525/the-iframe-element.html#the-iframe-element) rules and camera permissions._
    - <img src="https://solidos.github.io/solid-ui/src/icons/noun_123691.svg" alt="Sharing" width="16"> [Sharing](./../views/sharing/userguide.md). Display/update the sharing permissions for the meeting.
    - <img src="https://solidos.github.io/solid-ui/src/icons/noun_66617.svg" alt="Meeting" width="16"> Meeting. Setup another meeting.
3. Click the appropriate icon for the tool you want to add.
4. If appropriate, a new tab for the selected tool is added to the tab bar for the meeting.
5. Click on the tool tab to activate/display the tool.

---

## Question 18

Why do I need access to a resource?

### Passages

[1] raw/user-guide-legacy/views/sharing/userguide.md > Sharing View User Guide > Custom Sharing [interface=old, status=legacy]
## Custom Sharing
The sharing permissions for a given resource can be updated to provide access to specific users, groups, bots, authenticated agents, trusted applications, or even everyone.

[2] raw/user-guide-legacy/views/sharing/userguide.md > Sharing View User Guide > Specific Sharing for a Resource [interface=old, status=legacy]
## Specific Sharing for a Resource
By default, resources within a folder inherit the permissions from the parent folder. 

To set specific sharing for the resource:
1. Click the **Set the sharing of folder contents separately from the sharing for the folder** button.
2. This causes the sharing groups (Owners, Editors, Posters, Submitters, Viewers) for the specific resource to be displayed.

To reset the sharing for the resource back to the default:
1. Click the **Stop specific sharing for this folder/file** button.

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

[4] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Context-Free Functionality > Preferences > Manage your trusted applications [interface=old, status=legacy]
#### Manage your trusted applications

Before you can use third-party applications, you need to add them to the allowlist (i.e., list them as trusted to access data within your Pod) via the Trusted Application table:

<img src="./assets/Manage_Your_Trusted_Apps.png" alt="Manage your Trusted Applications table" width="1024" style="border: 1; border-style:solid; border-color: rgb(200,200,200)">

[5] raw/user-guide-legacy/views/underthehood/userguide.md > Under the Hood View User Guide > Deleting the Resource [interface=old, status=legacy]
## Deleting the Resource
You can delete existing folder and data resources to which you have delete permission.

To delete an existing data resource:
1. Navigate to and open the resource you want to delete.
2. Click on the <img src="https://solidos.github.io/solid-ui/src/originalIcons/tango/22-emblem-system.png" alt="Under the Hood" width="16" height="16"> Under the Hood icon.
3. In the displayed panel, hover your mouse cursor to the left of the <img src="https://solidos.github.io/solid-ui/src/icons/noun_479395.svg" alt="Refresh" width="16"> Refresh icon. A <img src="https://solidos.github.io/solid-ui/src/icons/noun_2188_red.svg" alt="Remove" width="16"> Remove icon will become visible:
4. Click the <img src="https://solidos.github.io/solid-ui/src/icons/noun_2188_red.svg" alt="Remove" width="16"> Remove  icon to delete the resource.
5. Confirm the deletion by clicking the **Delete file** button.

_**Tip:** You need to refresh your web browser for the deletion to be visible in the Folder view._

---

## Question 19

How do I delete a resource?

### Passages

[1] raw/user-guide-legacy/views/underthehood/userguide.md > Under the Hood View User Guide > Deleting the Resource [interface=old, status=legacy]
## Deleting the Resource
You can delete existing folder and data resources to which you have delete permission.

To delete an existing data resource:
1. Navigate to and open the resource you want to delete.
2. Click on the <img src="https://solidos.github.io/solid-ui/src/originalIcons/tango/22-emblem-system.png" alt="Under the Hood" width="16" height="16"> Under the Hood icon.
3. In the displayed panel, hover your mouse cursor to the left of the <img src="https://solidos.github.io/solid-ui/src/icons/noun_479395.svg" alt="Refresh" width="16"> Refresh icon. A <img src="https://solidos.github.io/solid-ui/src/icons/noun_2188_red.svg" alt="Remove" width="16"> Remove icon will become visible:
4. Click the <img src="https://solidos.github.io/solid-ui/src/icons/noun_2188_red.svg" alt="Remove" width="16"> Remove  icon to delete the resource.
5. Confirm the deletion by clicking the **Delete file** button.

_**Tip:** You need to refresh your web browser for the deletion to be visible in the Folder view._

[2] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Context-Free Functionality > Preferences > Delete your Solid account [interface=old, status=legacy]
#### Delete your Solid account
If you no longer want your Solid Pod, you can delete your account:
1. Click the **Delete your account** link at the bottom of the Preferences page.
2. You are redirected to the Delete Account page for the Solid server.
3. Follow the displayed instructions to delete your account.

_**Note:** The actual workflow for deleting your account depends upon the Solid server you are using. For example, [Node Solid Server (NSS)](https://github.com/solid/node-solid-server/blob/main/docs/how-to-delete-your-account.md)._

_**Warning:** When your account is deleted, all of the data is deleted and cannot be restored._

[3] raw/user-guide-legacy/views/underthehood/userguide.md > Under the Hood View User Guide > Introduction [interface=old, status=legacy]
## Introduction

The Under the Hood view displays information about the resource that may be of interest, including the URL to the resource and how it could be directly edited. Addtionally, you can delete the resource if you have permission to do so.

<img src="Delete_Resource.png" alt="Delete an existing Resource" width="632">

[4] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Context-Free Functionality > Preferences > Manage your trusted applications > Delete [interface=old, status=legacy]
##### Delete
To revoke access for an existing trusted application, in the table of trusted applications:
1. Click **Delete** next to the application.
2. The application is immediately removed from the list of trusted applications.

[5] raw/user-guide-legacy/views/addressbook/userguide.md > Address Book User Guide > Groups > Delete Group [interface=old, status=legacy]
### Delete Group
To delete an existing group:

1. Hover the mouse cursor over the Group name.
2. A <img src="https://solidos.github.io/solid-ui/src/icons/noun_2188_red.svg" alt="Remove" width="16"> Remove icon is displayed. 
3. Click the <img src="https://solidos.github.io/solid-ui/src/icons/noun_2188_red.svg" alt="Remove" width="16"> Remove icon to delete the group.

---

## Question 20

Why do I need context free functionality?

### Passages

[1] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Context-Free Functionality [interface=old, status=legacy]
## Context-Free Functionality
Via SolidOS, you can access and maintain resources within your account, even if you have navigated to a different Pod.

To access the context-free functionality:
1. Display the dropdown menu in the top-right corner of SolidOS by clicking your Profile photo.
2. Select the appropriate menu option.

_**Tip:** Alternatively, you can access some of the context-free functionality by clicking the Solid logo in the SolidOS header, and then click the appropriate tab._

[2] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide [interface=old, status=legacy]
# SolidOS Databrowser Frontend User Guide

- [SolidOS Databrowser Frontend User Guide](#solidos-databrowser-frontend-user-guide)
  - [Introduction](#introduction)
  - [Accessing data](#accessing-data)
  - [Log In](#log-in)
  - [Log Out](#log-out)
  - [Pod Functionality](#pod-functionality)
    - [Navigation](#navigation)
    - [Viewing your Data](#viewing-your-data)
    - [Creating new Data](#creating-new-data)
    - [Deleting existing Data](#deleting-existing-data)
  - [Context-Free Functionality](#context-free-functionality)
    - [Show your profile](#show-your-profile)
    - [Your stuff](#your-stuff)
    - [Preferences](#preferences)
      - [Role](#role)
      - [Manage your trusted applications](#manage-your-trusted-applications)
        - [Add](#add)
        - [Update](#update)
        - [Delete](#delete)
      - [Delete your Solid account](#delete-your-solid-account)
    - [Edit your profile](#edit-your-profile)
    - [Your storage](#your-storage)

[3] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Context-Free Functionality > Your stuff [interface=old, status=legacy]
### Your stuff
As you create resources in your Pod (e.g., address books), you can define them as private and/or public. This causes links to the resources to be displayed in the **Private things** and/or **Public things** panels to allow for easy access.

[4] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Context-Free Functionality > Preferences > Manage your trusted applications [interface=old, status=legacy]
#### Manage your trusted applications

Before you can use third-party applications, you need to add them to the allowlist (i.e., list them as trusted to access data within your Pod) via the Trusted Application table:

<img src="./assets/Manage_Your_Trusted_Apps.png" alt="Manage your Trusted Applications table" width="1024" style="border: 1; border-style:solid; border-color: rgb(200,200,200)">

[5] raw/user-guide-legacy/views/source/userguide.md > Source View User Guide > Save / Cancel [interface=old, status=legacy]
## Save / Cancel
To save edits to the source:
1. Click <img src="https://solidos.github.io/solid-ui/src/icons/noun_1180158.svg" alt="Continue" width="16"> below the Source view panel.
2. Based on the type of data resource being edited, the source will be syntax checked and: 
    1. If valid, the resource will be saved. 
    2. Otherwise, an error message is displayed describing the issue. The issue will need to be corrected before the resource can be saved.

_**Tips:**_
* _To cancel and discard any edits, click <img src="https://solidos.github.io/solid-ui/src/icons/noun_1180156.svg" alt="Cancel" width="16"> below the Source view panel._
* _You need write access to the data resource to save edits._
