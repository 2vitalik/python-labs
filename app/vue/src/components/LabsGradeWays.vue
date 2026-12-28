<script setup>
import { computed } from 'vue'

import { waysOf } from '../labsGrade.js'

// what the student may still hand in and the grade it gives (T545): a plate each, as tall as its neighbour
const props = defineProps({ ways: Array, held: null })  // held — a defense has come since the count
const plates = computed(() => waysOf(props.ways))
</script>

<template>
  <div class="cap">Якщо доздаси</div>
  <div class="ways">
    <div v-for="w in plates" :key="w.say" class="way" :class="w.tone">
      <span>{{ w.icon }} {{ w.say }}</span>
      <span class="to"><small>→ {{ w.upto }}</small> <b>{{ w.grade }}</b></span>
    </div>
  </div>
  <p v-if="held" class="held">Захист уже є — викладач ще перерахує оцінку</p>
</template>

<style scoped>
.cap { margin-top: .75rem; font-size: .95rem; font-weight: 700; }
.ways { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: .3rem; }
.way { display: flex; flex: 1 1 14rem; flex-direction: column; align-items: center; justify-content: space-between; max-width: 22rem; padding: .45rem .7rem .5rem;
       border: 2px solid color-mix(in srgb, var(--lg) 55%, var(--bs-body-bg)); border-radius: .45rem; font-size: .9rem; line-height: 1.2; text-align: center; }
.to { white-space: nowrap; }
.to small { color: var(--bs-secondary-color); font-size: .95rem; }
.to b { color: var(--lg-ink); font-size: 2rem; font-variant-numeric: tabular-nums; }
.held { margin: .4rem 0 0; font-size: .85rem; }
@media (max-width: 575px) {
  .way { flex: 1 1 100%; flex-direction: row; align-items: center; max-width: none; text-align: start; }
}
</style>
