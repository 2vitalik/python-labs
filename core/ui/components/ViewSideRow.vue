<script setup>
import { computed, inject, nextTick, ref, watch } from 'vue'

import { reduced } from '../anchors.js'
import { useTable } from '../tableCtx.js'
import { row } from '../viewSideDrag.js'
import { saveView, viewOf } from '../viewStore.js'
import Icon from './Icon.vue'
import ViewIcon from './ViewIcon.vue'

// one view in the side panel (T460 §6): its icon and name — the whole name and «для чого» under the mouse; a dot — a look
// waits unsaved; the pin puts it on the tabs and takes it off (the star is the library's «еталон»). The view open is marked; one just made lights up and comes
// into sight. `where` — its folder under the name (a search shows the views as one list). The row is dragged into a folder
// of the panel (T497) — the row, not its link: WebKit takes a link only after a long pull
const p = defineProps({ view: { type: Object, required: true }, where: Boolean })
const t = useTable()
const side = inject('viewSide')
const el = ref()
const here = computed(() => p.view.slug === t.slug)
const lit = computed(() => t.ui.lit === `view:${p.view.slug}`)
const tip = computed(() => [p.view.title, p.view.about].filter(Boolean).join('\n'))
function go(e) {
  if (e.metaKey || e.ctrlKey || e.shiftKey) return  // a tab of the browser of its own
  e.preventDefault()
  if (!here.value) t.open(p.view.slug)
}
// the pin answers at once; a failure puts it back and says why
async function pin() {
  const v = viewOf(p.view.slug)
  v.pinned = !v.pinned
  side.error = ''
  try {
    await saveView(v.slug, { pinned: v.pinned })
  } catch (e) {
    v.pinned = !v.pinned
    side.error = e.message
  }
}
watch(lit, async (on) => {
  if (!on) return
  await nextTick()
  el.value?.scrollIntoView({ block: 'nearest', behavior: reduced() ? 'auto' : 'smooth' })
}, { immediate: true })
</script>

<template>
  <li ref="el" class="vs-row" :class="{ on: here, flash: lit }" v-bind="row(view.slug)">
    <a :href="`?view=${view.slug}`" draggable="false" class="vs-open" :data-view="view.slug" :title="tip" :aria-current="here ? 'page' : null" @click="go">
      <ViewIcon :view class="vs-ic" />
      <span class="vs-name"><span class="vs-t">{{ view.title }}</span><small v-if="where && view.folder" class="vs-t vs-where">{{ view.folder }}</small></span>
    </a>
    <span v-if="t.waits(view)" class="vs-dot" title="Тут є незбережені зміни" />
    <button type="button" class="iact mini vs-pin" :class="{ on: view.pinned }" :aria-pressed="!!view.pinned"
            :title="view.pinned ? 'На вкладках; клік — прибрати з вкладок' : 'Поставити на вкладки'" @click="pin">
      <Icon name="pin" /></button>
  </li>
</template>

<style scoped>
.vs-row { display: flex; align-items: center; gap: .3rem; padding-right: .15rem; border-radius: .3rem; }
.vs-row:hover { background: var(--bs-tertiary-bg); }
.vs-row.on { background: color-mix(in srgb, var(--bs-primary) 10%, transparent); box-shadow: inset 2px 0 0 var(--bs-primary); }
.vs-open { display: flex; flex: 1; align-items: center; gap: .4rem; min-width: 0; padding: .18rem .3rem; color: var(--bs-body-color); text-decoration: none; }
.vs-open:focus-visible { border-radius: .3rem; outline: 2px solid var(--bs-primary); outline-offset: -2px; }  /* the cursor of the keys (T510) */
.vs-ic { flex-shrink: 0; width: 1.15rem; }
.vs-name { display: flex; flex-direction: column; min-width: 0; }
.vs-t { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.vs-row.on .vs-t:first-child { font-weight: 600; }
.vs-where { color: var(--bs-secondary-color); font-size: .72rem; }
.vs-dot { width: .45rem; height: .45rem; flex-shrink: 0; border-radius: 50%; background: var(--act-edit); }
.vs-pin { opacity: .35; }
.vs-row:hover .vs-pin, .vs-pin:focus-visible { opacity: 1; }
.vs-pin.on { color: var(--bs-primary); opacity: 1; }
</style>
