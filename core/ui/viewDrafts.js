import { load, save } from './local.js'

// a view changed and left unsaved used to wait in the browser (T315 §7); now it is a step on the server (T460 §5). What a
// browser still holds from before is handed over once (viewStore.js) and forgotten here
const KEY = 'table-drafts'
export const localDrafts = () => { try { return JSON.parse(load(KEY) || '{}') } catch { return {} } }
export function dropLocal(slug) {
  const left = localDrafts()
  delete left[slug]
  save(KEY, JSON.stringify(left))
}
