<script setup>
import { inject } from 'vue'

import { ALL, LEGEND, PANE_LEGEND } from '../viewSideKeymap.js'
import Icon from './Icon.vue'

// the foot of the side panel: an error of what was done there, and the keys (T510 §4, T514) — how to come in, once inside
// what they do, all of them under the mouse. It does not scroll away with the tree, nor goes under the window's edge while
// the page stands at its top
const side = inject('viewSide')
</script>

<template>
  <div class="vside-foot">
    <div v-if="side.error" class="text-danger" role="alert">{{ side.error }}</div>
    <p class="vside-keys" :title="side.pane ? null : ALL">
      <span class="idle"><Icon name="keys" /> V — з клавіатури</span><span class="all">{{ side.pane ? PANE_LEGEND : LEGEND }}</span></p>
  </div>
</template>

<style scoped>
.vside-foot { position: sticky; bottom: 0; flex-shrink: 0; margin-top: auto; padding: .25rem .5rem .25rem .2rem; background: var(--bs-body-bg); }
/* both lines in one place, as tall as the longer one: a foot that grows as the mouse goes down takes the click of the row over it */
.vside-keys { display: grid; margin: 0; color: var(--bs-secondary-color); font-size: .72rem; }
.vside-keys > span { grid-area: 1 / 1; }
.vside:focus-within .idle, .vside:not(:focus-within) .all { visibility: hidden; }
@media (hover: none) { .vside-keys { display: none; } }  /* a phone has no keys */
</style>
