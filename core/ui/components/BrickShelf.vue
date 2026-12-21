<script setup>
import { computed, ref } from 'vue'

import { BRICK } from '../bricks.js'
import { words } from '../pick.js'
import { norm } from '../search.js'
import { useTable } from '../tableCtx.js'
import BrickShelfRow from './BrickShelfRow.vue'

// «Готові» at the top of a panel of the setup line (T474): the ready bricks of its kind, a line each, by section — a click
// ties one into the look. A search comes when there are many, the whole library is a link away; the list scrolls inside, so
// the editor under it stays in sight. `narrow` — a column too narrow for what a brick is for beside its name
const props = defineProps({ kind: { type: String, required: true }, narrow: Boolean })
const t = useTable()
const q = ref('')
const ready = computed(() => t.ready(props.kind))
const qs = computed(() => words(q.value))
const hits = computed(() => ready.value.filter((b) => qs.value.every((w) => norm(`${b.title} ${b.about || ''} ${b.section || ''}`).includes(w))))
// those of no section first, then each section in the library's order
const sections = computed(() => {
  const by = new Map([['', []]])
  for (const b of hits.value) by.set(b.section || '', [...(by.get(b.section || '') || []), b])
  return [...by].filter(([, list]) => list.length)
})
// the brick that holds just what the look has here, while the look does not name it
const twin = computed(() => {
  const b = t.twin(props.kind)
  return b && !t.isTied(b) ? b.slug : ''
})
</script>

<template>
  <div class="bshelf">
    <div class="group-cap bshelf-head">
      <span aria-hidden="true">{{ BRICK }}</span> Готові
      <input v-if="ready.length >= 8" v-model="q" type="search" class="form-control form-control-sm bshelf-q" placeholder="знайти" aria-label="Знайти серед готових">
      <RouterLink class="bshelf-all" :to="{ path: '/table/views', query: { tab: 'bricks', kind } }">усі цеглинки</RouterLink>
    </div>
    <div v-if="!ready.length" class="bshelf-none">Готових ще нема — налаштуй нижче й збережи як цеглинку</div>
    <div v-else class="bshelf-list">
      <template v-for="[s, list] in sections" :key="s">
        <div v-if="s && sections.length > 1" class="bshelf-sec">{{ s }}</div>
        <BrickShelfRow v-for="b in list" :key="b.slug" :b :same="b.slug === twin" :narrow :qs />
      </template>
      <div v-if="!hits.length" class="bshelf-none">Нічого не знайшлось</div>
    </div>
  </div>
</template>

<style scoped>
.bshelf { margin-bottom: .5rem; padding-bottom: .4rem; border-bottom: 1px solid var(--bs-border-color-translucent); }
.bshelf-q { flex: 1 1 6rem; min-width: 0; height: 1.35rem; min-height: 0; padding: 0 .4rem; font-size: .75rem; font-weight: 400; letter-spacing: 0;
            text-transform: none; }
.bshelf-all { flex-shrink: 0; margin-left: auto; color: var(--bs-secondary-color); font-size: .72rem; font-weight: 400; letter-spacing: 0; text-transform: none;
              text-decoration: underline dotted; text-underline-offset: .2em; white-space: nowrap; }
.bshelf-all:hover { color: var(--bs-body-color); }
.bshelf-list { max-height: 15rem; margin-top: .15rem; overflow-y: auto; }
.bshelf-sec { margin: .3rem 0 0 .3rem; color: var(--bs-secondary-color); font-size: .74rem; font-variant-caps: all-small-caps; letter-spacing: .04em; }
.bshelf-none { padding: .1rem .3rem; color: var(--bs-secondary-color); font-size: .76rem; }
</style>
