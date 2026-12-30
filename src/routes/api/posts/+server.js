import { fetchMarkdownPosts } from '#lib/utils/index.js';

export const GET = async () => {
  try {
    const allPosts = await fetchMarkdownPosts();

    const sortedPosts = allPosts.sort((a,b) => {
      return new Date(b.meta.date) - new Date(a.meta.date)
    });

    return Response.json(sortedPosts);
  }
  catch (e) {
    console.log('could not fetch the all posts', e);
  }
}