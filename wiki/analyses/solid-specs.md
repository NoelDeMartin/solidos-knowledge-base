---
type: analysis
title: Solid specifications (Solid Protocol and Access Control Policy)
description: What the two specification snapshots in raw/docs/specs are (Solid Protocol 0.11.0 of 2024-05-12 and the ACP Editor's Draft of 2022-09-29), their main sections and key terms.
sources:
  - resource: ../../raw/docs/specs/solid-protocol-0.11.0.html
  - resource: ../../raw/docs/specs/acp-specification.html
  - resource: ../../raw/meetings/2022_04_06.md
  - resource: ../../raw/meetings/2022_04_13.md
  - resource: ../../raw/meetings/2023_05_03.md
  - resource: ../../raw/meetings/2026_10_07.md
  - resource: ../../raw/releases/mashlib.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "Solid Protocol 0.11.0; ACP Editor's Draft 2022-09-29; SolidOS versions not documented by the sources"
  period: 2022-09/2024-05
  interface: not applicable
---

# Solid specifications

The wiki holds snapshots of two specifications. Versions and dates matter, so they are stated first. Both come from the Solid Community Group; neither is a W3C Standard.

| Specification | Version and date | Status | Snapshot file |
|---|---|---|---|
| Solid Protocol | version 0.11.0, 12 May 2024 (first published 2020-12-16) | Draft Community Group Report; "not a W3C Standard nor is it on the W3C Standards Track" [src: raw/docs/specs/solid-protocol-0.11.0.html] | `raw/docs/specs/solid-protocol-0.11.0.html` |
| Access Control Policy (ACP) | 2022-09-29 | Solid Editor's Draft, "still subject to change" [src: raw/docs/specs/acp-specification.html] | `raw/docs/specs/acp-specification.html` |

Dating notes:

- The Solid Protocol URL `https://solidproject.org/TR/protocol` always serves the latest published version. The snapshot is pinned to the dated permalink `https://solidproject.org/TR/2024/protocol-20240512`, version 0.11.0; the previous version is `https://solidproject.org/TR/2022/protocol-20221231` [src: raw/docs/specs/solid-protocol-0.11.0.html]. A newer version may exist now; the sources do not say.
- The ACP header date is 2022-09-29. The file was retrieved on 2026-12-16 and the server reported a last-modified date of 2023-10-20; neither is the document date [src: raw/docs/specs/acp-specification.html].

## Solid Protocol 0.11.0

Purpose: it "connects a set of specifications that, together, provide applications with secure and permissioned access to externally stored data in an interoperable way". It is for resource server developers and for application developers writing clients [src: raw/docs/specs/solid-protocol-0.11.0.html].

Main sections (numbered as in the table of contents): 1 Introduction (terminology, namespaces, conformance, relation to LDP); 2 HTTP; 3 URIs (slash semantics, persistence); 4 Resources (storage, containment, auxiliary resources); 5 Reading and writing resources (including N3 Patches); 6 Linked Data Notifications; 7 Live update (Solid Notifications Protocol); 8 CORS; 9 Identity (WebID); 10 Authentication (Solid-OIDC, WebID-TLS); 11 Authorization (WAC, ACP); 12 HTTP definitions (the `Accept-Put` header); 13 Considerations (security, privacy, accessibility, internationalization) [src: raw/docs/specs/solid-protocol-0.11.0.html].

Key terms, as the specification defines them [src: raw/docs/specs/solid-protocol-0.11.0.html]:

- **Storage:** "a space of URIs that affords agents controlled access to resources". Servers MUST provide one or more storages. The storage resource (`pim:Storage`) is the root container for everything it contains, and servers advertise it with a `Link` header of `rel="type"` pointing at `http://www.w3.org/ns/pim/space#Storage`. See [Pod](../concepts/pod.md).
- **Resource:** the target of an HTTP request identified by a URI. See [Resource](../concepts/resource.md).
- **Container resource:** a hierarchical collection of resources that contains other resources, including containers. Container behaviour corresponds to the LDP Basic Container and MUST be supported by servers; there is a 1-1 correspondence between containment triples and the path hierarchy, so orphan resources cannot be created. See [Container](../concepts/container.md).
- **Auxiliary resources:** supplementary resources (access control description, description resource) attached to a subject resource; they are deleted with it. The defined types are Web Access Control (link relation `acl`) and Description Resource (`describedby`).
- **Agent and owner:** an agent is a person, social entity or software identified by a URI, for example a WebID. An owner is identified by a URI and implicitly controls all resources in a storage.
- **WebID:** an HTTP URI denoting an agent; dereferencing it returns an RDF WebID Profile document. See [WebID](../concepts/webid.md).
- **Authentication:** Solid-OIDC defines how resource servers verify relying parties and end users. WebID-TLS was the initial mechanism; the current recommendation is Solid-OIDC. See [Authentication](../concepts/authentication.md).
- **Authorization:** servers MUST conform to Web Access Control (WAC), to Access Control Policy (ACP), or to both; clients MUST conform to the specification(s) they use as the text states for each. See [Access control](../concepts/access-control.md).
- **Operations:** read, write and append operations are defined (append means information can be added but not removed).

## Access Control Policy (ACP), Editor's Draft 2022-09-29

ACP "is a language for describing, controlling, and granting access to resources" [src: raw/docs/specs/acp-specification.html]. Its sections are: 1 Introduction (RDF and ACP terminology, example graphs, data model, ontology); 2 Conformance; 3 Context graph; 4 Authorization graph (Access Control Resource, Access Control, Policy, Matcher); 5 Access grant graph; 6 Access control resolution; 7 Server implementation (conforming resource server and conforming ACP server) [src: raw/docs/specs/acp-specification.html].

Key terms [src: raw/docs/specs/acp-specification.html]:

- **Context graph:** describes the attributes of one resource access instance (target, agent, client, issuer).
- **Authorization graph:** defines the conditions for granting access modes through Access Control Resources, Access Controls, Policies and Matchers.
- **Access grant graph:** the result of applying an authorization graph to a context graph; access control resolution is the algorithm that does this.
- **Policy:** connects Access Controls to allowed and denied access modes and to sets of Matchers. **Matcher:** describes matching contexts, for example by agent.
- **Resource server duty:** conforming resource servers include a `Link` header with `rel` value `acl` pointing at the controlled resource's Access Control Resource.

## WAC and ACP

The Solid Protocol allows either mechanism [src: raw/docs/specs/solid-protocol-0.11.0.html]. Team meetings record the practical picture:

- 2022-04-06: an app developer was told that most servers work with WAC, one server (ESS) works with ACP, and an app should support both [src: raw/meetings/2022_04_06.md].
- 2022-04-13: a contributor decided not to support ACP in the first version of an app [src: raw/meetings/2022_04_13.md].
- 2026-10-07: notes say a new authorisation system in LWS "allows the use of WAC and ACP" [src: raw/meetings/2026_10_07.md]. See [LWS](../concepts/lws.md).

## How SolidOS uses the specifications

The two snapshots do not themselves mention SolidOS. The sources give only indirect links: a 2023-05-03 meeting item reviewed the change from Solid Protocol 0.9 to 0.10 [src: raw/meetings/2023_05_03.md], and Mashlib 1.7.12 changed the dashboard to use `pim:storage` to discover and display storage URLs [src: raw/releases/mashlib.md] (the release file is described in [Mashlib releases](mashlib-releases.md)). Which protocol version SolidOS targets, and whether any SolidOS component implements ACP, is not documented by these sources. See [Solid standard](../concepts/solid-standard.md).

## Related

- [Solid standard](../concepts/solid-standard.md), [Access control](../concepts/access-control.md), [WebID](../concepts/webid.md), [LWS](../concepts/lws.md)
- [Mashlib releases](mashlib-releases.md)
