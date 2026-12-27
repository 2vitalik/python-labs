<script setup>
import { inject, nextTick } from 'vue'

import { flash } from '../anchors.js'
import { say } from '../viewNotice.js'
import { archiveView, copyView } from '../viewStore.js'
import Icon from './Icon.vue'
import ViewLibFlag from './ViewLibFlag.vue'
import ViewMove from './ViewMove.vue'

// the right end of a view's row in the library (T315 §8): ⭐ and 📌, then the actions — copy, into a folder, history, compare, archive —
// grey till the mouse finds them; the one switched on (history open, marked for comparing) keeps its colour
const props = defineProps({ view: { type: Object, required: true } })
const lib = inject('viewsLib')
const picked = () => lib.picks.includes(props.view.slug)

// the copy remembers where it came from, stands right under its source and lights up there
const copy = () => lib.act(async () => {
  const c = await copyView(props.view)
  await nextTick()
  flash(`view-${c.slug}`, { near: true })
})
// put away, with a line at the page's foot that brings it back (T460 §6)
const archive = () => lib.act(async () => {
  const { slug, title } = props.view
  await archiveView(slug)
  say(`«${title}» — в архіві`, 'повернути', () => archiveView(slug, false))
})
</script>

<template>
  <div class="vacts">
    <ViewLibFlag :view field="etalon" />
    <ViewLibFlag :view field="pinned" />
    <span class="vacts-gap" />
    <button type="button" class="iact" title="Дублювати" @click="copy"><Icon name="copy" /></button>
    <ViewMove :view />
    <button type="button" class="iact" :class="{ lit: lib.hist[view.slug] }" :aria-expanded="!!lib.hist[view.slug]" title="Історія версій"
            @click="lib.hist[view.slug] = !lib.hist[view.slug]"><Icon name="clock" /></button>
    <button type="button" class="iact" :class="{ lit: picked() }" :aria-pressed="picked()" title="Порівняти — відміть два види чи версії"
            @click="lib.pick(view.slug)"><Icon name="compare" /></button>
    <button type="button" class="iact" title="В архів: зникне з вкладок і звідси, повернути можна з «Архіву» внизу"
            @click="archive"><Icon name="archive" /></button>
  </div>
</template>

<style scoped>
.vacts { display: flex; flex: none; align-items: center; }
.vacts-gap { width: .5rem; }
.iact.lit { background: var(--bs-tertiary-bg); color: var(--bs-primary); }
</style>
