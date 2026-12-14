import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const posts = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/posts" }),
  schema: z.object({
    title: z.string(),
    category: z.enum(['reviews', 'travel', 'upcoming', 'en-reviews', 'en-travel']),
    date: z.string(),
    summary: z.string(),
    featured: z.boolean().optional().default(false),
    badge: z.string().optional(),
    orderNum: z.string().optional(),
    youtube: z.string().optional(),
  }),
});

export const collections = { posts };
