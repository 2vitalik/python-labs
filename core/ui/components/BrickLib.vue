<script setup>
import { computed, inject } from 'vue'
import { useRoute, useRouter } from 'vue-router'

import { KINDS } from '../bricks.js'
import { KIND, partSize, partText } from '../brickWords.js'
import { words } from '../pick.js'
import { plural } from '../plural.js'
import { norm } from '../search.js'
import { store } from '../viewStore.js'
import BrickLibBar from './BrickLibBar.vue'
import BrickLibRow from './BrickLibRow.vue'
import Icon from './Icon.vue'

// the bricks of views as a library (T474), the tab «Цеглинки» of /table/views: by kind, inside a kind by section — the ones in
// none first — in their own order; found by a word in the name, «для чого», the section or what a brick holds. The
// switches live in the URL beside the views' own
const route = useRoute()
const router = useRouter()
const lib = inject('viewsLib')
const f = computed(() => ({ q: String(route.query.bq || ''), kind: KINDS.includes(route.query.kind) ? route.query.kind : '', arch: route.query.arch === '1' }))
const set = (patch) => router.replace({ query: { ...route.query, ...patch } })
const filtering = computed(() => !!(f.value.q.trim() || f.value.kind))

const all = computed(() => [...(store.data.bricks || [])].sort((a, b) => a.order - b.order))
const archived = computed(() => all.value.filter((b) => b.archived_at).length)
function said(b) {
  const n = partSize(b.kind, b.part)
  return `${b.kind === 'cols' ? `${n} ${plural(n, 'колонка', 'колонки', 'колонок')}: ` : ''}${partText(b.kind, b.part, lib.cols, 0)}`
}
const shown = computed(() => {
  const qs = words(f.value.q)
  return all.value.filter((b) => (f.value.arch || !b.archived_at) && (!f.value.kind || b.kind === f.value.kind))
    .map((b) => ({ b, text: said(b) }))
    .filter(({ b, text }) => qs.every((w) => norm([b.title, b.about, b.section, text].join(' ')).includes(w)))
})
// a kind, its sections as their first brick stands; `names` — every section of the kind, for the field's list
const kinds = computed(() => KINDS.map((kind) => {
  const secs = new Map([['', []]])
  for (const x of shown.value.filter((x) => x.b.kind === kind)) secs.set(x.b.section || '', [...(secs.get(x.b.section || '') || []), x])
  const names = [...new Set(all.value.filter((b) => b.kind === kind && b.section).map((b) => b.section))]
  return { kind, n: [...secs.values()].flat().length, secs: [...secs].filter(([, list]) => list.length), names }
}).filter((k) => k.n))
</script>

<template>
  <div v-if="all.length" class="blib">
    <BrickLibBar :f :archived @set="set" />
    <p class="blib-how">Вміст цеглинки міняється з таблиці: відкрий вид, що її називає, «відвʼяжи», зміни й «Зберегти як цеглинку → оновити наявну».</p>
    <section v-for="k in kinds" :key="k.kind" class="blib-kind">
      <h2 class="blib-head"><Icon :name="KIND[k.kind].icon" /> {{ KIND[k.kind].many }} <span class="blib-n">{{ k.n }}</span></h2>
      <datalist :id="`blib-secs-${k.kind}`"><option v-for="s in k.names" :key="s" :value="s" /></datalist>
      <template v-for="[sec, list] in k.secs" :key="sec">
        <h3 v-if="sec" class="blib-sec">{{ sec }}</h3>
        <ul class="blib-list">
          <BrickLibRow v-for="x in list" :key="x.b.slug" :brick="x.b" :text="x.text" :list="`blib-secs-${k.kind}`" />
        </ul>
      </template>
    </section>
    <p v-if="!shown.length && filtering" class="text-secondary my-3">
      Нічого не знайдено · <a href="#" @click.prevent="set({ bq: undefined, kind: undefined })">скинути пошук</a>
    </p>
    <p v-else-if="!shown.length" class="text-secondary my-3">Усі цеглинки в архіві — увімкни «архів», щоб їх побачити.</p>
  </div>
  <p v-else class="text-secondary">
    Цеглинок ще нема — збережи частину вигляду в таблиці: «＋ Зберегти як цеглинку» в панелі колонок, фільтрів, груп чи сортування.
  </p>
</template>

<style scoped>
.blib-how { margin: 0 0 1rem; font-size: .8rem; color: var(--bs-secondary-color); }
.blib-kind + .blib-kind { margin-top: 1.4rem; }
.blib-head { display: flex; align-items: center; gap: .4rem; margin: 0 0 .15rem; font-size: 1rem; font-weight: 600; }
.blib-head > .icon { color: var(--bs-secondary-color); }
.blib-n { font-size: .8rem; font-weight: 400; color: var(--bs-secondary-color); }
.blib-sec { margin: .75rem 0 .1rem .3rem; font-size: .72rem; font-weight: 600; letter-spacing: .04em; text-transform: uppercase; color: var(--bs-secondary-color); }
.blib-list { margin: 0; padding: 0; list-style: none; }
</style>
