// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// https://astro.build/config
export default defineConfig({
  site: 'https://www.chillweb.net',
  // Bare paths (/homepage/common), as the old Nextra site served them.
  trailingSlash: 'never',
  build: { format: 'directory' },
  // The site's own notes moved from /nextjs/ to /site/ (CW-1 D3). In a static build these are
  // meta-refresh pages, for the local preview; vercel.json's redirects give real 308s on Vercel.
  redirects: {
    '/nextjs': '/site',
    '/nextjs/encrypted_git_files': '/site/encrypted_git_files',
    '/nextjs/favicon': '/site/favicon',
  },
  integrations: [
    starlight({
      title: 'chillweb.net',
      // Imported from the decrypted file (npm install's postinstall), served hashed.
      logo: { src: './public/enc/code.svg', alt: 'Logo' },
      favicon: '/enc/favicon.svg',
      head: [
        {
          tag: 'link',
          attrs: { rel: 'icon', type: 'image/png', href: '/enc/favicon-96x96.png', sizes: '96x96' },
        },
        { tag: 'link', attrs: { rel: 'shortcut icon', href: '/enc/favicon.ico' } },
        {
          tag: 'link',
          attrs: { rel: 'apple-touch-icon', sizes: '180x180', href: '/enc/apple-touch-icon.png' },
        },
        { tag: 'meta', attrs: { name: 'apple-mobile-web-app-title', content: 'chillweb.net' } },
        { tag: 'link', attrs: { rel: 'manifest', href: '/enc/site.webmanifest' } },
      ],
      // "Edit page" opens the file on dev, where page edits go. No lastUpdated key: the date shown
      // is the page's frontmatter lastUpdated only, never a git date (CW-3 G7).
      editLink: { baseUrl: 'https://github.com/chilltemp/chillweb.net/edit/dev/' },
      // The site's colours, logo tint and column width (CW-3).
      customCss: ['./src/styles/custom.css'],
      expressiveCode: {
        themes: ['dark-plus'],
        // Code blocks on the page colour; terminal frames (bash) ignore codeBackground.
        styleOverrides: { codeBackground: '#111111', frames: { terminalBackground: '#111111' } },
      },
      components: {
        // Starlight's default Head, then Vercel Analytics.
        Head: './src/components/Head.astro',
        // Always dark, whatever the OS or a stored choice says.
        ThemeProvider: './src/components/ThemeProvider.astro',
        // No theme selector (dark only).
        ThemeSelect: './src/components/ThemeSelect.astro',
      },
      // A new top-level folder needs one line here.
      sidebar: [
        { label: 'home', slug: '' },
        { label: 'Homepage', items: [{ autogenerate: { directory: 'homepage' } }] },
        { label: 'Mac', items: [{ autogenerate: { directory: 'mac' } }] },
        // scanner sits before Uptime Kuma, as on the old Nextra site (alphabetical by folder).
        { slug: 'scanner' },
        { label: 'This site', items: [{ autogenerate: { directory: 'site' } }] },
        { label: 'Uptime Kuma', items: [{ autogenerate: { directory: 'uptime_kuma' } }] },
      ],
    }),
  ],
});
