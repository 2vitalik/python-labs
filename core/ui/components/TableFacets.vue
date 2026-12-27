<script setup>
import { computed, ref } from 'vue'

import { facets, hasValue, picks, yes } from '../table.js'
import { useTable } from '../tableCtx.js'
import { MOST, few } from '../tableFew.js'
import { flipSee, see } from '../tableSee.js'
import { NAME } from '../tableViews.js'
import IconChevron from './IconChevron.vue'

// the line of totals under the headers (T315 §5) — the quick filter too. «✅ 84»: a click keeps those 84, again — those
// without (struck, with their count), again — all; an answer's «🕒3»: a click adds it to the answers kept or takes it off.
// Counted over the search and the other columns' filters (t.pool), so a column's own filter leaves its chips in place.
// A sum and a count of filled cells are only read. Two signs stand in a line while the table has the room for it, else one
// under another: the chips widen a column no further. The arrow by the count of students folds the line (T510 §5)
const t = useTable()
const open = computed(() => see.sums || !t.named)  // with «Студент» hidden there is no arrow to unfold it by
const answers = (spec) => (spec && spec !== '+' ? spec.split(',') : [])

function chipsOf(c) {
  const rows = t.pool(c.id)
  const spec = t.state.filters[c.id] || ''
  const list = facets(c, rows)
  if (yes(c)) {
    const f = list[0]
    if (spec === '0') return [{ ...f, n: rows.length - f.n, on: true, not: true, title: `${c.title}: ні — ще клік знімає фільтр` }]
    return [{ ...f, on: spec === '1', title: `${c.title}: так — клік лишає цих, ще клік — тих, у кого нема` }]
  }
  if (!picks(c)) return list.map((f) => ({ ...f, title: f.text ? `${c.title}: сума` : `${c.title}: заповнено` }))
  const on = answers(spec)
  const gone = on.filter((id) => !list.some((f) => f.id === id))  // kept by the filter, yet none left by the others
    .map((id) => (id === '-' ? { id, text: 'порожньо', n: rows.filter((r) => !hasValue(c.get(r))).length } : { id, text: c.options?.[id]?.emoji || id, n: 0 }))
  return [...list, ...gone].map((f) => ({ ...f, on: on.includes(f.id), title: `${f.title || f.text}: ${f.n} — клік лишає цих` }))
}
const cols = computed(() => t.shown.filter((c) => c.key !== NAME))  // under «Студент» stands how many are left, not chips
const chips = computed(() => Object.fromEntries(cols.value.map((c) => [c.key, chipsOf(c)])))
const all = ref(new Set())  // the columns whose «+N» was clicked: every answer laid out
const laid = computed(() => Object.fromEntries(cols.value.map((c) => [c.key, all.value.has(c.key) ? chips.value[c.key] : few(chips.value[c.key])])))
const more = (c) => (all.value.has(c.key) ? all.value.delete(c.key) : all.value.add(c.key))
// a line holds two signs or one word; no break after the last — «+N» stands by it
const cut = (list, i) => i < list.length - 1 && (list[i].word || list[i + 1].word || i % 2 === 1)
function flip(c, f) {
  const spec = t.state.filters[c.id] || ''
  if (yes(c)) return t.setFilter(c.id, spec === '' ? '1' : spec === '1' ? '0' : '')
  const on = answers(spec)
  t.setFilter(c.id, (on.includes(f.id) ? on.filter((x) => x !== f.id) : [...on, f.id]).join())
}
</script>

<template>
  <tr class="facets">
    <template v-for="c in t.shown" :key="c.key">
      <th v-if="c.key === NAME" class="name fw-normal" :class="{ stuck: t.state.stick }" title="Скільки студентів лишили пошук і фільтр">
        <button type="button" class="fold" :title="open ? 'Згорнути підсумки' : 'Підсумки колонок: скільки чого, клік по значку — фільтр'"
                :aria-expanded="open" aria-label="Підсумки колонок" @click="flipSee('sums')"><IconChevron :dir="open ? 'down' : 'right'" :size="10" /></button>
        {{ t.rows.length }}<template v-if="t.rows.length !== t.data.rows.length"> з {{ t.data.rows.length }}</template></th>
      <td v-else :class="{ quiet: t.quiet(c), on: t.state.filters[c.id] }">
        <div v-if="open" class="flow">
          <template v-for="(f, i) in laid[c.key]" :key="f.id">
            <button v-if="f.id" type="button" class="chip" :class="{ on: f.on, not: f.not, word: f.word }" :title="f.title" @click="flip(c, f)"><span class="e">{{ f.text }}</span><span class="n">{{ f.n }}</span></button>
            <span v-else class="sum" :title="f.title"><span v-if="f.text" class="e">{{ f.text }}</span><span class="n">{{ f.n }}</span></span>
            <br v-if="cut(laid[c.key], i)">
          </template>
          <button v-if="chips[c.key].length > MOST" type="button" class="more" :title="all.has(c.key) ? 'Лишити найбільші' : 'Показати всі варіанти'" @click="more(c)">
            {{ all.has(c.key) ? 'менше' : `+${chips[c.key].length - laid[c.key].length}` }}</button>
        </div>
      </td>
    </template>
  </tr>
</template>

<style scoped>
thead tr.facets > * { padding: .15rem .1rem .2rem; font-size: .75rem; color: var(--bs-secondary-color); text-align: center; vertical-align: top; }
.facets > .name { padding-inline: .25rem; text-align: start; font-variant-numeric: tabular-nums; }
.facets > .on { --bs-table-bg: color-mix(in srgb, var(--bs-warning-bg-subtle) 55%, var(--bs-body-bg)); }
.fold { padding: 0 .1rem; border: 0; border-radius: .25rem; background: none; color: inherit; line-height: 1; }
.fold:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
/* unlike the flow of a group's row (TableGrid.vue) this one may ask its column for the width of two signs: the browser gives
   it while the table fits and takes it back first when it does not — four signs one under another cost a row of students */
thead tr.facets .flow { display: block; width: auto; min-width: 0; white-space: normal; }
.chip, .sum, .more { display: inline-block; margin-inline: .025rem; vertical-align: top; white-space: nowrap; }
.chip { padding: 0 .15rem; border: 1px solid transparent; border-radius: .35rem; background: none; color: var(--bs-body-color); line-height: 1.2; }
.chip:hover { background: var(--bs-tertiary-bg); border-color: var(--bs-border-color); }
.chip.on { background: var(--bs-warning-bg-subtle); border-color: var(--bs-warning-border-subtle); }
.more { padding: 0 .15rem; border: 0; background: none; color: var(--bs-secondary-color); font-size: .7rem; text-decoration: underline dotted; text-underline-offset: .2em; }
.more:hover { color: var(--bs-body-color); }
.chip.not .e { text-decoration: line-through; text-decoration-color: var(--bs-secondary-color); opacity: .55; }
</style>
