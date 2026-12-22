<script setup>
import { nextTick, onBeforeUnmount, ref, watch } from 'vue'

import Icon from './Icon.vue'

// a floating panel at its trigger: it opens over the page, so nothing around shifts; Esc or a click outside closes it.
// It hangs under the trigger, or over it where the window ends. A panel with long lists takes `--pop-room` for its height —
// what the window has under the trigger — and stays clear of it, so a second click there shuts it (T481). One that fits
// neither way slides up over its trigger as far as the window asks — never under the shelf at the top (T344) — with its own ✕;
// so does one that has grown past the window while open; shrunk again, it hangs under. `beside` — slid up, it steps off its trigger
// to the right as far as the window lets it: a second click there still shuts it
// <Pop v-model="open"><template #trigger="{ toggle }">…</template> panel content </Pop>
const open = defineModel({ type: Boolean, default: false })
const props = defineProps({ width: { type: String, default: '22rem' }, block: Boolean, beside: Boolean })
const root = ref()
const panel = ref()
const side = ref({})  // which way the panel hangs so that it stays inside the window
const lift = ref('')
const room = ref('')
const LEAST = 360  // px: with less under the trigger the lists keep this much, and the panel slides
const EDGES = 22  // the panel's own padding and border
const CROSS = 24  // the ✕ over a panel that lies on its trigger
const CLEAR = 60  // less of the trigger left clear is not worth a step aside

const outside = (e) => !root.value?.contains(e.target) && (open.value = false)
const esc = (e) => e.key === 'Escape' && !panel.value?.querySelector('.pop-panel') && (open.value = false)  // a panel open inside closes first
function listen(on) {
  const f = on ? 'addEventListener' : 'removeEventListener'
  document[f]('mousedown', outside)
  document[f]('keydown', esc)
}
async function fit() {
  if (!panel.value) return
  const at = root.value.getBoundingClientRect()
  const shelf = (parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--nav-h')) || 0) + 4
  const under = innerHeight - 12 - at.bottom
  room.value = `${Math.round(Math.min(Math.max(under, LEAST), innerHeight - shelf - 8) - EDGES)}px`
  side.value = {}
  lift.value = ''
  await nextTick()
  if (!panel.value) return
  const r = panel.value.getBoundingClientRect()
  const over = r.bottom - (innerHeight - 8)  // how much of it is below the window
  const up = over > 0 && at.top - r.height - 4 >= shelf
  const slid = over > 0 && !up
  side.value = { right: r.right > innerWidth - 8, up, slid }
  const aside = props.beside ? Math.min(at.right, innerWidth - 16 - r.width) + 8 - r.left : 0
  if (slid) lift.value = `${aside < CLEAR ? 0 : Math.round(aside)}px -${Math.round(Math.max(0, Math.min(over + CROSS, r.top - shelf)))}px`
  if (under < LEAST || at.top < shelf) addEventListener('scrollend', fit, { once: true })  // its owner may be bringing the trigger into sight
}
const past = () => panel.value.getBoundingClientRect().bottom > innerHeight && root.value.getBoundingClientRect().bottom < innerHeight
const grown = new ResizeObserver(() => panel.value && (side.value.slid || past()) && fit())
watch(open, async (on) => {
  listen(on)
  grown.disconnect()
  if (!on) return removeEventListener('scrollend', fit)
  await nextTick()
  await fit()
  if (panel.value) grown.observe(panel.value)
}, { immediate: true })  // a panel may be born open
onBeforeUnmount(() => { listen(false); grown.disconnect(); removeEventListener('scrollend', fit) })
</script>

<template>
  <span ref="root" class="pop" :class="{ block }">
    <slot name="trigger" :open :toggle="() => (open = !open)" />
    <div v-if="open" ref="panel" class="pop-panel shadow border rounded bg-body" :class="side" :style="{ width, translate: lift, '--pop-room': room }">
      <button type="button" class="iact pop-x" title="Закрити" @click="open = false"><Icon name="x" /></button>
      <slot :close="() => (open = false)" />
    </div>
  </span>
</template>

<style scoped>
.pop { position: relative; display: inline-block; max-width: 100%; }
.pop.block { display: block; }
.pop-panel { position: absolute; z-index: 40; top: calc(100% + .25rem); left: 0; max-width: calc(100vw - 1rem); padding: .6rem;
             font-size: .875rem; font-weight: 400; text-align: start; cursor: auto; }
.pop-panel.right { left: auto; right: 0; }
.pop-panel.up { top: auto; bottom: calc(100% + .25rem); }
.pop-x { display: none; }
.pop-panel.slid > .pop-x { display: flex; margin: -.35rem -.35rem .05rem auto; }
/* on a phone the panel is a sheet at the bottom of the screen: no room to hang it beside its trigger */
@media (max-width: 575px) {
  .pop-panel { position: fixed; inset: auto .5rem .5rem .5rem; width: auto !important; max-height: 70vh; overflow-y: auto; }
  .pop-x { display: flex; margin: -.3rem -.3rem .1rem auto; }  /* the sheet may lie over what opened it */
}
</style>
