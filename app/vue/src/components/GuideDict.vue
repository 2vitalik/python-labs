<script setup>
import { computed, ref } from 'vue'

import { search, words } from '@core/pick.js'
import { wordItems } from '../items.js'
import GuideWord from './GuideWord.vue'

// the whole dictionary on the rules page (T419): КОЛИ / ЯКЩО / ТО by groups, a search with the synonyms, «основні / усі»;
// words put off are not here (the teacher's list below)
const SLOTS = [['triggers', 'КОЛИ', 'when'], ['conditions', 'ЯКЩО', 'if'], ['effects', 'ТО', 'then']]
const q = ref('')
const all = ref(false)
const qs = computed(() => words(q.value))
function groups(dic) {
  let rows = wordItems(dic).filter((it) => !it.off)
  if (!qs.value.length && !all.value && rows.some((it) => it.core)) rows = rows.filter((it) => it.core)
  if (qs.value.length) return [{ title: '', items: search(rows.map((it) => ({ ...it, desc: [it.hint, it.eg, it.shape].filter(Boolean).join(' · ') })), qs.value) }]
  const out = []
  for (const it of rows) (out.find((g) => g.title === it.group) || out[out.push({ title: it.group, items: [] }) - 1]).items.push(it)
  return out
}
const view = computed(() => SLOTS.map(([dic, kw, cls]) => ({ dic, kw, cls, groups: groups(dic) })))
</script>

<template>
  <div class="dtop">
    <input v-model="q" class="form-control form-control-sm" placeholder="пошук: стіна, смерть, монета…" aria-label="пошук слова">
    <div class="btn-group btn-group-sm" role="group">
      <button type="button" class="btn" :class="all ? 'btn-outline-secondary' : 'btn-secondary'" @click="all = false">основні</button>
      <button type="button" class="btn" :class="all ? 'btn-secondary' : 'btn-outline-secondary'" @click="all = true">усі</button>
    </div>
  </div>
  <section v-for="s in view" :key="s.dic" class="slot">
    <h3 class="h6 kwh" :class="s.cls">{{ s.kw }}</h3>
    <div v-if="!s.groups[0]?.items.length" class="small text-secondary">нічого не знайшлось</div>
    <template v-for="g in s.groups" :key="g.title">
      <div v-if="g.title" class="grp">{{ g.title }}</div>
      <div class="cols"><GuideWord v-for="it in g.items" :key="it.key" :it :dic="s.dic" :qs /></div>
    </template>
  </section>
</template>

<style scoped>
.dtop { position: sticky; top: var(--nav-h, 0); z-index: 2; display: flex; gap: .6rem; padding: .4rem 0; background: var(--bs-body-bg); }
.slot { margin-top: .8rem; }
.kwh { margin: 0 0 .2rem; font-weight: 700; letter-spacing: .05em; }
.kwh.when { color: var(--kw-when); } .kwh.if { color: var(--kw-if); } .kwh.then { color: var(--kw-then); }
.grp { margin-top: .5rem; font-size: .68rem; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; color: var(--bs-secondary-color); }
.cols { display: grid; grid-template-columns: repeat(auto-fill, minmax(19rem, 1fr)); column-gap: 1.2rem; }
@media (max-width: 575px) { .cols { grid-template-columns: 1fr; } }
</style>
