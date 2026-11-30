<template>
  <section id="associations" class="bg-white py-12 scroll-mt-24">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex flex-col items-center text-center">
        <img :src="assetUrl(config.assoLogoUrl)" :alt="`logo ${config.assoName}`" class="h-28 w-auto" />
        <h2 class="mt-4 text-3xl leading-tight font-extrabold tracking-tight text-gray-900 sm:text-4xl text-balance">
          Les pistes cyclables, c'est vous qui les faites. En adhérant.
        </h2>
        <p class="mt-4 max-w-2xl text-lg text-gray-700">
          Des pistes cyclables <strong>continues et sécurisées</strong> ne tombent pas du ciel&nbsp;: elles
          s'obtiennent, rue par rue, face aux élus. Et un élu écoute une association qui compte des centaines
          d'adhérents. <strong>Chaque adhésion pèse.</strong>
        </p>
        <div ref="counterEl" class="mt-8 w-full max-w-xl rounded-2xl bg-lvv-blue-600 px-6 py-6 text-white shadow-lg">
          <p class="text-sm font-semibold uppercase tracking-wide text-yellow-300">Grâce à vous et à vos adhésions</p>
          <p
            class="counter-value mt-1 font-extrabold tabular-nums leading-none"
            :class="{ 'counter-flash': done }"
            aria-live="polite"
          >
            {{ display }}
          </p>
          <p class="mt-2 text-base text-indigo-100">de pistes cyclables aménagées</p>
        </div>
        <p class="mt-6 max-w-2xl text-lg font-semibold text-lvv-blue-600">
          👇 Choisissez l'association de votre ville et adhérez.
        </p>
        <p class="mt-3 max-w-2xl text-sm text-gray-500">
          Cet observatoire est tenu bénévolement par les associations vélo du {{ config.assoName }}.
        </p>
      </div>
      <ul class="mt-10 grid grid-cols-2 gap-6 sm:grid-cols-3 lg:grid-cols-4">
        <li v-for="asso in config.associations" :key="asso.name" class="flex flex-col items-center text-center">
          <component
            :is="asso.link ? 'a' : 'div'"
            :href="asso.link || undefined"
            :target="asso.link ? '_blank' : undefined"
            class="relative flex h-32 w-32 items-center justify-center"
          >
            <img
              :src="assetUrl(asso.logo)"
              :alt="`logo ${asso.name}`"
              class="max-h-32 max-w-32 object-contain"
              :class="{ 'opacity-50': 'enCreation' in asso && asso.enCreation }"
            />
            <template v-if="'enCreation' in asso && asso.enCreation">
              <img
                :src="assetUrl('/associations/plots-chantier.png')"
                alt=""
                class="absolute -bottom-1 -right-3 w-20 drop-shadow"
              />
              <span
                class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 -rotate-12 rounded bg-yellow-400 px-2 py-0.5 text-xs font-bold uppercase tracking-wide text-gray-900 shadow"
              >
                En création
              </span>
            </template>
          </component>
          <p class="mt-2 text-sm font-semibold text-gray-900">{{ asso.name }}</p>
          <p class="text-xs text-gray-500">{{ asso.communes.join(', ') }}</p>
        </li>
      </ul>
    </div>
  </section>
</template>

<script setup lang="ts">
const { config } = useConfig();
const assetUrl = useAssetUrl();

// Compteur « grâce à vous » : défile de 0 m jusqu'au total, puis clignote.
// Mettre à jour ce total quand de nouveaux aménagements sont obtenus.
const TOTAL_METRES = 6300;
const DUREE_MS = 2600;

const counterEl = ref<HTMLElement | null>(null);
const metres = ref(0);
const done = ref(false);

const fmt = (n: number, d: number) => n.toLocaleString('fr-FR', { minimumFractionDigits: d, maximumFractionDigits: d });
const display = computed(() => (metres.value < 1000 ? `${fmt(Math.round(metres.value), 0)} m` : `${fmt(metres.value / 1000, 1)} km`));

function run() {
  const reduce = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
  if (reduce) {
    metres.value = TOTAL_METRES;
    done.value = true;
    return;
  }
  done.value = false;
  const start = performance.now();
  const step = (now: number) => {
    const t = Math.min(1, (now - start) / DUREE_MS);
    // départ lent (on voit défiler les mètres), puis accélération vers les kilomètres
    const eased = t < 1 ? t * t * t * (t * (6 * t - 15) + 10) : 1;
    metres.value = TOTAL_METRES * eased;
    if (t < 1) requestAnimationFrame(step);
    else done.value = true;
  };
  requestAnimationFrame(step);
}

let observer: IntersectionObserver | null = null;
onMounted(() => {
  if (!counterEl.value || !('IntersectionObserver' in window)) {
    metres.value = TOTAL_METRES;
    done.value = true;
    return;
  }
  observer = new IntersectionObserver(
    (entries) => {
      if (entries.some((e) => e.isIntersecting)) {
        run();
        observer?.disconnect();
      }
    },
    { threshold: 0.6 },
  );
  observer.observe(counterEl.value);
});
onBeforeUnmount(() => observer?.disconnect());
</script>

<style scoped>
.counter-value {
  font-size: clamp(3rem, 12vw, 4.5rem);
}
.counter-flash {
  animation: counter-flash 0.45s ease-in-out 3;
}
@keyframes counter-flash {
  0%,
  100% {
    color: #fff;
    transform: scale(1);
  }
  50% {
    color: #fde047;
    transform: scale(1.08);
  }
}
@media (prefers-reduced-motion: reduce) {
  .counter-flash {
    animation: none;
  }
}
</style>
