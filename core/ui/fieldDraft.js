import { reactive } from 'vue'

// what was typed into the form of one's own column and not saved, by the field's key, '+' — a new one: a click past the
// panel or Esc loses nothing, the form opens on it again. Saved, cancelled, deleted — it goes; so it does with the page
const drafts = reactive({})
const at = (f) => f.key || '+'
export const draftOf = (f) => (f ? drafts[at(f)]?.form : undefined)
export const dropDraft = (f) => { delete drafts[at(f)] }
export const keepDraft = (f, form) => { drafts[at(f)] = { field: f, form: JSON.parse(JSON.stringify(form)) } }
export const allDrafts = () => Object.values(drafts)
