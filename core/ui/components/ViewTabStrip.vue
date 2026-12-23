<script setup>
import { onBeforeUnmount, onMounted, onUpdated, ref, watch } from 'vue'

// the row of the tabs when they do not fit (T460): it scrolls sideways, an edge fades where more tabs hide behind it, and
// the tab open (`.on`) is kept in sight — `at` names it, a new one is brought in
const p = defineProps({ at: { type: String, default: '' } })
const FADE = 44  // px: the tab open stands clear of the edge that fades (2.5rem)
const strip = ref()
const more = ref({ l: false, r: false })
function edges() {
  const s = strip.value
  if (!s) return
  const l = s.scrollLeft > 1
  const r = s.scrollLeft + s.clientWidth < s.scrollWidth - 1
  if (l !== more.value.l || r !== more.value.r) more.value = { l, r }  // only a change: it runs after every update, and a new object would ask for one more
}
let wide = 0  // of the tab open, as last brought in
function reveal() {
  const s = strip.value
  const el = s?.querySelector('.on')
  if (!el) return edges()
  wide = el.offsetWidth
  const clear = Math.min(FADE, Math.max(0, (s.clientWidth - el.offsetWidth) / 2))  // a phone's row: the tab in its middle
  const left = el.offsetLeft - clear
  const right = el.offsetLeft + el.offsetWidth + clear - s.clientWidth
  if (s.scrollLeft > left) s.scrollLeft = left
  else if (s.scrollLeft < right) s.scrollLeft = right
  edges()
}
let sized
onMounted(() => {
  sized = new ResizeObserver(reveal)  // the row narrows as its neighbours come (✨ asks the server first)
  sized.observe(strip.value)
  reveal()
})
// a tab put on or taken off; the open one grown by its dot of a change is brought in whole
onUpdated(() => (strip.value?.querySelector('.on')?.offsetWidth === wide ? edges() : reveal()))
onBeforeUnmount(() => sized?.disconnect())
watch(() => p.at, reveal, { flush: 'post' })

// a mouse wheel moves the tabs that do not fit; at their end the page scrolls on, as it does when its own scroll has run
// onto the strip (not cancelable) and on a pinch (ctrlKey)
function wheel(e) {
  const s = strip.value, d = e.deltaY
  const room = d > 0 ? s.scrollWidth - s.clientWidth - s.scrollLeft : s.scrollLeft
  if (!e.cancelable || e.ctrlKey || Math.abs(e.deltaX) >= Math.abs(d) || room <= 1) return  // a pixel: as in edges()
  e.preventDefault()
  s.scrollLeft += d
}
</script>

<template>
  <div ref="strip" class="tstrip" :class="{ l: more.l, r: more.r }" @scroll.passive="edges" @wheel="wheel"><slot /></div>
</template>

<style scoped>
.tstrip { position: relative; display: flex; min-width: 0; overflow: auto hidden; scrollbar-width: thin; }
.tstrip.l { mask-image: linear-gradient(to right, transparent, #000 2.5rem); }
.tstrip.r { mask-image: linear-gradient(to left, transparent, #000 2.5rem); }
.tstrip.l.r { mask-image: linear-gradient(to right, transparent, #000 2.5rem, #000 calc(100% - 2.5rem), transparent); }
</style>
