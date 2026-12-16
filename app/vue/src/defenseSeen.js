import { ref } from 'vue'

import { dayOf, vocab } from './defense.js'

// what a defense saw of the desk (T449): every word came in a version (`since`); a defense keeps the version it was filled
// by (`scale`) and, for a field touched later, the one it was touched by (`seen`). A word later than its field was not there
// then — dashed; a word of the newest version is new — a small green dot, `new_days` long or till «сховати». A saved value is neither
const HIDDEN = 'defense-new-hidden'
const hidden = ref(read())
function read() {
  try { return Number(localStorage.getItem(HIDDEN)) || 0 } catch { return 0 }
}
export function hideNew() {
  hidden.value = vocab.value.scale
  try { localStorage.setItem(HIDDEN, hidden.value) } catch { /* the line comes back next time */ }
}
export const fresh = () => { const v = vocab.value; return !!v && hidden.value < v.scale && Date.now() - new Date(v.versions[v.scale]) < v.new_days * 864e5 }
export const versionOf = (d, field) => d.seen?.[field] ?? d.scale ?? 1
const dateOf = (since) => dayOf(vocab.value.versions[since])

export function look(d, field, since = 1, chosen = false) {
  if (chosen) return ''
  if (since > versionOf(d, field)) return 'late'
  return since > 1 && since === vocab.value.scale && fresh() ? 'new' : ''
}
// a chip's attributes: dashed, or new — a dot on its corner, a green «~» for a half — unless its field is as new as it is:
// then the dot is the label's
export function chip(d, field, since, chosen, hint = '', whole = 1) {
  const l = look(d, field, Math.max(since, whole), chosen), mine = l === 'late' || since > whole ? l : ''
  const why = { late: `тоді цього варіанта не було — зʼявився ${dateOf(Math.max(since, whole))}`, new: 'нове' }[mine]
  return { class: mine && `d${mine}`, title: [hint, why].filter(Boolean).join(' · ') || undefined }
}
// a field's label: dim when the field came after the defense was filled, a dot when the field is new as a whole
export function label(d, field, since = 1) {
  const l = look(d, field, since)
  return { late: { class: 'dlate', title: `тоді цього поля не було — зʼявилось ${dateOf(since)}` }, new: { class: 'dnew', title: 'нове' } }[l] || {}
}
// every field with the newest word it holds: the line over the impressions speaks of the whole defense
function fields() {
  const v = vocab.value, top = (since, words) => Math.max(since, ...words.map((w) => w.since))
  return [...v.facts.map((f) => [`facts.${f.key}`, top(f.since, v.answers)]), ...v.rates.map((r) => [`rates.${r.key}`, top(r.since, r.steps)]),
          ...v.marks.map((m) => [`marks.${m.key}`, m.since]), ...Object.entries(v.since)]
}
export const anyLate = (d) => fields().some(([f, since]) => since > versionOf(d, f))
export const anyNew = (d) => fresh() && fields().some(([f, since]) => since > 1 && since === vocab.value.scale && since <= versionOf(d, f))

const stamped = (seen, touched) => ({ ...seen, ...Object.fromEntries(touched.map((f) => [f, vocab.value.scale])) })
// a field typed into, not clicked (the line to the student): its dashes go at once, the server stamps it with the save
export function stamp(d, field) {
  if (versionOf(d, field) < vocab.value.scale) d.seen = stamped(d.seen, [field])
}
// two stamps of one defense together: a version only goes up
export const newer = (a = {}, b = {}) => ({ ...a, ...Object.fromEntries(Object.entries(b).map(([f, v]) => [f, Math.max(v, a[f] ?? 0)])) })
const same = (text) => text.toLowerCase().replace(/[. ]+$/, '')

// a click's patch merged as the server merges it (defense_patch.py, defense_bank.py), to show it at once: the keys sent,
// null — taken back, each field touched stamped. The move of an old defense to the new desk at its first start is the server's
export function merged(d, patch) {
  const { seen = [], ...out } = patch, touched = [...seen]
  for (const field of ['facts', 'rates']) {
    if (!patch[field]) continue
    out[field] = { ...d[field] }
    for (const [key, v] of Object.entries(patch[field])) {
      if (v === null) delete out[field][key]
      else out[field][key] = v
      touched.push(`${field}.${key}`)
    }
  }
  if (patch.marks && !Array.isArray(patch.marks)) {
    const sent = patch.marks
    out.marks = [...d.marks.filter((m) => sent[m] !== false), ...Object.keys(sent).filter((m) => sent[m] && !d.marks.includes(m))]
    touched.push(...Object.keys(sent).map((m) => `marks.${m}`))
  }
  if (patch.phrases) {
    out.phrases = d.phrases.map((p) => ({ ...p }))
    for (const [text, tone] of Object.entries(patch.phrases)) {
      const at = out.phrases.find((p) => same(p.text) === same(text))
      if (!tone) out.phrases = out.phrases.filter((p) => p !== at)
      else if (at) at.tone = tone
      else out.phrases.push({ text, tone })
    }
    touched.push('phrases')
  }
  if (patch.asks) {
    out.asks = d.asks.map((a) => ({ ...a }))
    for (const [id, row] of Object.entries(patch.asks)) {
      const at = out.asks.find((a) => a.id === id)
      if (!row) out.asks = out.asks.filter((a) => a !== at)
      else if (at) Object.assign(at, row)
      else out.asks.push({ id, q: '', a: '', note: '', ...row })
    }
    touched.push('asks')
  }
  if (['grade', 'grade_final', 'grade_note'].some((k) => k in patch)) touched.push('grade')
  if (touched.length) out.seen = stamped(d.seen, touched)
  return out
}
