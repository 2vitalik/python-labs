<script setup>
import { computed, nextTick, ref, watch } from 'vue'

import { BRICK } from '../bricks.js'
import { condText, manyLabs } from '../condWords.js'
import { useTable } from '../tableCtx.js'
import { gone, shortOf, sortOf } from '../tableViews.js'
import { whereText } from '../tableWhere.js'
import Icon from './Icon.vue'
import SetupCols from './SetupCols.vue'
import SetupFilters from './SetupFilters.vue'
import SetupGroups from './SetupGroups.vue'
import SetupItem from './SetupItem.vue'
import SetupLab, { AUTO } from './SetupLab.vue'
import SetupSort from './SetupSort.vue'

// the line that says how the view is set (T315 §2.4, T460): Лаба · Колонки · Фільтри · Групи · Сортування. Each word shows
// what is set — grey while nothing is — and opens its small panel over the page; its × takes off what is set at once.
// A column's header menu opens «Колонки» too. One line on a laptop, the words cut with «…»; a narrower window wraps them whole.
// A brick the look names is said by its name (T474); a column of one lab outright, or beside another lab's — with its number (T481)
const t = useTable()
const line = ref()
// opened from far down the table (a header's menu): the line comes into sight with its panel
watch(() => t.ui.panel, (p) => p && nextTick(() => {
  const top = line.value?.getBoundingClientRect().top
  if (top < 60 || top > innerHeight * 0.6) line.value.scrollIntoView({ block: 'start', behavior: 'smooth' })
}))
const cut = (s, n) => ([...s].length > n ? `${[...s].slice(0, n - 1).join('').trimEnd()}…` : s)
const conds = computed(() => t.where.rows.flat().length)
const filterWords = computed(() => {
  const several = manyLabs(t.where.rows.flat().map((c) => c.col))
  return cut(whereText(t.where, (c) => condText(c, several)), 40)
})
// what is left of a grouping or a sort by a column that is no more: said while no level of it holds
const lost = (kind) => (t.lost[kind].length ? `${gone(sortOf(t.lost[kind][0]).id)} (не діє)` : '')
const groupWords = computed(() => t.groupCols.map((c) => shortOf(c, manyLabs(t.groupCols))).join(' › ') || lost('group'))
const sorts = computed(() => t.state.sort.map(sortOf).map((s) => ({ ...s, col: t.col(s.id) })).filter((s) => s.col))
const titleOf = (slug) => t.brick(slug)?.title || slug
const tiedCols = computed(() => t.tied.cols.map(titleOf).join(', '))
// the first line of a tooltip: the bricks that part is
const bricksLine = (slugs) => (slugs.length ? `${slugs.length > 1 ? 'Цеглинки' : 'Цеглинка'} ${slugs.map((s) => `„${titleOf(s)}“`).join(', ')}\n` : '')
const titles = computed(() => ({
  lab: t.autoLab ? AUTO : `Колонки «цієї лаби» показують лабу ${t.state.lab} — клік: інша лаба`,
  cols: bricksLine(t.tied.cols) + (t.shown.map((c) => c.title).join('\n') || 'Колонок нема'),
  filters: conds.value ? `Умов: ${conds.value}\n${whereText(t.where, (c) => condText(c, false, true))}` : 'Без фільтрів',
  groups: bricksLine([t.tied.group].filter(Boolean)) + (t.groupCols.map((c) => c.title).join(' › ') || 'Без груп'),
  sort: bricksLine([t.tied.sort].filter(Boolean)) + (sorts.value.map((s) => `${s.col.title} ${s.desc ? '↓' : '↑'}`).join('\n') || 'Як у списку: за групою й прізвищем'),
}))
</script>

<template>
  <div ref="line" class="setup">
    <SetupItem v-if="t.usesLab" name="lab" :rem="19" class="fixed" icon="flask" word="Лаба" set bare :lit="t.ui.lit === 'lab'" :title="titles.lab">
      <template #value>{{ t.state.lab }}<span v-if="t.autoLab" class="setup-auto"> · найближча</span></template>
      <SetupLab @done="t.ui.panel = ''" />
    </SetupItem>
    <SetupItem name="cols" :rem="54" :class="{ fixed: !tiedCols }" icon="cols3" word="Колонки" :set="!!t.shown.length" bare :title="titles.cols">
      <template #value>{{ t.shown.length }}<template v-if="tiedCols"> · {{ BRICK }} {{ tiedCols }}</template></template>
      <SetupCols />
    </SetupItem>
    <SetupItem name="filters" :rem="40" icon="filter" word="Фільтри" :set="!!conds" :title="titles.filters" clear="Зняти всі фільтри"
               @clear="t.setWhere({ any: false, rows: [] })">
      <template #value><span v-if="conds > 1" class="setup-n">{{ conds }}</span>{{ filterWords }}</template>
      <SetupFilters />
    </SetupItem>
    <SetupItem name="groups" :rem="28" icon="layers" word="Групи" :set="!!groupWords || !!t.tied.group" :lit="t.ui.lit === 'groups'" :title="titles.groups"
               clear="Зняти групи — усі одним списком" @clear="t.set({ group: [] })">
      <template #value><template v-if="t.tied.group">{{ BRICK }} {{ titleOf(t.tied.group) }}</template>
        <template v-else>{{ groupWords }}</template></template>
      <SetupGroups />
    </SetupItem>
    <SetupItem name="sort" :rem="28" icon="sort" word="Сортування" :set="!!sorts.length || !!t.tied.sort || !!lost('sort')" :title="titles.sort" clear="Зняти сортування" @clear="t.set({ sort: [] })">
      <template #value><template v-if="t.tied.sort">{{ BRICK }} {{ titleOf(t.tied.sort) }}</template>
        <template v-else-if="!sorts.length">{{ lost('sort') }}</template>
        <template v-else><template v-for="(s, i) in sorts" :key="s.id">{{ i ? ' · ' : '' }}{{ shortOf(s.col, manyLabs(sorts.map((x) => x.col))) }} <Icon :name="s.desc ? 'down' : 'up'" /></template></template></template>
      <SetupSort />
    </SetupItem>
  </div>
</template>

<style scoped>
.setup { display: flex; align-items: center; gap: .35rem; min-width: 0; margin-bottom: .5rem; }
/* a number says it all: those words keep their width, the long ones give theirs */
.setup > * { flex: 0 1 auto; min-width: 2.5rem; }
.setup > .fixed { flex-shrink: 0; }
.setup-auto { color: var(--bs-secondary-color); }
.setup-n { margin-right: .3rem; padding: 0 .3rem; border-radius: .6rem; background: var(--bs-tertiary-bg); color: var(--bs-secondary-color); font-size: .72rem; }
@media (max-width: 991.98px) { .setup { flex-wrap: wrap; row-gap: .3rem; } }
</style>
