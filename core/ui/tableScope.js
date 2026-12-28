import { computed, ref } from 'vue'

import { load, save } from './local.js'
import { site } from './site.js'

// the groups /table is narrowed to, whatever the view: a part of the stream or one group. The site names the parts —
// site.table.scopes: [{ key, text, title, last }], `last` — the numbers a group's name ends with («ПЗПІ-25-3» → 3); one
// group is its number («3»); none picked — everyone. This browser remembers the one picked
const KEY = 'table-scope'
export const scopes = () => site.table?.scopes || []
export const scope = ref(load(KEY) || '')
export function pickScope(key) {
  scope.value = scope.value === key ? '' : key
  save(KEY, scope.value)
}
const last = (group) => Number(String(group || '').match(/-(\d+)$/)?.[1])
// the numbers there are among the rows, for the list of single groups
export const groupNumbers = (rows) => [...new Set(rows.filter((r) => !r.test).map((r) => last(r.group)))].filter((n) => !isNaN(n)).sort((a, b) => a - b)
const wanted = computed(() => scopes().find((x) => x.key === scope.value)?.last || (/^\d+$/.test(scope.value) ? [Number(scope.value)] : null))
// the invented students stay: «тестові» shows and hides them
export const inScope = (row) => !wanted.value || !!row.test || wanted.value.includes(last(row.group))
