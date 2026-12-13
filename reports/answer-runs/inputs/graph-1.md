# Answering task

Answer using only the passages below. Give the file paths you used. If the passages do not answer the question, say 'Not documented'. Each passage lists its scope (interface, version, status); say which scope the answer applies to. You also get graph facts. Each fact cites a raw file and an evidence quote; cite the raw file, never the graph. A fact whose source is config/taxonomy.ttl is a link between concepts, not a claim from a source: do not use it as evidence. Answer scope: if the passages answer the question for the new interface, give only that answer and leave out the old-interface one. If only old-interface material answers it, say so explicitly (for example 'Only the old interface is documented; not confirmed for the new interface') and still give that answer, even if you are not sure it is still correct. Say 'Not documented' only when no passage answers it for either interface. Never present old-interface material as new-interface behaviour.

Format: a short answer (at most 250 words), then a line 'Sources:' with the raw file paths you used, or the single word 'Not documented' when no passage answers the question for either interface.

Use only the text of this file. Do not open any other file, do not search the repository, and do not use outside knowledge about SolidOS. Answer every question independently.

---

## Question 1

In the current release, from the Databrowser, how do I get to the files and folders in my pod?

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

[2] raw/user-guide-legacy/views/sharing/userguide.md > Sharing View User Guide > Introduction [interface=old, status=legacy]
## Introduction
Solid allows you to control who can access folders and data resources within your Pod, and what permission they have — i.e., read, create, update, and/or delete.

[3] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality [interface=old, status=legacy]
## Pod Functionality

You can use SolidOS to browse and maintain the data within the Pod.

[4] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Navigation [interface=old, status=legacy]
### Navigation

SolidOS allows you to navigate through the data to which you have read access.

1. If necessary, click the Solid logo to display the <img src="https://solidos.github.io/solid-ui/src/icons/noun_547570.svg" alt="Home" width="16" > Home view.
2. Display the <img src="https://solidos.github.io/solid-ui/src/icons/noun_973694_expanded.svg" alt="Folder" width="16" > Folder view.
3. The folder and data resources in the root folder are displayed as a tree.
4. Nagivate through the tree by <img src="https://solidos.github.io/solid-ui/src/originalIcons/tbl-expand-trans.png" alt="Expand" width="16" >expanding and <img src="https://solidos.github.io/solid-ui/src/originalIcons/tbl-collapse.png" alt="Collapse" width="16" >collapsing folders and data resources.

_**Tip:** You can enter the URL for a folder or data resource in the web browser address bar to navigate directly to that resource._

[5] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Accessing data [interface=old, status=legacy]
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

### Graph facts

- Source pane --renders--> Turtle  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Create a text files (e.g., Turtle, JSON, RDF, ShEx and SHACL shapes, etc.)")
- Source pane --renders--> JSON  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Create a text files (e.g., Turtle, JSON, RDF, ShEx and SHACL shapes, etc.)")
- Source pane --renders--> ShEx  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Create a text files (e.g., Turtle, JSON, RDF, ShEx and SHACL shapes, etc.)")
- Source pane --renders--> SHACL shapes  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Create a text files (e.g., Turtle, JSON, RDF, ShEx and SHACL shapes, etc.)")
- Dokieli --requires--> .html extension  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "The filename extension of Dokieli documents must be")
- Container --requires--> Create access  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "create new folders and data within any Pod folder to which you have create access")
- Container --partOf--> Pod  (source: raw/user-guide-legacy/views/sharing/userguide.md [interface=old, status=legacy]; evidence: "who can access folders and data resources within your Pod")
- Source pane --renders--> Container  (source: raw/user-guide-legacy/views/source/userguide.md [interface=old, status=legacy]; evidence: "To display the Source view for a folder or data resource")
- Pod --partOf--> SolidOS  (source: config/taxonomy.ttl, taxonomy link)
- SolidOS --relatedTo--> Pod  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "create, share and collaborate on data stored within Solid Pods")
- Power User --renders--> Note Pad  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "View additional SolidOS views such as")
- Pod --requires--> Trusted application  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "make sure to add the origin of that pod as a trusted app on your own profile")

---

## Question 2

Does the current mashlib version display all my storages?

### Passages

[1] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > 11. Alain's Update [interface=new, status=current, date=2026-11-25]
#### 11. Alain's Update
- **Alain** published **mashlib 3.7.2**. He had difficulties with **NPM**:
  - NPM was very slow; there's an automatic internal approval that takes **5–10 minutes** before a package can be reused.
  - When publishing mashlib, he had to publish folder pane then solid panes, waiting for each approval; sometimes it failed because his process didn't wait long enough.
  - He also used the ability to publish an **interim version from staging** for the first time—previously he used pre-releases, but now he can publish the current latest instead. Resolved; working now.
- **Sharon** asks whether the issue was code-related or a fluke. **Alain** says it's not the code—it's the **orchestrator** usage and NPM itself (possibly overloaded, speculating **due to AI** pushing lots of packages). He accidentally published two fake releases (not visible), but this is resolved.
- **Timea** says she had the same issue and thanks Alain for the release.

[2] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Round-Table Updates > 7. Timea's Use Case & Implementation Details [interface=new, status=current, date=2026-11-25]
##### 7. Timea's Use Case & Implementation Details
- **Timea** likes the idea of opening file types with specific apps—e.g., all certain file types open with **LiquidChat** (an app by Jackson she's a fan of).
- **Melvin** clarifies you can do that now; the three methods are optional, not all required.
  - **Server-level** is easiest/safest: the person starting the server chooses which panes go in the registry.
  - Everything is URL-based; the URL has JavaScript with the functions: **name, icon, render, label**.
- **Melvin** notes the implementation is very easy—**10–20 lines**—and he's put in a pull request for mashlib. Dynamic panes were first raised in **2019**, then again in **2022**; now they're very close. Implemented in **JSS**; patch for **mashlib** exists; next is **PodOS** with a type index.

[3] raw/meetings/2026_11_25.md > SolidOS Team Meeting > Technical discussion > Action Items (Full Meeting) [interface=new, status=current, date=2026-11-25]
### Action Items (Full Meeting)

- **Alain:** Research GitHub default-branch switch side effects (tags, GH Pages, release notes) with AI; report next week. Look at end-to-end test repo and assess plausibility of adding to orchestrator. Do minor dependency updates on staging. Publish mashlib 3.7.2 (done). Ask about a meeting tomorrow (can't).
- **Timea & Alain:** Both check the tagging/release-notes behavior on main vs. staging; chat on findings.
- **Timea:** Recategorize the GitHub release-plan tickets, narrow to file explorer, and tag with **"320 next"**. Develop documentation strategy. Work on **RDF forms in solid-ui**. Review Tim's preference view PR next week. Bring Angelo into the dynamic panes/PodOS discussion for the grant. Applied to Solid Symposium (one proposal); applying with Angelo and Noel for a second proposal on pod app tooling today (last day).
- **Sharon:** Full steam ahead on **file explorer**; ensure all tickets tagged for next release. Possibly freshen the **pad pane** and move it to **WebSockets**. Help with documentation once Timea has a strategy.
- **Melvin:** Document the three dynamic pane registration options in technical detail (code, side effects) for Timea. Expected next week. Working on Commons theme prototyping. Next: PodOS type index.
- **Team:** Preference pane work continues.
- **Timea & Sharon:** Meet after a 5–10 minute break for ~30 minutes to discuss technical topics; second meeting to be recorded and sent to Alain.

---

[4] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > NLNet Grant Priorities & Release Planning > 1. Dependency Update Release [interface=new, status=current, date=2026-11-25]
##### 1. Dependency Update Release
- **Timea** states: from the NLNet grant perspective, they are **full steam ahead on the file explorer**—the next big goal. However, they need a **dependency update release** on all repos—**not done for a year**. It needs a dedicated mashlib release **without any features or further developments**.
- **Dilemma:** Do the file explorer, release mashlib, then do the dependency update release—or switch to the dependency update release now, then continue with file explorer?
- **Alain** asks why separate them. **Timea's rationale:** It will likely introduce **major releases** to some repos (big changes). If something breaks, she wants the topic **completely separated** so they don't have to test "is it the dependency update or the file explorer changes?" Separating concerns makes the release goal easier. But it takes time away from the time-sensitive file explorer (~**1–2 months** to finish).

[5] raw/meetings/2026_11_25.md > SolidOS Team Meeting > SolidOS Team Meeting — November 25, 2026 (Full AI Transcript Summary) > Transition to Technical Agenda: Staging vs. Main Branch > 2. Alain's Response [interface=new, status=current, date=2026-11-25]
##### 2. Alain's Response
- Alain thinks it can be done. The issue with mashlib is they use **many repos, not one**. Changes mostly go into UI or solid logic. The concern is that when someone pushes to main, **it may fail**—he's not entirely clear on it.

### Graph facts

- mashlib --relatedTo--> Folder pane  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "had to publish folder pane then solid panes")
- mashlib --relatedTo--> solid-panes  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "had to publish folder pane then solid panes")
- Dynamic panes --relatedTo--> mashlib  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "patch for mashlib exists")
- Dependency update release --relatedTo--> mashlib  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "It needs a dedicated mashlib release without any features or further developments")
- Dynamic panes --plannedFor--> PodOS  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "next is PodOS with a type index")
- Dynamic panes --uses--> Pane registry  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "registering the interface with the pane registry")
- Dynamic panes --relatedTo--> JSS  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "Implemented in JSS")
- Dependency update release --relatedTo--> File explorer  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "she wants the topic completely separated so they don't have to test")
- RDF forms --partOf--> solid-ui  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "Work on RDF forms in solid-ui")
- Pad pane --plannedFor--> WebSockets  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "Possibly freshen the pad pane and move it to WebSockets")
- File explorer --relatedTo--> NLnet grant  (source: raw/meetings/2026_11_25.md [interface=new, status=current, date=2026-11-25]; evidence: "from the NLNet grant perspective, they are full steam ahead on the file explorer")

---

## Question 3

How do I display more of my own storages in SolidOS?

### Passages

[1] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Viewing your Data [interface=old, status=legacy]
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

[2] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Pod Functionality > Navigation [interface=old, status=legacy]
### Navigation

SolidOS allows you to navigate through the data to which you have read access.

1. If necessary, click the Solid logo to display the <img src="https://solidos.github.io/solid-ui/src/icons/noun_547570.svg" alt="Home" width="16" > Home view.
2. Display the <img src="https://solidos.github.io/solid-ui/src/icons/noun_973694_expanded.svg" alt="Folder" width="16" > Folder view.
3. The folder and data resources in the root folder are displayed as a tree.
4. Nagivate through the tree by <img src="https://solidos.github.io/solid-ui/src/originalIcons/tbl-expand-trans.png" alt="Expand" width="16" >expanding and <img src="https://solidos.github.io/solid-ui/src/originalIcons/tbl-collapse.png" alt="Collapse" width="16" >collapsing folders and data resources.

_**Tip:** You can enter the URL for a folder or data resource in the web browser address bar to navigate directly to that resource._

[3] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Context-Free Functionality > Preferences [interface=old, status=legacy]
### Preferences
You can configure your SolidOS user experience by setting your [roles(s)](#Role), [manage your trusted applications](#Manage-your-trusted-applications) or even [delete your Solid account](#Delete-your-Solid-account) via the Preferences view.

To display the Preferences view:
1. Either click the Solid logo or select **Preferences** from the dropdown menu in the top-right of SolidOS.
2. Click the **Preferences** tab.

[4] raw/user-guide-legacy/views/sharing/userguide.md > Sharing View User Guide > View [interface=old, status=legacy]
## View
To display the Sharing view for a folder or data resource:
1. In the [SolidOS Databrowser](./../../README.md), navigate to the resource.
2. Select the <img src="https://solidos.github.io/solid-ui/src/icons/padlock-timbl.svg" alt="Sharing" width="16" > Sharing view.
3. The Sharing settings for the selected resource are displayed:

<img src="Sharing_View.png" alt="Sharing" width="1024" style="border: 1; border-style:solid; border-color: rgb(200,200,200)">

For each of the Sharing groups - Owners, Editors, Posters, Submitters, Viewers, the Sharing view displays the group members and the assigned permissions.

_**Tip:** Clicking the <img src="https://solidos.github.io/solid-ui/src/originalIcons/go-to-this.png" alt="Sharing" width="16"> Goto icon next to the user's Profile image/name will display the user's profile._

[5] raw/user-guide-legacy/appendix/userroles.md > User Roles [interface=old, status=legacy]
meeting. | Power User | | <img src="https://solidos.github.io/solid-ui/src/originalIcons/w3c/n3_smaller.png" alt="Data as N3" width="16"> N3 | Display the resource in Notation3 (N3) language. | Developer | | <img src="https://solidos.github.io/solid-ui/src/icons/noun_79217.svg" alt="Note Pad" width="16"> [Note Pad](./../views/notepad/userguide.md) | A note pad. | Power User | | Playlist | An audio playlist. | Power User | | [Profile](./../views/profile/userguide.md) | Your public profile. | Default | | <img src="https://solidos.github.io/solid-ui/src/originalIcons/22-text-xml4.png" alt="RDF/XML" width="16"> RDF/XML | Display the resource as RDF/XML. | Developer | | <img src="https://solidos.github.io/solid-ui/src/icons/noun_346777.svg" alt="Scheduled Event" width="16"> [Schedule](./../views/scheduledevent/userguide.md) | A scheduled event. | Power User | | <img src="https://solidos.github.io/solid-ui/src/icons/padlock-timbl.svg" alt="Sharing" width="16"> [Sharing](./../views/sharing/userguide.md) | Display/update the sharing permissions for the resource. | Default | | <img src="https://solidos.github.io/solid-ui/src/icons/noun_138712.svg" alt="Slideshow" width="16"> Slideshow | Display a slideshow of the images contained within the container. | Power User | | <img src="https://solidos.github.io/solid-ui/src/originalIcons/foaf/foafTiny.gif" alt="Friends" width="16"> [Social](./../views/friends/userguide.md) | Your friends. | Default | | <img src="https://solidos.github.io/solid-ui/src/icons/noun_109873.svg" alt="Source" width="16"> [Source](./../views/source/userguide.md) | Display the source of a resource. | Default | | [Trusted Applications](./../README.md#manage-your-trusted-applications) | Applications that are trusted to access your Pod. | Default | | <img src="https://solidos.github.io/solid-ui/src/originalIcons/tango/22-emblem-system.png" alt="Under the Hood" width="16"> [Under the Hood](./../views/underthehood/userguide.md) | Access 'under the hood' functionality regarding the resource. Additionally, allows you to delete a resource. | Developer | | Video | Display videos. | Default |

### Graph facts

- Source pane --renders--> Text file  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display the source of a text file")
- Sharing pane --renders--> Sharing permissions  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display/update the sharing permissions for the resource")
- Slideshow --renders--> Image  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display a slideshow of the images contained within the container")
- Data as N3 --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display the resource in Notation3 (N3) language")
- RDF/XML --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display the resource as RDF/XML")
- Source pane --renders--> Resource  (source: raw/user-guide-legacy/appendix/userroles.md [interface=old, status=legacy]; evidence: "Display the source of a resource")
- Sharing pane --renders--> Resource  (source: raw/user-guide-legacy/views/sharing/userguide.md [interface=old, status=legacy]; evidence: "To display the Sharing view for a folder or data resource")
- Role --relatedTo--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Depending upon the type of resource selected and your preferred")
- Under the Hood --relatedTo--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "delete existing folder and data resources on which you have delete permission via the")
- Role --partOf--> Preferences view  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "via the Preferences view")
- Folder view --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "The folder and data resources in the root folder are displayed as a tree")
- Resource --partOf--> Pod  (source: raw/user-guide-legacy/views/sharing/userguide.md [interface=old, status=legacy]; evidence: "who can access folders and data resources within your Pod")

---

## Question 4

How can I view a private resource?

### Passages

[1] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Context-Free Functionality > Your stuff [interface=old, status=legacy]
### Your stuff
As you create resources in your Pod (e.g., address books), you can define them as private and/or public. This causes links to the resources to be displayed in the **Private things** and/or **Public things** panels to allow for easy access.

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

[3] raw/user-guide-legacy/views/sharing/userguide.md > Sharing View User Guide > View [interface=old, status=legacy]
## View
To display the Sharing view for a folder or data resource:
1. In the [SolidOS Databrowser](./../../README.md), navigate to the resource.
2. Select the <img src="https://solidos.github.io/solid-ui/src/icons/padlock-timbl.svg" alt="Sharing" width="16" > Sharing view.
3. The Sharing settings for the selected resource are displayed:

<img src="Sharing_View.png" alt="Sharing" width="1024" style="border: 1; border-style:solid; border-color: rgb(200,200,200)">

For each of the Sharing groups - Owners, Editors, Posters, Submitters, Viewers, the Sharing view displays the group members and the assigned permissions.

_**Tip:** Clicking the <img src="https://solidos.github.io/solid-ui/src/originalIcons/go-to-this.png" alt="Sharing" width="16"> Goto icon next to the user's Profile image/name will display the user's profile._

[4] raw/user-guide-legacy/views/source/userguide.md > Source View User Guide > View [interface=old, status=legacy]
## View
To display the Source view for a folder or data resource:
1. In the [SolidOS Databrowser](./../../README.md), navigate to the resource.
2. Select the <img src="https://solidos.github.io/solid-ui/src/icons/noun_109873.svg" alt="Source" width="16" > Source view.
3. The source for the selected resource is displayed:

<img src="Source_View.png" alt="Source" width="1024" style="border: 1; border-style:solid; border-color: rgb(200,200,200)">

[5] raw/user-guide-legacy/views/sharing/userguide.md > Sharing View User Guide > Specific Sharing for a Resource [interface=old, status=legacy]
## Specific Sharing for a Resource
By default, resources within a folder inherit the permissions from the parent folder. 

To set specific sharing for the resource:
1. Click the **Set the sharing of folder contents separately from the sharing for the folder** button.
2. This causes the sharing groups (Owners, Editors, Posters, Submitters, Viewers) for the specific resource to be displayed.

To reset the sharing for the resource back to the default:
1. Click the **Stop specific sharing for this folder/file** button.

### Graph facts

- Private things --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "links to the resources to be displayed in the Private things and/or Public things panels")
- Public things --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "links to the resources to be displayed in the Private things and/or Public things panels")
- Resource --partOf--> Pod  (source: raw/user-guide-legacy/views/sharing/userguide.md [interface=old, status=legacy]; evidence: "who can access folders and data resources within your Pod")
- Data as N3 --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display the resource in Notation3 (N3) language")
- RDF/XML --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display the resource as RDF/XML")
- Source pane --renders--> Resource  (source: raw/user-guide-legacy/appendix/userroles.md [interface=old, status=legacy]; evidence: "Display the source of a resource")
- Container --partOf--> Pod  (source: raw/user-guide-legacy/views/sharing/userguide.md [interface=old, status=legacy]; evidence: "who can access folders and data resources within your Pod")
- Sharing pane --renders--> Resource  (source: raw/user-guide-legacy/views/sharing/userguide.md [interface=old, status=legacy]; evidence: "To display the Sharing view for a folder or data resource")
- Pod --partOf--> SolidOS  (source: config/taxonomy.ttl, taxonomy link)
- SolidOS --relatedTo--> Pod  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "create, share and collaborate on data stored within Solid Pods")
- Role --relatedTo--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Depending upon the type of resource selected and your preferred")
- Under the Hood --relatedTo--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "delete existing folder and data resources on which you have delete permission via the")

---

## Question 5

Why can I not access someone's resource in their storage?

### Passages

[1] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Context-Free Functionality > Your storage [interface=old, status=legacy]
### Your storage

The **Your storage** menu item brings you to an overview of all the resources within your Pod. This will always display the storage of your WebID, so it is your personal storage. Even if you navigate to a different Pod, you can still view your personal storage.

To view your storage:
1. Select **Your storage** from the dropdown menu.
2. A folder view of your storage is displayed.

To visualize and have access to the storage of another user, you have two options, at the moment:

1. Add the storage directly in your profile/card.

   Your storage is connected to your profile with a triple like `:me space:storage </> . `. You can simply add more triples with the same predicate, like `:me space:storage <otherWebID>`, to your WebID Profile Document (that is, in your file that can be found under a URI like this one: `<https://timea.solidcommunity.net/profile/card#me>`). An example of the triple to be added is `:me space:storage <https://suser.solidcommunity.net> .`

_**remark:** Make sure you have the correct prefix for `space:storage`. The full URI is `<http://www.w3.org/ns/pim/space#storage>`.
_**remark:** You will only be able to visualize the resources that are readable with your WebID in the available Pods.

2. Navigate to a person's Pod and log in.

   You will be prompted to authorize the new person's Pod to access your Pod. This is required as a preliminary step; otherwise, your Pod storage cannot be accessed and displayed. If you authorize the new WebID to access your store, then you can see the store of the new Pod as a new option in the drop down header menu.

   In the next screenshot, I (`<https://timea.solidcommunity.net/profile/card#me>`) was visiting the pod of `<https://sharonstrats.inrupt.net/profile/card#me>`, and at the same time, I have added <https://timea-test.solidcommunity.net/profile/card#me> as an extra store that belongs to me.

![Displaying more stores](./assets/Another_Pods_Storage.png)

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

[3] raw/user-guide-legacy/README.md > SolidOS Databrowser Frontend User Guide > Accessing data [interface=old, status=legacy]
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

[4] raw/user-guide-legacy/views/sharing/userguide.md > Sharing View User Guide > Custom Sharing [interface=old, status=legacy]
## Custom Sharing
The sharing permissions for a given resource can be updated to provide access to specific users, groups, bots, authenticated agents, trusted applications, or even everyone.

[5] raw/user-guide-legacy/views/sharing/userguide.md > Sharing View User Guide > Specific Sharing for a Resource [interface=old, status=legacy]
## Specific Sharing for a Resource
By default, resources within a folder inherit the permissions from the parent folder. 

To set specific sharing for the resource:
1. Click the **Set the sharing of folder contents separately from the sharing for the folder** button.
2. This causes the sharing groups (Owners, Editors, Posters, Submitters, Viewers) for the specific resource to be displayed.

To reset the sharing for the resource back to the default:
1. Click the **Stop specific sharing for this folder/file** button.

### Graph facts

- Storage menu item --renders--> Storage  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "brings you to an overview of all the resources within your Pod")
- Storage --uses--> space:storage  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Your storage is connected to your profile with a triple like")
- space:storage --registeredIn--> WebID Profile Document  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "add more triples with the same predicate")
- Pod --requires--> WebID  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "You will be prompted to authorize the new person's Pod to access your Pod")
- Resource --partOf--> Pod  (source: raw/user-guide-legacy/views/sharing/userguide.md [interface=old, status=legacy]; evidence: "who can access folders and data resources within your Pod")
- Resource --partOf--> Storage  (source: config/taxonomy.ttl, taxonomy link)
- Storage --relatedTo--> WebID  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "This will always display the storage of your WebID, so it is your personal storage")
- Storage --relatedTo--> Pod  (source: config/taxonomy.ttl, taxonomy link)
- Storage menu item --relatedTo--> Storage  (source: config/taxonomy.ttl, taxonomy link)
- Pod --requires--> Trusted application  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "make sure to add the origin of that pod as a trusted app on your own profile")
- Folder view --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "The folder and data resources in the root folder are displayed as a tree")
- Data as N3 --renders--> Resource  (source: raw/user-guide-legacy/README.md [interface=old, status=legacy]; evidence: "Display the resource in Notation3 (N3) language")
