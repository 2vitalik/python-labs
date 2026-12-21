<script setup>
import { computed } from 'vue'

import { useTable } from '../tableCtx.js'
import { addAlt } from '../tableWhere.js'
import FilterAdd from './FilterAdd.vue'
import FilterBrick from './FilterBrick.vue'
import FilterCond, { fresh } from './FilterCond.vue'

// a row of «Фільтри»: its conditions side by side, wrapping inside the panel, joined by «або» — by «і» where any row is
// enough; «＋ або» at its end puts one more alternative into it. A condition that names a brick is drawn as one (T474)
const props = defineProps({ row: { type: Array, required: true }, i: { type: Number, required: true } })
const t = useTable()
const join = computed(() => (t.where.any ? 'і' : 'або'))
const alt = (col) => t.setWhere(addAlt(t.state.where, props.i, col.id, fresh(col)))
</script>

<template>
  <div class="frow">
    <template v-for="(c, j) in row" :key="`${j}:${c.id}`">
      <span v-if="j" class="frow-join">{{ join }}</span>
      <FilterBrick v-if="c.brick" :c :i :j />
      <FilterCond v-else :c :i :j />
    </template>
    <FilterAdd :word="join" small :title="t.where.any ? 'Ще умова в цей рядок: мусять справдитись усі разом' : 'Ще умова в цей рядок: досить будь-якої з них'" @pick="alt" />
  </div>
</template>

<style scoped>
.frow { display: flex; flex-wrap: wrap; align-items: flex-start; gap: .35rem .5rem; padding: .4rem .5rem; border: 1px solid var(--bs-border-color-translucent);
        border-radius: .4rem; }
.frow-join { padding-top: .1rem; color: var(--bs-secondary-color); font-size: .75rem; }
</style>
