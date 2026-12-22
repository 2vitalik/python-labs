<script setup>
import { useTable } from '../tableCtx.js'
import FieldForm from './FieldForm.vue'

// one's own column made or changed in the catalog's place (T315 §3, T470 §5): t.ui.field — the field ({} — a new one).
// A new column goes into this view at once and nowhere else; one turned from «на студента» to «на лабу» (or back) keeps
// its place there; one deleted leaves the view
const t = useTable()
const was = t.ui.field
const shut = () => t.ui.field === was && (t.ui.field = null)  // the panel may be shut by then, or on another column
// a field with values written keeps its type and what it is on — the API would say 409
const locked = (f) => !!f.key && t.data.rows.some((r) => Object.keys(r.fields || {}).some((k) => k === f.key || k.startsWith(`${f.key}.`)))
const idOf = (f) => (f.scope === 'lab' ? `f.${f.key}.lab` : `f.${f.key}`)
async function saved(f) {
  shut()
  await t.reload()
  if (!was.key) t.shown.some((c) => c.field?.key === f.key) || t.show(idOf(f))  // one said «у всіх видах» may be in already
  else if (was.scope !== f.scope) t.setCols(t.state.cols.map((id) => (id === idOf(was) ? idOf(f) : id)))
}
async function dropped() {
  const { key } = was
  shut()
  await t.reload()
  const left = t.state.cols.filter((id) => id !== `f.${key}` && !id.startsWith(`f.${key}.`))
  if (left.length < t.state.cols.length) t.setCols(left)
}
</script>

<template>
  <FieldForm :field="t.ui.field" :locked="locked(t.ui.field)" @saved="saved" @deleted="dropped" @close="t.ui.field = null" />
</template>
