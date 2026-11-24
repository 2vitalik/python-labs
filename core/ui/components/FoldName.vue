<script setup>
import { nextTick, ref } from 'vue'

import { ALL_HOW, toAll } from '../allkey.js'
import { isFolded, toggleFold } from '../fold.js'
import Icon from './Icon.vue'

// a heading's name that folds what stands under it (T415): a chevron leads it, a click on either folds, and the reader's
// choice stays (fold.js, key `k`); ⌥-click or a long press — every heading of the kind at once (`all` names them: «категорії»).
// `off` — why nothing folds just now (a search shows everything): the chevron stays, pale, and says so under the mouse
const p = defineProps({ k: String, all: String, off: String })
const el = ref()
// folding above or around moves the page: the heading clicked keeps its place in the window
async function toggle(e) {
  const y = el.value.getBoundingClientRect().top
  toggleFold(p.k, toAll(e))
  await nextTick()
  await new Promise(requestAnimationFrame)
  if (el.value) scrollBy({ top: el.value.getBoundingClientRect().top - y, behavior: 'instant' })
}
</script>

<template>
  <button ref="el" type="button" class="fold-name" :class="{ 'every every-start': !off }" :disabled="!!off" :aria-expanded="!!off || !isFolded(k)"
          :title="off || `${isFolded(k) ? 'Розгорнути' : 'Згорнути'} · ${ALL_HOW} — усі ${all}`"
          :data-all="off ? null : `${isFolded(k) ? 'розгорнути' : 'згорнути'} всі ${all}`" @click="toggle">
    <Icon :name="!off && isFolded(k) ? 'right' : 'down'" class="chev" /><slot />
  </button>
</template>

<style scoped>
.fold-name { padding: 0; border: 0; background: none; color: inherit; font: inherit; text-align: start; }
.fold-name:disabled { pointer-events: auto; cursor: default; }  /* the tip still shows */
.chev { margin-right: .3rem; font-size: .85em; opacity: .55; }
.fold-name:hover:not(:disabled) .chev { opacity: 1; }
.fold-name:disabled .chev { opacity: .25; }
</style>
