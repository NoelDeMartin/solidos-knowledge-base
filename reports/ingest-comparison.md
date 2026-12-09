# Ingest comparison: GPT-6 Luna and Claude Sonnet 5.5

## Context

This report compares the 2026-12-08 ingest runs on branches
`ingest1GPT6Luna` and `ingest2Sonnet55`. Counts and proposal lists come from
their wiki logs; page counts and content were checked against the concept pages
on each branch. The existing SolidOS page is not counted as a new page.

| Measure | GPT-6 Luna | Claude Sonnet 5.5 |
|---|---:|---:|
| New concept pages | 19 | 12 |
| Shared concepts with the other run | 12 | 12 |
| Concepts unique to this run | 7 | 0 |
| Candidates for human review | 10 | 15* |
| Logged time | 5m 29s | 4m 54s |
| Logged credits | 3.7 | 119.6 |
| PR opened | No | No |

*Counting "staging and release process" as one candidate.

## Proposed concepts

| Proposal | Luna | Sonnet |
|---|---|---|
| Address Book, Chat, Friends, Long Chat, Meeting, Notepad, Profile, Scheduled Event, Under the Hood, User Roles | Candidate | Candidate |
| Dynamic panes and office pane | Outside pilot scope | Candidates |
| Preference pane, trusted applications, staging and release process | Not listed | Candidates |

The Luna log did not state the number of created pages; the count of 19 comes
from the branch diff. The Sonnet log recorded 12.

## Concept content comparison

| Concept | Similarity | Main difference |
|---|---|---|
| Access control | Legacy permissions and an open access-control discussion | Luna includes Address Book group sharing; Sonnet adds inheritance and trusted applications. Their scope metadata differs. |
| File explorer provider | `composeExplorer` and shared context | Sonnet adds editor timing and reactive-property details; Luna marks the interface mixed, Sonnet new. |
| File explorer | Legacy folder tree and the meeting's release focus | Sonnet adds the estimate, ticket label, planned actions and provider link, and notes that the old-to-new relationship is undocumented. |
| Human-readable pane | Formats and the decision to keep image and video separate | Sonnet adds PDF/Markdown plans, the proposed office pane, rationale and release uncertainty. |
| Image pane | Decision to keep it separate | Sonnet adds background, rationale and an old-interface note. |
| Video pane | Decision to keep it separate | Sonnet adds selection behaviour, rationale and the legacy Video view. |
| mashlib | 3.7.2 and dependency-update plans | Sonnet adds publishing order, staging and the unexplained 3.7.2/3.2.0 discrepancy. |
| Pane | Pane interface and dynamic registration | Sonnet details prototype registration methods and security concerns, and adds legacy views and roles. |
| Sharing pane | Legacy sharing and newer design work | Sonnet adds legacy controls and proposed UI changes, noting that the changes are not confirmed released. |
| Source pane | Editing, syntax checks and JavaScript selection | Sonnet adds editor integration and failure handling, and flags the README's questionable date. |
| Storage menu item | Legacy "Your storage" label | Sonnet explains WebID storage and adding another Pod; new-interface behaviour is not documented. |
| Three-dot menu | Planned delete and index actions | Sonnet adds the legacy deletion procedure. Luna uses `file-actions-menu.md` and draft status; Sonnet uses `three-dot-menu.md` and stable status. Both map to the same taxonomy concept. |

### Pages created only by Luna

| Concept | Luna page | Related coverage in Sonnet |
|---|---|---|
| Pod | Browsing and maintaining Pod data, subject to permissions | No dedicated page |
| Storage | Legacy storage overview and adding another Pod | Similar detail in Storage menu item |
| Container | Legacy "folder" terminology | Mentioned within other pages |
| Resource | Pod items and available views | Mentioned within other pages |
| File tree | Expandable legacy folder tree | Covered in File explorer |
| Content type | Resource type and Source selection | Related detail in Source pane |
| Pane selection | Legacy selection by resource type and roles | Related detail in Pane |

## Source comparison

These are source files declared on each page. A dagger (†) means the file is
listed in frontmatter but not cited inline on that page.

| Concept | Luna sources | Sonnet sources |
|---|---|---|
| Access control | Sharing, Address Book, Provenance†, Meeting | Sharing, Guide, Meeting |
| File explorer provider | Source README | Source README |
| File explorer | Guide, Provenance†, Meeting | Guide, Meeting, Roles, Source README |
| Human-readable pane | Meeting | Meeting |
| Image pane | Meeting | Meeting, Roles |
| Video pane | Meeting | Meeting, Roles |
| mashlib | Meeting | Meeting |
| Pane | Meeting | Meeting, Guide, Roles |
| Sharing pane | Sharing, Provenance†, Meeting | Sharing, Meeting, Roles |
| Source pane | Source view, Provenance†, Source README | Source view, Source README, Guide, Roles |
| Storage menu item | Guide, Provenance† | Guide, Provenance |
| Three-dot menu | Meeting | Meeting, Under the Hood |

| Pages only created by Luna | Luna sources |
|---|---|
| Pod, Storage, Container, Resource, File tree, Pane selection | Guide, Provenance† |
| Content type | Guide, Provenance†, Source README |

Source key:

- **Meeting:** [2026-11-25 meeting](../raw/meetings/2026_11_25.md)
- **Guide:** [legacy guide](../raw/user-guide-legacy/README.md)
- **Provenance:** [legacy snapshot metadata](../raw/user-guide-legacy/_source.md)
- **Roles:** [legacy user roles](../raw/user-guide-legacy/appendix/userroles.md)
- **Sharing:** [legacy sharing guide](../raw/user-guide-legacy/views/sharing/userguide.md)
- **Address Book:** [legacy address-book guide](../raw/user-guide-legacy/views/addressbook/userguide.md)
- **Source view:** [legacy Source guide](../raw/user-guide-legacy/views/source/userguide.md)
- **Source README:** [source-pane README](../raw/docs/source-pane/README.md)
- **Under the Hood:** [legacy Under the Hood guide](../raw/user-guide-legacy/views/underthehood/userguide.md)

Sonnet draws on more legacy guides for shared pages; Luna uniquely uses the
Address Book guide on Access control. Listing snapshot provenance without an
inline citation is not necessarily a problem: it is metadata, rather than a
prose claim. This comparison checks citations, not whether each claim is
supported by its source.

## Observations and limitations

- The Sonnet log records scope and source inconsistencies, FAQ and known-issue
  additions, and passing validation. The Luna log does not mention these.
- Access control and File explorer provider have different scope metadata
  between runs. Sonnet's Access control page is marked old/legacy but also
  discusses the new interface.
- The Three-dot menu needs one canonical path and an intentional lifecycle
  status if the runs are combined.
- Sonnet's mixed-interface File explorer page has a `2026-11` period despite
  also discussing the legacy guide. Several other Sonnet pages similarly use
  that period alongside older material.
- Sonnet flags the source-pane snapshot date, but the apparent inconsistency
  needs human verification.
- The Sonnet writer was instructed not to create the seven additional concept
  pages that Luna created. The two runs therefore do not isolate model
  differences; page counts alone cannot establish which model would route or
  create concepts better under identical instructions.
- No complete claim-by-claim source audit was performed for this comparison.

## Conclusion

The observed result suggests that GPT-6 Luna, the lower-tier model, did better
at creating concepts and linking them to sources, while Claude Sonnet 5.5
appears to have written better textual descriptions of each concept. This is a
preliminary interpretation: the runs had different instructions, and source
support and descriptive quality have not been independently scored.

The logged credit use was 3.7 for Luna and 119.6 for Sonnet: Sonnet used
115.9 more credits, about 32.3 times as many, for these runs.
