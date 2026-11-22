<script setup>
import { computed, onBeforeUnmount, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'

import { light, reduced } from '../anchors.js'
import { clear, origins, placeOf } from '../back.js'
import Icon from './Icon.vue'

// «↩ Назад» (T400): after a jump within the page a pill at the bottom leads back to where the reader was (back.js) —
// the browser's history stays as it was. It goes by itself once the reader is back there or leaves the page
const route = useRoute()
const last = computed(() => origins[origins.length - 1])
watch(() => route.path, clear)

let frame = 0
// the page has to leave the place first: a pill that went at the jump's first frames would never be seen
function look() {
  frame = 0
  const o = last.value
  if (!o) return
  const d = Math.abs(scrollY - placeOf(o))
  if (d > 300) o.away = true
  else if (o.away && d < 150) origins.pop()
}
const scrolled = () => { frame ||= requestAnimationFrame(look) }
onMounted(() => addEventListener('scroll', scrolled, { passive: true }))
onBeforeUnmount(() => { removeEventListener('scroll', scrolled); cancelAnimationFrame(frame) })

function back() {
  const o = origins.pop()
  const y = placeOf(o)
  scrollTo({ top: y, behavior: Math.abs(y - scrollY) > 2 * innerHeight ? 'instant' : reduced() ? 'auto' : 'smooth' })
  if (o.el?.isConnected && o.el.getClientRects().length) light([o.el], o.el.offsetHeight < 80)  // the eye finds the place
}
</script>

<template>
  <Transition name="jb">
    <div v-if="last" class="jump-back">
      <button type="button" class="jb-go" :title="`Повернутися туди, звідки перейшли${last.label ? ` — ${last.label}` : ''}`" @click="back">
        <Icon name="back" /><span class="jb-word">Назад</span><span v-if="last.label" class="jb-where">{{ last.label }}</span>
      </button>
      <button type="button" class="jb-x" title="Сховати" @click="clear"><Icon name="x" /></button>
    </div>
  </Transition>
</template>

<!-- not scoped: the pill reads what else is on the page (`body:has(…)`), which a scoped `:global()` would turn into a rule
     for the body itself; the names are the component's own -->
<style>
/* bottom centre, over the phone's safe area; seen through a little at rest, solid under the mouse; under every panel */
.jump-back { position: fixed; z-index: 1025; left: 50%; bottom: calc(1rem + env(safe-area-inset-bottom, 0px)); transform: translateX(-50%);
             display: flex; align-items: center; max-width: calc(100vw - 7.5rem); padding: 0 .15rem 0 0;
             border: 1px solid color-mix(in srgb, var(--bs-link-color) 45%, transparent); border-radius: 2rem;
             background: color-mix(in srgb, var(--bs-body-bg) 82%, transparent); box-shadow: 0 .2rem .7rem rgb(0 0 0 / .18); backdrop-filter: blur(4px);
             color: var(--bs-link-color); font-size: .85rem; opacity: .85; transition: opacity .15s, background-color .15s, bottom .2s; }
.jump-back:hover, .jump-back:focus-within { border-color: var(--bs-link-color); background: var(--bs-body-bg); opacity: 1; }
/* the site's own bars stand in the same place (UndoBar, «Не збережено»): the pill goes over them */
body:has(.unsaved, .undo-bar) .jump-back { bottom: calc(4.25rem + env(safe-area-inset-bottom, 0px)); }
body:has(.unsaved):has(.undo-bar) .jump-back { bottom: calc(7.5rem + env(safe-area-inset-bottom, 0px)); }
/* a panel is open: the pill steps aside, as the page's floating buttons do */
body:has(.pop-panel) .jump-back { opacity: 0; pointer-events: none; }
.jb-go { display: inline-flex; align-items: center; gap: .3rem; min-width: 0; padding: .35rem .3rem .35rem .75rem; border: 0; background: none; color: inherit; font: inherit; }
.jb-word { font-weight: 600; }
.jb-where { overflow: hidden; color: var(--bs-secondary-color); text-overflow: ellipsis; white-space: nowrap; }
.jb-x { display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0; width: 1.5rem; height: 1.5rem; padding: 0; border: 0; border-radius: 50%;
        background: none; color: var(--bs-secondary-color); font-size: .7rem; }
.jb-x:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
.jb-enter-active, .jb-leave-active { transition: opacity .2s, translate .2s ease-out; }
.jb-enter-from, .jb-leave-to { opacity: 0; translate: 0 .75rem; }
@media (prefers-reduced-motion: reduce) { .jb-enter-active, .jb-leave-active { transition: none; } }
@media print { .jump-back { display: none; } }
</style>
