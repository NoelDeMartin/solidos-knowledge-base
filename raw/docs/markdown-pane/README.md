---
type: readme
repository: https://github.com/SolidOS/markdown-pane
url: https://github.com/SolidOS/markdown-pane/blob/3df620b7d6b47f5f652edef730da7984b2bf36e6/README.md
branch: main
commit: 3df620b7d6b47f5f652edef730da7984b2bf36e6
commit_date: 2020-12-04
retrieved: 2026-12-15
interface: mixed
status: current
---

# markdown-pane

A SolidOS pane to render, create and edit markdown files.

## Contribute

### Tech stack

- Typescript
- React
- Jest
- Eslint
- Prettier
- SolidOS

### Tests

To run all tests:
```shell script
npm run test
```

#### Unit tests

Unit tests use `jest` and are placed next to the tested file as `*.test.ts(x)` files.

### Dev Server

Start a webpack dev server:

```shell script
npm start
```

Visit `http://localhost:8080/` to render the pane.
 
### Build

```
npm run build
```

The build is done by `tsc`, webpack is only used as dev server and not for production build.