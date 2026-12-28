<script setup>
import { computed } from 'vue'

import { chainOf, heldOf } from '../labsGrade.js'

// what the grade for the labs is made of (T545): coins → the ceiling of the defense → deadlines → the number, left to right
const props = defineProps({ g: Object })
const chain = computed(() => chainOf(props.g))
const held = computed(() => heldOf(props.g))
</script>

<template>
  <div class="chain">
    <template v-for="(c, i) in chain" :key="c.name">
      <span v-if="i" class="arrow" aria-hidden="true">→</span>
      <span class="chip" :class="c.tone">
        <span class="name">{{ c.icon }} {{ c.name }}</span>
        <b>{{ c.value }}</b>
        <small>{{ c.say }}</small>
      </span>
    </template>
  </div>
  <p v-if="held" class="held">{{ held }}</p>
</template>

<style scoped>
.chain { display: flex; flex-wrap: wrap; align-items: stretch; gap: .35rem; margin-top: .7rem; }
.arrow { align-self: center; color: var(--bs-tertiary-color); }
.chip { display: flex; flex-direction: column; align-items: center; min-width: 5.5rem; max-width: 14rem; padding: .3rem .6rem .35rem; border-radius: .45rem;
        background: var(--bs-tertiary-bg); line-height: 1.2; text-align: center; }
.name { font-size: .8rem; }
.chip b { color: var(--lg-ink, inherit); font-size: 1.45rem; font-variant-numeric: tabular-nums; }
.chip small { color: var(--bs-secondary-color); font-size: .7rem; }
.plus b { color: var(--act-met); }
.minus b { color: var(--act-miss); }
.zero b { color: var(--bs-secondary-color); font-weight: 500; }
.held { margin: .35rem 0 0; color: var(--bs-secondary-color); font-size: .8rem; }
@media (max-width: 575px) {  /* two a row, in line under one another */
  .chip { flex: 0 1 calc(50% - 1.75rem); min-width: 0; padding-inline: .3rem; }
  .arrow { flex: none; width: 1rem; }
}
</style>
