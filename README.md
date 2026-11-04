This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app).

## Secret-scanning pre-commit hook

`.githooks/pre-commit` runs [Gitleaks](https://github.com/gitleaks/gitleaks) on the staged changes and blocks a commit that holds a secret. It and `.gitleaks.toml` are copies; the masters live in the `network-config` repo. Change the master first, then copy it here.

- **Setup, once per clone:** `brew install gitleaks`, then `git config core.hooksPath .githooks`. The `prepare` script sets the same path on `npm install`, but install also runs the `postinstall` decrypt script, so set it by hand on a fresh clone. Before the first commit in a clone, check that `git config core.hooksPath` prints `.githooks`.
- ⛔ **Never skip or switch off the hook** (people and agents alike): no `--no-verify`, no `-n`, no unsetting `core.hooksPath`.
- A false positive gets an `[[allowlists]]` entry with a `description` in `.gitleaks.toml`, approved by the repo owner. Inline `gitleaks:allow` comments are ignored, and the hook refuses a commit while a `.gitleaksignore` exists.

## Getting Started

First, run the development server:

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
# or
bun dev
```

Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

You can start editing the page by modifying `app/page.tsx`. The page auto-updates as you edit the file.

This project uses [`next/font`](https://nextjs.org/docs/app/building-your-application/optimizing/fonts) to automatically optimize and load [Geist](https://vercel.com/font), a new font family for Vercel.

## Learn More

To learn more about Next.js, take a look at the following resources:

- [Next.js Documentation](https://nextjs.org/docs) - learn about Next.js features and API.
- [Learn Next.js](https://nextjs.org/learn) - an interactive Next.js tutorial.

You can check out [the Next.js GitHub repository](https://github.com/vercel/next.js) - your feedback and contributions are welcome!

## Deploy on Vercel

The easiest way to deploy your Next.js app is to use the [Vercel Platform](https://vercel.com/new?utm_medium=default-template&filter=next.js&utm_source=create-next-app&utm_campaign=create-next-app-readme) from the creators of Next.js.

Check out our [Next.js deployment documentation](https://nextjs.org/docs/app/building-your-application/deploying) for more details.
