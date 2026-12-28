import { ref } from 'vue'

import { load, save } from './local.js'
import { site } from './site.js'

// the groups /table is narrowed to, whatever the view: the site names the parts of the stream — site.table.scopes:
// [{ key, text, title, last }], `last` — the numbers a group's name ends with («ПЗПІ-25-3» → 3); none picked — everyone.
// This browser remembers the one picked
const KEY = 'table-scope'
export const scopes = () => site.table?.scopes || []
export const scope = ref(load(KEY) || '')
export function pickScope(key) {
  scope.value = scope.value === key ? '' : key
  save(KEY, scope.value)
}
const last = (group) => Number(String(group || '').match(/-(\d+)$/)?.[1])
// the invented students stay: «тестові» shows and hides them
export function inScope(row) {
  const s = scopes().find((x) => x.key === scope.value)
  return !s || !!row.test || s.last.includes(last(row.group))
}
