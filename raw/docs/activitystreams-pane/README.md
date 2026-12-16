---
type: readme
repository: https://github.com/SolidOS/activitystreams-pane
url: https://github.com/SolidOS/activitystreams-pane/blob/228c2fd710fc2c698823535b454c90f4926a5abb/README.md
branch: main
commit: 228c2fd710fc2c698823535b454c90f4926a5abb
commit_date: 2025-10-22
retrieved: 2026-12-15
interface: mixed
status: current
---

# activitystreams-pane

A visualization of [Activity Streams](https://www.w3.org/TR/activitystreams-vocabulary/) types for solid-panes.

## Demo

📗 [Storybook](https://solid.github.io/activitystreams-pane/)

## Currently supported types

- [Note](https://www.w3.org/TR/activitystreams-vocabulary/#dfn-note)

## Contribute

### Tech stack

- Typescript
- React
- Jest
- Eslint
- SolidOS

### Tests

To run all tests:
```shell script
npm run test
npm run test-e2e
```

#### Unit tests

Unit tests use `jest` and are placed in the test/unit folder and have `*.spec.ts` extension.

#### E2E tests

End-to-End (E2E) tests verify the rendering of the whole pane and are placed under `./e2e-tests`.

### Dev Server

Start a webpack dev server:

```shell script
npm start
```

Visit `http://localhost:8080/` to render the pane. Adjust `const noteUri` in `./dev/index.ts` to show a
 different resource.
 
### Build

```
npm run build
```

The build is done by `tsc`, webpack is only used as dev server and not for production build.