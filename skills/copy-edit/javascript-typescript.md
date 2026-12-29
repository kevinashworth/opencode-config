# JavaScript and TypeScript review rules

Use the categories in `standard.md`. These safeguards take precedence
over cutting redundant prose. If an edit might change behavior, skip it.

## Distinguish comments from code

Markers are hints. `https://` in a string, a regex literal, a template
literal, JSX text and a generator's leading `*` are not comments.
Never join tokens, change a significant line break or alter automatic
semicolon insertion by removing a comment.

## Preserve JSDoc and TSDoc contracts

In JavaScript, comments can supply the types. Keep this entire block
even though the function name explains the operation:

```js
/**
 * @template T
 * @param {T[]} items
 * @returns {T | undefined}
 */
function first(items) { return items[0]; }
```

Preserve type expressions, casts, overloads, parameter names, optional
markers, defaults and tags such as `@type`, `@typedef` and `@satisfies`.
In both languages, retain tags and their meaning, including `@deprecated`,
`@internal`, `@public`, `@throws`, `@example`, inline links and custom
tags. Keep examples intact. Don't remove API documentation required by
the project or change which declaration a block documents.

In TypeScript, a plain restatement can go:

```ts
// Return the first item.
return items[0];
```

Keep the `return` line. Compress a wordy constraint such as
`// It is important to note that the API rejects empty batches.`
to `// The API rejects empty batches.`

## Preserve tool directives

Keep each directive verbatim, including its explanation and position
relative to the code it controls. Don't remove intervening lines if that
would retarget a directive. Examples include:

- `// @ts-check`, `// @ts-nocheck`, `// @ts-ignore`, `// @ts-expect-error`,
  `/// <reference types="vite/client" />`, `/** @jsxImportSource preact */`
- `// eslint-disable-next-line`, `// prettier-ignore`, `// biome-ignore`
- `/* @__PURE__ */`, `/* webpackChunkName: "dashboard" */`, `/* @vite-ignore */`
- `/* istanbul ignore next */`, `/* c8 ignore next */`, `//# sourceMappingURL=...`

## JSX and TSX

For a standalone comment-only child, delete the complete `{/* … */}`
including braces and indentation. For example, remove only the middle line:

```tsx
<nav>
  {/* Render the menu */}
  <Menu />
</nav>
```

For compression, retain the delimiters. Never leave empty braces, remove
an expression, or change rendered text or spacing (including `{' '}`).
Skip inline deletions if adjacent text or whitespace could merge.
