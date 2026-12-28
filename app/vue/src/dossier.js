import { computed, ref, watch } from 'vue'

import { answers, hasValue, option, picks } from '@core/table.js'
import { cell } from '@core/tableCell.js'
import { col } from '@core/tableColsProfile.js'
import { abs, shown } from '@core/tableViews.js'

// the student's dossier (T540): what the views of /table hold apart, on one page, in the order of «what to do about them».
// The columns are those of /table, by their keys: a key more in a list — a fact more on the page; a key the catalog does
// not know (an own field another base lacks) is passed over
const LAB = ['lab', 'lab.look', 'lab.kind', 'f.dl-sum.lab', 'f.dl-days.lab', 'f.dl-code-c.lab', 'f.dl-demo-c.lab', 'f.dl-wood-c.lab',
  'f.dl-reg-c.lab', 'f.dl-soft.lab', 'f.dl-tg.lab', 'f.dl-miss.lab', 'f.dl-why.lab', 'lab.due', 'lab.ext', 'reason', 'lab.asked', 'lab.met', 'lab.note',
  'lab.case', 'lab.review', 'lab.required']
export const HEAD = ['polls:status', 'tg', 'bot', 'gh', 'repo', 'last', 'lastc', 'msg.last', 'msg.n', 'lost']
export const BLOCKS = [
  { title: '📘 Підсумок', cols: ['fin', 'fin.lab', 'f.fin-lab', 'f.fin-test', 'grade', 'est', 'f.dl-fine', 'f.dl-pay', 'f.dl-grade', 'f.dl-n', 'f.dl-n-soft',
    'way', 'plan', 'f.goal', 'f.note'] },
  { title: '🧪 Лаби', labs: LAB },
  { title: '🛡 Захисти й відео', defenses: true, cols: ['def.kind', 'def.at', 'def.n', 'def.time', 'queue', 'defdue', 'defense1', 'defense2', 'demo3', 'demo4',
    'f.vt-all', 'f.vt-look', 'f.vt-def1', 'f.vt-def2', 'f.vt-is1', 'f.vt-is2', 'f.vt-pts1', 'f.vt-pts2', 'f.vt-tags', 'f.vt-code-min', 'f.vt-gold', 'f.video-where'] },
  { title: '🔎 Перевірки коду', cols: ['commits', 'risk', 'llm', 'match', 'code.scan', 'code.size', 'code.span', 'rep.level', 'rep.text'] },
  { title: '🎮 Гра й монетки', cols: ['gname', 'gfill', 'claims', 'waiting', 'coins', 'wood', 'wood_ok'] },
  { title: '💬 Тексти', cols: ['f.vt-say', 'f.vt-say1', 'f.vt-note1', 'f.vt-say2', 'f.vt-note2', 'f.vt-gold-say', 'f.tg-done', 'f.mail-done'] },
]
// what the teacher fills in stands even empty: there is where to click
const HAND = /^(f\.(fin-lab|fin-test|goal|note|video-where|tg-done|mail-done)|lab\d+\.(asked|met|note))$/
// what /table says only under the mouse and a decision needs in sight: why at risk, what the model did not find…
const OPEN = ['fin', 'way', 'lost', 'def.time', 'defdue', 'risk', 'llm']

const reason = (n) => col(`lab${n}.reason`, 'Лаба', 'text', 'Причина подовження', '💬 Причина', (r) => r.labs[n].mark?.reason, 'Що викладач записав причиною подовження')
export const colsOf = (ids, cols) => shown({ cols: ids, lab: 0 }, cols).filter((c) => !c.key.endsWith('.doubt'))
// a sign in rows, the labs across: [{ key, name, cols: [the column of each lab] }]
export const labRows = (ids, byKey, labs) => ids.map((id) => {
  const cols = labs.map((n) => (id === 'reason' ? reason(n) : byKey[abs(id, n)]))
  return { key: id, col: cols.find(Boolean), cols }
}).filter((r) => r.col)

export function says(c, row) {
  const v = cell(c, row)
  return HAND.test(c.key) || v.cls !== 'none' || !!v.sub || !!v.subAt
}
// the words behind the signs of a cell: an answer's text, a nick, an address
export function words(c, row) {
  const v = c.get(row)
  if (c.parts || !hasValue(v)) return ''
  if (picks(c)) return answers(v).map((id) => option(c, id)).filter((o) => o.emoji).map((o) => o.text).join(' · ')
  return c.logo ? c.show(v, row) : c.type === 'link' ? v.replace(/^https?:\/\/(www\.)?/, '') : ''
}
export const why = (c, row) => (OPEN.includes(c.key) && c.hint?.(row) ? c.hint(row).split('\n') : [])

// of a list only what has something to say; what had it when the page opened stays after an edit empties it: nothing jumps
export function useSaid(list, has, row) {
  const held = ref(new Set())
  watch(row, () => (held.value = new Set(list().filter(has).map((x) => x.key))), { immediate: true })
  return computed(() => list().filter((x) => held.value.has(x.key) || has(x)))
}
