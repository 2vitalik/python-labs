<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'

import { plural } from '../plural.js'
import { useTable } from '../tableCtx.js'
import ViewStepCard from './ViewStepCard.vue'

// the steps of the view as chips, the latest on the right (T460 §5): the one on screen marked, the roads not taken pale; a
// click goes back to it. The strip scrolls in itself and keeps the current chip in sight. Under the mouse a chip shows its
// card; the card lingers a moment, so the mouse can get onto it. `keep` — «зберегти цей вигляд» asked on a step's card
const emit = defineEmits(['keep'])
const t = useTable()
const LONG = 28
const strip = ref()
const hover = ref(null)  // { s, box } — the step under the mouse and where its chip stands
let timer = 0
const steps = computed(() => [...t.trail.steps].sort((a, b) => a.n - b.n))
const quiet = computed(() => (t.peek ? 'Поки на екрані стара версія, кроки не пишуться'
  : steps.value.length ? '' : 'Кроки зʼявляться після першої зміни — нічого не губиться'))
const words = (s) => s.text || (s.kind === 'start' ? 'початок' : 'зміна')
const cut = (text) => (text.length > LONG ? `${text.slice(0, LONG - 1)}…` : text)
const show = (s, e) => { clearTimeout(timer); hover.value = { s, box: e.currentTarget.getBoundingClientRect() } }
const hide = () => { clearTimeout(timer); timer = setTimeout(() => (hover.value = null), 250) }
const hold = () => clearTimeout(timer)
const away = () => (hover.value = null)  // at once: a step taken, or a scroll — the card would hang off its chip
onMounted(() => addEventListener('scroll', away, true))
onBeforeUnmount(() => { clearTimeout(timer); removeEventListener('scroll', away, true) })

// only the strip scrolls: scrollIntoView would move the page too
watch(() => [t.trail.cur, steps.value.length], async () => {
  await nextTick()
  const el = strip.value
  if (!el) return
  const chip = el.querySelector(`[data-n="${t.trail.cur}"]`)
  if (!chip) return el.scrollTo({ left: el.scrollWidth })  // no step is the look yet: the latest in sight
  const left = chip.offsetLeft - 16
  const right = chip.offsetLeft + chip.offsetWidth + 16 - el.clientWidth
  if (left < el.scrollLeft) el.scrollTo({ left, behavior: 'smooth' })
  else if (right > el.scrollLeft) el.scrollTo({ left: right, behavior: 'smooth' })
}, { immediate: true })

const go = (n) => { away(); t.trail.go(n) }
const keep = (n) => { away(); emit('keep', n) }
</script>

<template>
  <div ref="strip" class="vsteps">
    <span v-if="t.trail.more" class="hint" :title="`Ще ${t.trail.more} ${plural(t.trail.more, 'давніший крок', 'давніші кроки', 'давніших кроків')} — тут не показано`">…ще {{ t.trail.more }}</span>
    <span v-if="quiet" class="hint alone" :title="quiet">{{ quiet }}</span>
    <button v-for="s in steps" :key="s.n" type="button" class="chip" :data-n="s.n" :aria-label="`Крок ${s.n}: ${words(s)}`"
            :aria-current="s.n === t.trail.cur ? 'step' : null" :class="{ cur: s.n === t.trail.cur, off: !t.trail.path.has(s.n) }"
            @click="go(s.n)" @mouseenter="show(s, $event)" @mouseleave="hide">
      <b>{{ s.n }}</b> {{ cut(words(s)) }}
    </button>
  </div>
  <Teleport to="body">
    <ViewStepCard v-if="hover" :s="hover.s" :box="hover.box" @mouseenter="hold" @mouseleave="hide" @go="go(hover.s.n)" @keep="keep(hover.s.n)" />
  </Teleport>
</template>

<style scoped>
.vsteps { position: relative; flex: 1 1 14rem; display: flex; align-items: center; gap: .25rem; height: 2.2rem; min-width: 11rem; overflow-x: auto; overflow-y: hidden;
          scrollbar-width: thin; white-space: nowrap; }
.hint { flex-shrink: 0; font-size: .8rem; color: var(--bs-secondary-color); }
.hint.alone { flex-shrink: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; }
.chip { flex-shrink: 0; padding: .1rem .45rem; border: 1px solid var(--bs-border-color); border-radius: 1rem; background: none; font-size: .78rem;
        line-height: 1.35; color: var(--bs-secondary-color); }
.chip b { font-weight: 600; font-variant-numeric: tabular-nums; }
.chip:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
.chip.cur { border-color: var(--bs-secondary-color); background: var(--bs-secondary-bg); color: var(--bs-body-color); }
.chip.off { opacity: .5; }
/* the side panel open on a small laptop: the steps give their room before the buttons do */
@media (max-width: 1099px) { .vsteps { flex-shrink: 20; min-width: 6rem; } }
@media (max-width: 575px) { .vsteps { min-width: 0; } }
</style>
