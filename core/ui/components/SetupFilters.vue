<script setup>
import { computed } from 'vue'

import { BRICK, isBrick, slugOf } from '../bricks.js'
import { filterText } from '../tableFilter.js'
import { useTable } from '../tableCtx.js'
import { addRow, condsOf, setAny, whereText } from '../tableWhere.js'
import BrickSave from './BrickSave.vue'
import BrickShelf from './BrickShelf.vue'
import FilterAdd from './FilterAdd.vue'
import { fresh } from './FilterCond.vue'
import FilterRow from './FilterRow.vue'

// the panel «Фільтри» (T460 §3): the conditions in rows, a line a row. «усі умови» — every row must hold, the conditions of
// a row are alternatives: (A або B) і C; «будь-яка з умов» — the other way round: (A і B) або C. «＋ умова» — a new row;
// with none the pick is open at once — unless there are ready filters over them (T474): the pick's list would lie on those.
// Under the rows the filter in one sentence and how many it leaves, under all — the filter saved as a brick
const t = useTable()
const n = computed(() => condsOf(t.where).length)
const MODES = [[false, 'усі умови', 'Лишити тих, для кого справджується кожен рядок; умови в рядку — «або»'],
               [true, 'будь-яка з умов', 'Лишити тих, для кого справджується хоч один рядок; умови в рядку — «і»']]
const word = (c) => (c.brick ? `${BRICK} ${c.brick.title}` : c.col ? `${c.col.short} ${filterText(c.col, c.spec)}`
  : isBrick(c.id) ? `${BRICK} ${slugOf(c.id)} (цеглинки нема)` : `${c.id} ${c.spec}`)
const sentence = computed(() => whereText(t.where, word))
const add = (col) => t.setWhere(addRow(t.state.where, col.id, fresh(col)))
</script>

<template>
  <div class="sf">
    <BrickShelf kind="filter" />
    <div class="btn-group btn-group-sm sf-mode" role="group" :title="n < 2 ? 'Вибір — від двох умов: усі разом чи досить будь-якої' : ''">
      <button v-for="[any, label, hint] in MODES" :key="label" type="button" class="btn btn-outline-secondary py-0" :class="{ active: t.where.any === any }"
              :aria-pressed="t.where.any === any" :disabled="n < 2" :title="hint" @click="t.setWhere(setAny(t.state.where, any))">{{ label }}</button>
    </div>
    <template v-for="(row, i) in t.where.rows" :key="`${i}:${row.map((c) => c.id).join()}`">
      <div v-if="i" class="sf-join">{{ t.where.any ? 'або' : 'і' }}</div>
      <FilterRow :row :i />
    </template>
    <FilterAdd word="умова" :start="!n && !t.ready('filter').length" class="mt-2" title="Новий рядок умов" @pick="add" />
    <div class="sf-sum">
      <template v-if="n">
        <span>{{ sentence }}</span>
        <span class="text-secondary text-nowrap">· лишилось {{ t.rows.length }} з {{ t.data?.rows.length || 0 }}</span>
        <button type="button" class="btn btn-sm btn-outline-secondary py-0 ms-auto" title="Зняти всі умови фільтра" @click="t.setWhere({ any: false, rows: [] })">Скинути все</button>
      </template>
      <span v-else class="text-secondary">Без фільтрів — видно всіх</span>
    </div>
    <BrickSave kind="filter" class="mt-2" />
  </div>
</template>

<style scoped>
.sf-mode { margin-bottom: .5rem; }
.sf-join { padding: .15rem .6rem; color: var(--bs-secondary-color); font-size: .75rem; }
.sf-sum { display: flex; flex-wrap: wrap; align-items: baseline; gap: .25rem .4rem; margin-top: .6rem; padding-top: .45rem;
          border-top: 1px solid var(--bs-border-color-translucent); font-size: .8rem; overflow-wrap: anywhere; }
</style>
