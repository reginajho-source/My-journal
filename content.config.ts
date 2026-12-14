import { defineCollection, z } from 'astro:content';

const posts = defineCollection({
  schema: z.object({
    title: z.string(),
    date: z.string(),
    category: z.string(),
    badge: z.string().optional(),
    featured: z.boolean().optional(),
    summary: z.string().optional(),
  }),
});

export const collections = { posts };
