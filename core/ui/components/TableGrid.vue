<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'

import { groups } from '../tableOrder.js'
import { useTable } from '../tableCtx.js'
import { editRows } from '../tableEdit.js'
import { selection } from '../tableSel.js'
import { NAME } from '../tableViews.js'
import LabEdit from './LabEdit.vue'
import TableCell from './TableCell.vue'
import TableCellName from './TableCellName.vue'
import TableFacets from './TableFacets.vue'
import TableGroupRow from './TableGroupRow.vue'
import TableHead from './TableHead.vue'
import TableSel from './TableSel.vue'
import TableTests from './TableTests.vue'

// the grid of /table (T240, T315 §2): the head — bands, headers, the line of totals that filters, stuck over the rows — then the rows, in groups
// inside groups, each folding and adding up its own. A lab cell opens LabEdit under its row, an editable cell edits in place — in
// every picked row at once, when its row is picked (T470 §5). Over the grid: the strip of the picked, the switch of test students
const t = useTable()
const sel = selection()
watch(() => t.slug, () => sel.clear())  // another view — nothing picked: an edit there must not go to rows picked here
const folded = ref(new Set())  // ids of the groups folded; a folded group hides the ones inside it too
const picked = ref(null)  // { nick, lab, key } — the lab cell whose editor is open under its row
const error = ref('')
// the grid scrolls in a box of its own, as tall as the window has left under it — the head stays in sight over any row;
// whatever grows above it (a line of «змінено», a version's bar) is seen through the page's size
const wrap = ref()
const room = ref('')
const seen = ref('100%')  // how wide the box is: the lab's editor under a row takes that much, not the table's whole width
function fit() {
  if (!wrap.value) return
  room.value = `${Math.max(360, innerHeight - (wrap.value.getBoundingClientRect().top + scrollY) - 28)}px`
  seen.value = `${wrap.value.clientWidth}px`
}
const sized = new ResizeObserver(fit)
onMounted(() => {
  fit()
  addEventListener('resize', fit)
  sized.observe(wrap.value.closest('main') || document.body)
})
onBeforeUnmount(() => {
  removeEventListener('resize', fit)
  sized.disconnect()
})
const byGroup = computed(() => t.groupCols.some((c) => c.key === 'group'))
// the groups laid out as lines: a group's head, then its groups or its rows
function walk(list, level, out) {
  for (const g of list) {
    out.push({ key: `g${g.id}`, g, level })
    if (folded.value.has(g.id)) continue
    if (g.kids) walk(g.kids, level + 1, out)
    else out.push(...g.rows.map((r) => ({ key: r.nick, r })))
  }
  return out
}
const lines = computed(() => {
  const top = groups(t.rows, t.groupCols)
  return top ? walk(top, 0, []) : t.rows.map((r) => ({ key: r.nick, r }))
})
const fold = (id) => (folded.value.has(id) ? folded.value.delete(id) : folded.value.add(id))
const pick = (r, c) => (picked.value = picked.value?.nick === r.nick && picked.value.key === c.key ? null : { nick: r.nick, lab: c.lab, key: c.key })
const pickRow = (nick, shift) => (shift ? sel.range(lines.value.filter((x) => x.r).map((x) => x.r.nick), nick) : sel.toggle(nick))
const edit = (c, r, value, touch) => editRows(t, sel.among(r.nick, t.rows), c, r, value, touch).then(() => (error.value = ''), (e) => (error.value = e.message))
</script>

<template>
  <div>
    <div class="gbar"><TableSel :sel /><TableTests class="ms-auto" /></div>
    <div ref="wrap" class="wrap border rounded" :style="{ maxHeight: room, '--seen': seen }">
      <table class="table table-sm align-middle mb-0">
        <thead>
          <TableHead />
          <TableFacets />
        </thead>
        <tbody>
          <template v-for="x in lines" :key="x.key">
            <TableGroupRow v-if="x.g" :g="x.g" :level="x.level" :folded="folded.has(x.g.id)" @fold="fold(x.g.id)" />
            <template v-else>
              <tr :class="{ chosen: sel.has(x.r.nick) }">
                <template v-for="c in t.shown" :key="c.key">
                  <th v-if="c.key === NAME" class="name fw-normal" :class="{ stuck: t.state.stick }">
                    <TableCellName :row="x.r" :on="sel.has(x.r.nick)" :group="!byGroup" @pick="pickRow(x.r.nick, $event)" />
                  </th>
                  <td v-else class="cell" :class="{ quiet: t.quiet(c), active: picked?.nick === x.r.nick && picked.key === c.key }">
                    <TableCell :col="c" :row="x.r" @pick="pick(x.r, c)" @save="(value, touch) => edit(c, x.r, value, touch)" />
                  </td>
                </template>
              </tr>
              <tr v-if="picked?.nick === x.r.nick">
                <td :colspan="t.shown.length" class="p-2 editor">
                  <div class="editor-in">
                    <LabEdit :key="picked.lab" :nick="x.r.nick" :lab="picked.lab" :cell="x.r.labs[picked.lab]" @saved="x.r.labs[picked.lab] = $event" @close="picked = null" />
                  </div>
                </td>
              </tr>
            </template>
          </template>
        </tbody>
      </table>
      <p v-if="!t.rows.length" class="text-secondary text-center my-3 mb-2">Під ці фільтри ніхто не підходить.</p>
      <p v-else-if="!t.shown.length" class="text-secondary text-center my-3 mb-2">Жодної колонки — увімкни їх у «Колонки».</p>
    </div>
    <p v-if="error" class="text-danger small mt-1 mb-0">{{ error }}</p>
  </div>
</template>

<style scoped>
.wrap { overflow: auto; }
.wrap :deep(thead) { position: sticky; top: 0; z-index: 2; box-shadow: 0 1px 0 var(--bs-border-color); }
.wrap :deep(th), .wrap :deep(td) { white-space: nowrap; }
.wrap :deep(.name) { min-width: 12rem; max-width: 18rem; overflow: hidden; text-overflow: ellipsis; }
/* «Студент» — and a group's head — stays at the left as the table scrolls, while the view says so (T460 §2); its ground
   hides the cells that pass under it */
.wrap :deep(.stuck) { position: sticky; left: 0; z-index: 1; background: var(--bs-table-bg, var(--bs-body-bg)); }
.wrap :deep(.quiet) { opacity: .55; transition: opacity .15s; }
.wrap :deep(.quiet:hover) { opacity: 1; }
/* the strip of the picked and the switch of test students: one line of its own height — the strip comes and goes, nothing moves */
.gbar { display: flex; align-items: center; gap: .5rem; min-height: 1.6rem; margin-bottom: .25rem; font-size: .8rem; }
tr.chosen { --bs-table-bg-state: color-mix(in srgb, var(--bs-primary) 8%, transparent); }
.editor { max-width: 0; }
/* the editor is as wide as the part of the grid in sight and stays there while the table scrolls sideways; its lines wrap
   (the cells' nowrap is stronger on the td itself): a long one would widen the scroll and leave the editor behind */
.editor-in { position: sticky; left: .5rem; width: calc(var(--seen) - 1.5rem); white-space: normal; }
.cell { padding: .1rem; text-align: center; }
.cell.active { outline: 1px solid var(--bs-border-color); background: var(--bs-tertiary-bg); }
@media (max-width: 576px) { .wrap :deep(.name) { min-width: 8rem; max-width: 10rem; } }
</style>
