import { getCollection } from 'astro:content';

const site = 'https://reginas-journal.vercel.app';

export async function GET() {
  const posts = await getCollection('posts');
  const paths = ['/', '/about/', ...posts.map(p => `/posts/${p.id}/`)];
  const urls = paths.map(p => `  <url><loc>${new URL(p, site).href}</loc></url>`).join('\n');
  return new Response(
    `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`,
    { headers: { 'Content-Type': 'application/xml' } }
  );
}
