<script setup>
import { nextTick, onBeforeUnmount, ref } from 'vue'

import { where } from '../codeScan.js'

// the proofs of a part under the mouse (T401): each one's place and the line itself in monospace, in the look of the site's
// hints (`.hint-box`) — hint.js holds plain text only. It comes once the mouse stops, over the pill (under it when the
// menu is in the way), and goes as the mouse leaves, clicks or the page scrolls
defineProps({ refs: Array })
const box = ref()
const at = ref(null)
let timer

function hide() {
  clearTimeout(timer)
  at.value = null
  removeEventListener('scroll', hide, true)
}
function show(e) {
  const el = e.currentTarget
  clearTimeout(timer)
  timer = setTimeout(async () => {
    at.value = { left: '0px', top: '-999px' }  // drawn out of sight first: its size says where it goes
    addEventListener('scroll', hide, { capture: true, passive: true })
    await nextTick()
    const r = el.getBoundingClientRect(), b = box.value
    const shelf = (parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--nav-h')) || 0) + 4
    const top = r.top - b.offsetHeight - 5
    at.value = { left: `${Math.max(8, Math.min(r.left, innerWidth - b.offsetWidth - 8))}px`, top: `${top >= shelf ? top : r.bottom + 5}px` }
  }, 300)
}
onBeforeUnmount(hide)
</script>

<template>
  <span class="cpeek" @mouseenter="show" @mouseleave="hide" @mousedown="hide" @focusin="show" @focusout="hide">
    <slot />
    <Teleport v-if="at" to="body">
      <div ref="box" class="hint-box cpeek-box" role="tooltip" :style="at">
        <div v-for="(r, i) in refs" :key="i" class="cpeek-ref"><b>{{ where(r) }}</b><code>{{ r.text }}</code></div>
      </div>
    </Teleport>
  </span>
</template>

<style scoped>
.cpeek { display: inline-flex; min-width: 0; max-width: 100%; }
.cpeek-box { max-width: min(30rem, calc(100vw - 1rem)); white-space: normal; }
.cpeek-ref + .cpeek-ref { margin-top: .3rem; }
.cpeek-ref b { display: block; font-weight: 600; }
.cpeek-ref code { display: block; color: var(--bs-body-color); font-size: .74rem; white-space: pre-wrap; overflow-wrap: anywhere; }
</style>
