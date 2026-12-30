<script>
  // Plays the same phrase recordings the articles use, so a visitor hears
  // the language before installing anything.
  export let lang = 'German';
  export let tile = '';

  const audioBase = 'https://ddseu0ssi.mo.cloudinary.net/audio/';
  const sets = {
    German: {
      path: 'en_nt_de',
      phrases: [
        { text: 'Danke schön', meaning: 'Thank you very much', pid: '89853a12-ebc8-4886-be4d-7e67730f72ef_0.mp3' },
        { text: 'Ich bin', meaning: 'I am', pid: '281ab56b-f01a-4d62-bf94-f3544149b9d2_0.mp3' },
        { text: 'Ich liebe dich', meaning: 'I love you', pid: 'ad3b285a-054f-4b40-aec4-127fb964f14a_0.mp3' }
      ]
    },
    Italian: {
      path: 'en_nt_it',
      phrases: [
        { text: 'Grazie mille', meaning: 'Thanks a lot', pid: 'af149b37-0c30-4b3c-be90-a68275f5b378_0.mp3' },
        { text: 'Prego', meaning: "You're welcome", pid: 'ff40d543-b1c8-4414-a2af-88a354fcd9c7_0.mp3' },
        { text: 'Ti amo', meaning: 'I love you', pid: 'fa8bd71e-690e-4fc3-889b-91e52efe5a71_0.mp3' }
      ]
    },
    Spanish: {
      path: 'en_nt_es',
      phrases: [
        { text: 'Muchas gracias', meaning: 'Thank you very much', pid: 'e5d2b7de-a46b-445b-bae2-e7e3f8606669_0.mp3' },
        { text: 'Gracias', meaning: 'Thank you', pid: '15a655e5-f17f-481a-9ec2-14fb9fdb8e08_0.mp3' },
        { text: 'Mil gracias', meaning: 'A thousand thanks', pid: '73145bd5-25c3-4c5f-a412-87864deacd78_0.mp3' }
      ]
    }
  };

  let index = 0;
  let audio;
  let state = 'idle'; // idle | playing | heard | failed
  let lastLang = lang;

  $: set = sets[lang] || sets.German;
  $: if (lang !== lastLang) { lastLang = lang; index = 0; state = 'idle'; }
  $: phrase = set.phrases[index];
  $: src = `${audioBase}${set.path}/phrase/${phrase.pid}`;

  function pick(i) {
    index = i;
    state = 'idle';
  }

  async function play() {
    if (!audio) return;
    try {
      audio.currentTime = 0;
      state = 'playing';
      await audio.play();
      if (typeof window !== 'undefined' && window.fathom && window.fathom.trackEvent) {
        window.fathom.trackEvent('home phrase played');
      }
    } catch (err) {
      state = 'failed';
    }
  }
</script>

<div class="player">
  {#if tile}
    <img class="tile" src={tile} alt={`A ${lang} lesson in Kleo`} width="640" height="360" />
  {/if}

  <div class="body">
    <p class="meaning">{phrase.meaning}</p>
    <p class="phrase" lang={lang === 'German' ? 'de' : lang === 'Italian' ? 'it' : 'es'}>{phrase.text}</p>

    <!-- svelte-ignore a11y-media-has-caption -->
    <audio bind:this={audio} {src} preload="none" on:ended={() => (state = 'heard')} on:error={() => (state = 'failed')}></audio>

    <button type="button" class="play" on:click={play} aria-label={`Hear "${phrase.text}"`}>
      <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M7 4.5v15l13-7.5z" fill="currentColor" /></svg>
      <span>{state === 'heard' ? 'Hear it again' : 'Hear it'}</span>
    </button>

    <p class="prompt" aria-live="polite">
      {#if state === 'playing'}
        Listen.
      {:else if state === 'heard'}
        Now say it out loud. In a Kleo lesson, your teacher waits for your answer.
      {:else if state === 'failed'}
        The recording did not load. Try another phrase.
      {:else}
        Press play, then say it back.
      {/if}
    </p>

    <div class="others" role="group" aria-label="More phrases">
      {#each set.phrases as p, i}
        <button type="button" class:current={i === index} on:click={() => pick(i)}>{p.text}</button>
      {/each}
    </div>
  </div>
</div>

<style>
  .player {
    background: #fff;
    color: #1d1238;
    border-radius: 28px;
    overflow: hidden;
    box-shadow: 0 30px 60px -30px rgba(29, 18, 56, 0.7);
  }
  .tile {
    display: block;
    width: 100%;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    background: #e9e2ff;
  }
  .body {
    padding: 1.5rem 1.5rem 1.75rem;
  }
  .meaning {
    font-size: 1rem;
    color: #5b5175;
  }
  .phrase {
    font-size: clamp(2.25rem, 6vw, 3.25rem);
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.05;
    margin: 0.15rem 0 1.25rem;
  }
  .play {
    display: inline-flex;
    align-items: center;
    gap: 0.6rem;
    background: #fff563;
    color: #1d1238;
    font-weight: 800;
    font-size: 1.125rem;
    padding: 0.85rem 1.5rem 0.85rem 1.2rem;
    border-radius: 999px;
    border: 2px solid #1d1238;
  }
  .play:hover {
    background: #ffee2e;
  }
  .play:focus-visible,
  .others button:focus-visible {
    outline: 3px solid #6835f8;
    outline-offset: 3px;
  }
  .prompt {
    margin-top: 0.9rem;
    min-height: 3rem;
    font-size: 1rem;
    line-height: 1.45;
    color: #3d3358;
  }
  .others {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-top: 0.75rem;
    padding-top: 1rem;
    border-top: 1px solid #e6e0f5;
  }
  .others button {
    font-size: 0.95rem;
    font-weight: 600;
    padding: 0.45rem 0.9rem;
    border-radius: 999px;
    color: #3d3358;
    background: #f3effe;
  }
  .others button.current {
    background: #1d1238;
    color: #fff;
  }
</style>
