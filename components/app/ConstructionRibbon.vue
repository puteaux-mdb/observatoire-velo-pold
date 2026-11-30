<template>
  <!--
    Bandeau « en construction » posé en travers du coin bas-droit, sur toutes les pages
    (sauf intégrations et carte des carrefours, qui est une page statique à part).
    Le cadre ne capte pas les clics : seul le bandeau est cliquable, le reste du site fonctionne.
  -->
  <div class="construction-corner" aria-label="Site en construction">
    <NuxtLink :to="config.assoLink || '/#associations'" class="construction-band">
      <span class="construction-title">🚧 Site en construction</span>
      <span class="construction-note">Données pas encore à jour</span>
      <span class="construction-cta">Adhérez pour des pistes continues et sûres →</span>
    </NuxtLink>
  </div>
</template>

<script setup lang="ts">
const { config } = useConfig();
</script>

<style scoped>
.construction-corner {
  position: fixed;
  right: 0;
  bottom: 0;
  width: 320px;
  height: 320px;
  overflow: hidden;
  pointer-events: none;
  z-index: 60;
}
.construction-band {
  pointer-events: auto;
  position: absolute;
  right: -125px;
  bottom: 96px;
  width: 520px;
  transform: rotate(-45deg);
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 10px 0 9px;
  color: #111;
  text-decoration: none;
  text-align: center;
  background: repeating-linear-gradient(-45deg, #facc15 0 18px, #fde047 18px 36px);
  border-top: 4px solid #111;
  border-bottom: 4px solid #111;
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.35);
}
.construction-band:hover,
.construction-band:focus-visible {
  background: #fde047;
  outline: none;
}
.construction-title {
  font-size: 17px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.02em;
  line-height: 1.2;
}
.construction-note {
  font-size: 12px;
  font-style: italic;
  line-height: 1.2;
}
.construction-cta {
  font-size: 13px;
  font-weight: 600;
  line-height: 1.3;
}
@media (max-width: 640px) {
  .construction-corner {
    width: 230px;
    height: 230px;
  }
  .construction-band {
    right: -85px;
    bottom: 76px;
    width: 380px;
    padding: 6px 0 5px;
  }
  .construction-title {
    font-size: 13px;
  }
  .construction-note {
    font-size: 10px;
  }
  .construction-cta {
    font-size: 10.5px;
  }
}
@media print {
  .construction-corner {
    display: none;
  }
}
</style>
