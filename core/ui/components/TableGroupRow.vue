<script setup>
import { computed } from 'vue'

import { facetText, facets } from '../table.js'
import { useTable } from '../tableCtx.js'
import { NAME } from '../tableViews.js'
import IconChevron from './IconChevron.vue'
import TableSums from './TableSums.vue'

// a group's head in the grid (T315 §4): the fold, the group's name and size, indented by its level, and under each column what
// it adds up to in this group — «✅18», «✅12 🕒3», «Σ40»; only read, the line of totals under the headers is the one that filters.
// The head stands in the column «Студент» — over the names, stuck with them — so the columns to its left keep their sums;
// with «Студент» hidden it takes the first column (T460 §2, T469) and says that one's sum under its name
const props = defineProps({ g: { type: Object, required: true }, level: { type: Number, default: 0 }, folded: Boolean })
const emit = defineEmits(['fold'])
const t = useTable()
const at = computed(() => Math.max(0, t.shown.findIndex((c) => c.key === NAME)))
const sums = computed(() => Object.fromEntries(t.shown.map((c) => [c.key, c.key === NAME ? [] : facets(c, props.g.rows)])))
const said = (c) => (sums.value[c.key].length ? `${c.title}: ${sums.value[c.key].map(facetText).join(' · ')}` : null)
</script>

<template>
  <tr class="grp" role="button" @click="emit('fold')">
    <template v-for="(c, i) in t.shown" :key="c.key">
      <th v-if="i === at" :class="{ name: c.key === NAME, stuck: t.state.stick }" :style="{ paddingLeft: `${0.3 + level * 1.1}rem` }" :title="`${g.col.title}: ${g.text}`">
        <IconChevron :dir="folded ? 'right' : 'down'" :size="12" class="text-secondary" /> {{ g.text }} <span class="count">{{ g.rows.length }}</span>
        <TableSums class="justify-content-start" :list="sums[c.key]" :title="said(c)" />
      </th>
      <td v-else class="sum" :class="{ quiet: t.quiet(c) }" :title="said(c)"><TableSums :list="sums[c.key]" /></td>
    </template>
  </tr>
</template>

<style scoped>
.grp { --bs-table-bg: var(--bs-tertiary-bg); }
.count { font-weight: 400; opacity: .55; font-size: .85em; }
.sum { padding-inline: .1rem; }
</style>
