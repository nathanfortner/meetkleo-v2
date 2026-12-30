<script>
	import { valueLang, contents, listOfTestimonialsData } from '#lib/utils/stores.js';
	import Seohead from '#lib/SEO/seohead.svelte';
	import Phraseplayer from '#lib/components/home/phraseplayer.svelte';
	import '@fontsource-variable/manrope/wght.css';

	let title = 'Speak German, Italian or Spanish with a real teacher';
	let metadescription =
		'Kleo is an iPhone and iPad app with real teachers on video, not on a call. Your teacher talks to you, waits for your answer, and Kleo tells you how you did.';

	const appStore = 'https://apps.apple.com/app/id1535893500';
	const badge = '/images/icons/Download_on_the_App_Store_Badge_US-UK_RGB_blk_092917.svg';
	const languages = ['German', 'Italian', 'Spanish'];

	// App Store rating as of 12/29/2026.
	const rating = { stars: '4.9', count: '710' };

	const firstLesson = { German: 'Ich bin/I am', Italian: 'Sono/I Am', Spanish: 'Soy/I am' };

	const guides = {
		German: [
			{ slug: 'pronounce-the-german-r-right', label: 'Pronounce the German R' },
			{ slug: 'o-umlaut-made-easy', label: 'Ö, the O umlaut' },
			{ slug: 'how-to-pronounce-ich-in-german', label: 'How to pronounce ich' },
			{ slug: 'how-to-use-danke-and-variations-to-say-thank-you-in-german', label: 'Danke and other ways to say thank you' }
		],
		Italian: [
			{ slug: 'italian-r-pronunciation-guide', label: 'Pronounce the Italian R' },
			{ slug: 'how-to-say-i-love-you-in-italian', label: 'Say I love you in Italian' },
			{ slug: 'italian-gli-and-gn-sounds', label: 'The GLI and GN sounds' },
			{ slug: 'italian-alphabet-pronunciation-guide', label: 'The Italian alphabet' }
		],
		Spanish: [
			{ slug: 'spanish-n-pronunciation-guide', label: 'Pronounce the Spanish Ñ' },
			{ slug: 'how-to-roll-your-r-in-spanish', label: 'Roll your R' },
			{ slug: 'how-to-say-thank-you-in-spanish', label: 'Say thank you in Spanish' },
			{ slug: 'spanish-alphabet-pronunciation-guide', label: 'The Spanish alphabet' }
		]
	};

	$: lang = languages.includes($valueLang) ? $valueLang : 'German';
	$: lessons = $contents.filter(
		(l) => l.lessonLanguage === lang && l.lessonLock === 'free' && l.lessonType === 'Deep Dive'
	);
	$: tile = ($contents.find((l) => l.lessonLanguage === lang && l.lessonTitle === firstLesson[lang]) || lessons[0] || {})
		.lessonImage;
	$: quotes = $listOfTestimonialsData.filter((q) => ['Peter', 'Shelly', 'Jessie'].includes(q.name));

	function track(name) {
		if (typeof window !== 'undefined' && window.fathom && window.fathom.trackEvent) {
			window.fathom.trackEvent(name);
		}
	}
</script>

<Seohead {title} {metadescription} />
<svelte:head>
	<link rel="canonical" href={`https://www.meetkleo.com`} />
</svelte:head>

<div class="home">
	<section class="hero">
		<div class="pitch">
			<h1>Learn to speak {lang} from a real teacher.</h1>
			<p class="lede">
				Your teacher is on video, not on a call. She talks to you, waits for your answer, and Kleo tells you
				how you did. No scheduling, no one watching, any time you have five minutes.
			</p>

			<div class="langs" role="group" aria-label="Choose a language">
				{#each languages as l}
					<button type="button" class:on={l === lang} aria-pressed={l === lang} on:click={() => valueLang.set(l)}>
						{l}
					</button>
				{/each}
			</div>

			<a class="store" href={appStore} rel="external" on:click={() => track('app store click: home hero')}>
				<img src={badge} alt="Download Kleo on the App Store" width="180" height="60.17" />
			</a>
			<p class="proof">
				Rated {rating.stars} out of 5 from {rating.count} App Store ratings. Free to download for iPhone and iPad.
			</p>
		</div>

		<div class="try">
			<Phraseplayer {lang} {tile} />
		</div>
	</section>

	<div class="sheet">
		<section class="steps" aria-labelledby="steps-h">
			<h2 id="steps-h">How a lesson goes</h2>
			<ol>
				<li>
					<h3>Your teacher speaks to you</h3>
					<p>Each lesson is a video of a native speaker in an everyday scene: a café, a dinner, meeting someone new.</p>
				</li>
				<li>
					<h3>You answer out loud</h3>
					<p>The video pauses and waits for you. There is no multiple choice to hide behind, so you speak from the first lesson.</p>
				</li>
				<li>
					<h3>You hear how you did</h3>
					<p>Kleo listens and gives you feedback on the spot. Practice as often as you like. Nobody is watching.</p>
				</li>
			</ol>
		</section>

		{#if lessons.length}
			<section class="lessons" aria-labelledby="lessons-h">
				<div class="head">
					<h2 id="lessons-h">Free {lang} lessons to start with</h2>
					<a href="/learn">See all lessons</a>
				</div>
				<ul>
					{#each lessons.slice(0, 4) as l}
						<li>
							<a href="/learn">
								<img src={l.lessonImage} alt="" loading="lazy" width="320" height="180" />
								<span class="name">{l.lessonTitle}</span>
								<span class="desc">{l.lessonDescription}</span>
							</a>
						</li>
					{/each}
				</ul>
			</section>
		{/if}

		<section class="adults" aria-labelledby="adults-h">
			<h2 id="adults-h">A language app for grown-ups</h2>
			<p>
				Kleo has no streaks to protect, no points to collect and no cartoon mascot. It has teachers, real
				conversations, and your own voice getting steadier every week.
			</p>
		</section>

		<section class="quotes" aria-labelledby="quotes-h">
			<h2 id="quotes-h">What learners and teachers say</h2>
			<div class="grid">
				{#each quotes as q}
					<figure>
						<blockquote>{q.feedback}</blockquote>
						<figcaption>
							<img src={`/images/people/${q.profile_image.replace('.jpg', '.webp')}`} alt="" width="48" height="48" loading="lazy" />
							<span><strong>{q.name}</strong>, {q.title}</span>
						</figcaption>
					</figure>
				{/each}
			</div>
		</section>

		<section class="guides" aria-labelledby="guides-h">
			<div class="head">
				<h2 id="guides-h">Free pronunciation guides</h2>
				<a href="/articles">All articles</a>
			</div>
			<div class="groups">
				{#each [lang, ...languages.filter((l) => l !== lang)] as l (l)}
					<div>
						<h3>{l}</h3>
						<ul>
							{#each guides[l] as g}
								<li><a href={`/articles/${g.slug}`}>{g.label}</a></li>
							{/each}
						</ul>
					</div>
				{/each}
			</div>
		</section>

		<section class="close" aria-labelledby="close-h">
			<h2 id="close-h">Why we built Kleo</h2>
			<p>
				We want people to connect through conversation. Kleo is a coach you can practice speaking with any time,
				without judgment, until you are ready to speak in the real world.
			</p>
			<a class="store" href={appStore} rel="external" on:click={() => track('app store click: home bottom')}>
				<img src={badge} alt="Download Kleo on the App Store" width="180" height="60.17" loading="lazy" />
			</a>
		</section>
	</div>
</div>

<style>
	.home {
		font-family: 'Manrope Variable', Manrope, Arial, sans-serif;
		-webkit-font-smoothing: antialiased;
		-moz-osx-font-smoothing: grayscale;
		--ink: #1d1238;
		--soft: #4a4063;
		--line: #e3dcf4;
		--sheet: #f8f6ff;
		--violet: #6835f8;
		--sun: #fff563;
		padding: 0 1rem 2.5rem;
	}

	h1,
	h2,
	h3 {
		letter-spacing: -0.025em;
		text-wrap: balance;
	}

	/* Hero */
	.hero {
		display: grid;
		gap: 2.5rem;
		padding: 2rem 0 3rem;
		color: #fff;
	}
	.hero h1 {
		font-size: clamp(2.5rem, 7vw, 4.5rem);
		font-weight: 800;
		line-height: 1.02;
	}
	.lede {
		text-wrap: pretty;
		margin-top: 1.25rem;
		max-width: 34rem;
		font-size: 1.25rem;
		line-height: 1.5;
		color: #f1eaff;
	}
	.langs {
		display: inline-flex;
		margin-top: 1.75rem;
		padding: 4px;
		border-radius: 999px;
		background: rgba(29, 18, 56, 0.35);
	}
	.langs button {
		padding: 0.6rem 1.15rem;
		border-radius: 999px;
		font-weight: 700;
		font-size: 1rem;
		color: #fff;
	}
	.langs button.on {
		background: #fff;
		color: var(--ink);
	}
	.langs button:focus-visible,
	.home a:focus-visible {
		outline: 3px solid var(--sun);
		outline-offset: 3px;
	}
	.store {
		display: block;
		width: fit-content;
		margin-top: 1.75rem;
		border-radius: 12px;
	}
	.store img {
		width: 180px;
		height: auto;
	}
	.proof {
		margin-top: 0.75rem;
		max-width: 26rem;
		font-size: 1rem;
		line-height: 1.45;
		color: #f1eaff;
	}

	/* Sheet */
	.sheet {
		background: var(--sheet);
		color: var(--ink);
		border-radius: 28px;
		padding: 0.5rem 1.5rem 3rem;
	}
	.sheet section {
		padding: 3rem 0;
		border-top: 1px solid var(--line);
	}
	.sheet section:first-child {
		border-top: 0;
	}
	.sheet h2 {
		font-size: clamp(1.75rem, 4vw, 2.5rem);
		font-weight: 800;
		line-height: 1.1;
	}
	.sheet p {
		color: var(--soft);
		line-height: 1.55;
	}
	.head {
		display: flex;
		flex-wrap: wrap;
		align-items: baseline;
		justify-content: space-between;
		gap: 0.5rem 1.5rem;
	}
	.head a {
		font-weight: 700;
		color: var(--violet);
		text-decoration: underline;
		text-underline-offset: 3px;
	}

	.steps ol {
		display: grid;
		gap: 2.25rem;
		margin-top: 2.25rem;
		counter-reset: step;
	}
	.steps li {
		counter-increment: step;
		position: relative;
		padding-left: 3.75rem;
	}
	.steps li::before {
		content: counter(step);
		position: absolute;
		left: 0;
		top: 0;
		font-size: 4rem;
		font-weight: 800;
		line-height: 0.85;
		letter-spacing: -0.02em;
		color: var(--violet);
	}
	.steps h3 {
		margin: 0 0 0.5rem;
		font-size: 1.375rem;
		font-weight: 800;
		line-height: 1.25;
		text-wrap: balance;
	}
	.steps p {
		max-width: 26rem;
		font-size: 1.125rem;
	}

	.lessons ul {
		display: grid;
		grid-template-columns: repeat(2, minmax(0, 1fr));
		gap: 1.5rem 1rem;
		margin-top: 1.75rem;
	}
	.lessons li a {
		display: block;
	}
	.lessons img {
		width: 100%;
		aspect-ratio: 16 / 9;
		object-fit: cover;
		border-radius: 14px;
		background: #e9e2ff;
	}
	.lessons .name {
		display: block;
		margin-top: 0.6rem;
		font-weight: 800;
		font-size: 1.0625rem;
	}
	.lessons .desc {
		display: block;
		margin-top: 0.15rem;
		font-size: 0.95rem;
		line-height: 1.4;
		color: var(--soft);
	}

	.adults p {
		margin-top: 1rem;
		max-width: 44rem;
		font-size: clamp(1.25rem, 2.6vw, 1.625rem);
		line-height: 1.4;
		color: var(--ink);
	}

	.quotes .grid {
		display: grid;
		gap: 2rem;
		margin-top: 1.75rem;
	}
	.quotes blockquote {
		font-size: 1.125rem;
		line-height: 1.5;
	}
	.quotes figcaption {
		display: flex;
		align-items: center;
		gap: 0.75rem;
		margin-top: 1rem;
		font-size: 0.95rem;
		line-height: 1.35;
		color: var(--soft);
	}
	.quotes figcaption img {
		width: 48px;
		height: 48px;
		border-radius: 50%;
		object-fit: cover;
		flex: none;
	}
	.quotes strong {
		color: var(--ink);
	}

	.guides .groups {
		margin-top: 1.5rem;
		display: grid;
		gap: 2rem;
	}
	.guides h3 {
		font-size: 1rem;
		font-weight: 600;
		color: var(--soft);
	}
	.guides ul {
		margin-top: 0.25rem;
	}
	.guides li a {
		display: block;
		padding: 0.9rem 0;
		border-bottom: 1px solid var(--line);
		font-size: 1.125rem;
		font-weight: 700;
	}
	.guides li a:hover {
		color: var(--violet);
	}

	.close p {
		margin-top: 1rem;
		max-width: 40rem;
		font-size: 1.125rem;
	}

	@media (min-width: 768px) {
		.sheet {
			padding: 1rem 3rem 3.5rem;
		}
		.steps ol {
			grid-template-columns: repeat(3, minmax(0, 1fr));
		}
		.lessons ul {
			grid-template-columns: repeat(4, minmax(0, 1fr));
		}
		.quotes .grid {
			grid-template-columns: repeat(3, minmax(0, 1fr));
		}
		.guides .groups {
			grid-template-columns: repeat(3, minmax(0, 1fr));
			column-gap: 3rem;
		}
	}
	@media (min-width: 1024px) {
		.hero {
			grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
			align-items: center;
			gap: 4rem;
			padding: 3.5rem 0 4.5rem;
		}
	}
</style>
