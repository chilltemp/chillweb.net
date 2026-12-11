// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// https://astro.build/config
export default defineConfig({
  site: 'https://www.chillweb.net',
  // Bare paths (/homepage/common), as the Nextra site served them.
  trailingSlash: 'never',
  build: { format: 'directory' },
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
      expressiveCode: { themes: ['dark-plus'] },
      components: {
        // Starlight's default Head, then Vercel Analytics.
        Head: './src/components/Head.astro',
      },
      // A new top-level folder needs one line here.
      sidebar: [
        { label: 'home', slug: '' },
        { label: 'Homepage', items: [{ autogenerate: { directory: 'homepage' } }] },
        { label: 'Mac', items: [{ autogenerate: { directory: 'mac' } }] },
        { label: 'NEXT.js', items: [{ autogenerate: { directory: 'nextjs' } }] },
        // scanner sits between NEXT.js and Uptime Kuma, as on the Nextra site (alphabetical by folder).
        { slug: 'scanner' },
        { label: 'Uptime Kuma', items: [{ autogenerate: { directory: 'uptime_kuma' } }] },
      ],
    }),
  ],
});
