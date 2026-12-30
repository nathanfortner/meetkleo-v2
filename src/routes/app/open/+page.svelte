<script>
  import { page } from '$app/stores';
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';

  const APP_STORE_URL = 'https://apps.apple.com/app/kleo/id1535893500';

  $: id = $page.url.searchParams.get('id') || '';
  $: type = $page.url.searchParams.get('type') || 'video';
  $: locale = $page.url.searchParams.get('locale') || 'de';

  const LOCALE_NAMES = { de: 'German', it: 'Italian', es: 'Spanish', uk: 'Ukrainian' };
  $: languageName = LOCALE_NAMES[locale] || 'German';

  onMount(() => {
    if (browser) {
      setTimeout(() => {
        window.location.href = APP_STORE_URL;
      }, 2000);
    }
  });
</script>

<svelte:head>
  <title>Open in Kleo - {languageName} Lesson</title>
  <meta property="og:title" content="Learn {languageName} with Kleo" />
  <meta property="og:description" content="Practice speaking {languageName} with interactive video lessons. Try this lesson in the Kleo app!" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://www.meetkleo.com/app/open?id={id}&type={type}&locale={locale}" />
  <meta property="og:image" content="https://www.meetkleo.com/images/icons/kleo-og.png" />
</svelte:head>

<section class="min-h-screen flex flex-col items-center justify-center bg-gradient-to-b from-[#1a0533] to-[#0d001a] text-white px-4">
  <div class="max-w-md text-center">
    <img src="/images/icons/kleo-icon.png" alt="Kleo" class="w-24 h-24 mx-auto mb-6 rounded-2xl" />
    <h1 class="text-3xl font-bold mb-3">Open in Kleo</h1>
    <p class="text-lg text-purple-200 mb-2">
      {#if type === 'vocab'}
        Vocabulary lesson in {languageName}
      {:else}
        Video lesson in {languageName}
      {/if}
    </p>
    <p class="text-sm text-purple-300 mb-8">
      If the app didn't open automatically, tap the button below.
    </p>
    <a
      href={APP_STORE_URL}
      class="inline-block bg-purple-600 hover:bg-purple-500 text-white font-semibold py-3 px-8 rounded-xl text-lg transition-colors"
    >
      Get Kleo on the App Store
    </a>
    <p class="text-xs text-purple-400 mt-4">Redirecting to the App Store...</p>
  </div>
</section>
