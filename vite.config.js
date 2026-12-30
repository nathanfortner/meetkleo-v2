import { sveltekit } from '@sveltejs/kit/vite';
import preprocess from 'svelte-preprocess';
import adapter from '@sveltejs/adapter-node';
import { mdsvex } from 'mdsvex';
import { defineConfig } from 'vite';
import { fileURLToPath } from 'node:url';

const articleLayout = fileURLToPath(new URL('./src/routes/articles/post.svelte', import.meta.url));

export default defineConfig({
	plugins: [
		sveltekit({
			adapter: adapter(),
			extensions: ['.svelte', '.md'],
			preprocess: [
				// svelte-preprocess (not vitePreprocess) because the articles use <style src=...>
				preprocess({ postcss: true }),
				mdsvex({
					extensions: ['.md'],
					layout: {
						blog: articleLayout
					}
				})
			]
		})
	],
	build: {
		target: 'esnext'
	}
});
