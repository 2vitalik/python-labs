import { putMyGame } from './api.js'
import { load, save } from '@core/local.js'
import { safeMd } from '@core/safeMd.js'
import { myGame } from './myGame.js'
import { HEADS } from './sections.js'

// the outline of «Описати словами» (T392): its `##` sections in the colours of the page's own (HEADS), the lines the helper
// is not sure of lit, what «Зберегти як опис гри» writes; the student's answers, skips and edits wait in this browser per draft
const OF = { 'поле': 'field', 'сутності': 'entities', 'правила': 'rules', 'вікна': 'windows', 'рівні': 'levels' }
const NOTES = { 'зміни наявного': 'помічник запропонує це окремими картками — кожну зміну й видалення підтвердиш сам',
  'плани': 'у гру не піде — додаси, коли зробиш' }
const DOUBT = /\(\?\)|не сказано/

// a line's own words, without the list nested in it
const own = (el) => [...el.childNodes].filter((n) => !/^(UL|OL)$/.test(n.nodeName)).map((n) => n.textContent).join('')
// a line as words alone: a question's `line` is the Markdown source, the page's — the text it became
const flat = (s) => s.replace(/^\s*(?:[-*+]|\d+\.)\s+/, '').replace(/[*_`]/g, '').replace(/\s+/g, ' ').trim()
const tag = (doc, cls, text) => Object.assign(doc.createElement('span'), { className: cls, textContent: text })
// marks — [{key, n, line, answer}] of «Уточни» (T400): the line a question is about wears its number — a doubtful one, or
// one about a thing named otherwise («Скелет (у тебе — «мертвяк»)», no «(?)» in it); answered — it is settled, the answer under it
function lit(html, marks) {
  const doc = new DOMParser().parseFromString(html, 'text/html')
  for (const el of doc.body.querySelectorAll('li, p')) {
    if (el.tagName === 'P' && el.closest('li')) continue
    const m = marks.find((x) => x.line && flat(x.line) === flat(own(el)))
    if (!m && !DOUBT.test(own(el))) continue
    el.classList.add(m?.answer ? 'settled' : 'doubt')
    if (!m) continue
    el.dataset.q = m.key
    el.prepend(tag(doc, 'ai-qnum', m.n))
    if (m.answer) el.insertBefore(tag(doc, 'qsaid', `уточнено: ${m.answer}`), el.querySelector(':scope > ul, :scope > ol'))
  }
  return doc.body.innerHTML
}

// [{title, head — HEADS entry or undefined, note, html}]; what stands before the first heading — a section without a title
export function sectionsOf(md, marks = []) {
  return (md || '').split(/^(?=##\s)/m).map((part) => {
    const [first, ...rest] = part.split('\n')
    const title = /^##\s/.test(first) ? first.replace(/^##\s+|\s*#*\s*$/g, '') : ''
    const name = title.toLowerCase().replace(/[^\p{L}\s]/gu, '').trim()
    const body = (title ? rest : [first, ...rest]).join('\n')
    return { title, head: HEADS[Object.entries(OF).find(([k]) => name.startsWith(k))?.[1]], note: NOTES[name] || '',
      html: body.trim() ? lit(safeMd(body), marks) : '' }
  }).filter((s) => s.title || s.html)
}

// the outline as it is, without the lines the helper is not sure of — a doubt «(?)», a thing not said, however the model
// worded it — without «Зміни наявного» (a to-do list that goes stale) and without the headings that leaves empty
export const asDescription = (md) => md.split(/^(?=##\s)/m).filter((s) => !/^##\s+Зміни наявного/i.test(s))
  .map((s) => s.split('\n').filter((l) => !DOUBT.test(l)).join('\n').trim()).filter((s) => s && !/^##[^\n]*$/.test(s)).join('\n\n')

// into the game's description the way «Про гру» saves it; a description already there is never overwritten — added after,
// and not at all when these very lines are in it already
export async function toDescription(md) {
  const g = myGame.value, add = asDescription(md), cur = (g.description || '').trimEnd()
  if (!add || cur.includes(add)) return
  myGame.value = await putMyGame({ title: g.title, base_game: g.base_game, base_custom: g.base_custom, description: cur ? `${cur}\n\n${add}` : add, phases: g.phases })
}

// what the second step's ceiling (`outline_chars`) counts: the outline and the answers
export const sizeOf = (md, answers) => md.length + Object.values(answers).reduce((n, a) => n + (a || '').trim().length, 0)

// {answers, skips — question key → skip · later · odd, outline — the student's version, mine — the student's version put
// aside by «повернути»}, till the step is done or closed
const KEY = (id) => `ai-outline:${id}`
export function kept(id) {
  try { return JSON.parse(load(KEY(id)) || '{}') } catch { return {} }
}
export const keep = (id, v) => save(KEY(id), JSON.stringify(v))
// the outline went into the game's description: a key of its own — the answers and edits above are rewritten whole
const DONE = (id) => `ai-described:${id}`
export const described = (id) => !!load(DONE(id))
export const setDescribed = (id) => save(DONE(id), '1')
export const forget = (id) => { try { [KEY(id), DONE(id)].forEach((k) => localStorage.removeItem(k)) } catch { /* nothing kept */ } }

// where in the source a click on the rendered text was: the words around it, found in the source (MdField's way)
export function caretAt(e, src) {
  const pos = document.caretPositionFromPoint?.(e.clientX, e.clientY)
  const r = !pos && document.caretRangeFromPoint?.(e.clientX, e.clientY)
  const node = pos ? pos.offsetNode : r?.startContainer, off = pos ? pos.offset : r?.startOffset
  if (node?.nodeType !== Node.TEXT_NODE) return src.length
  const before = node.data.slice(Math.max(0, off - 12), off), after = node.data.slice(off, off + 12)
  if (before.length > 2 && src.includes(before)) return src.indexOf(before) + before.length
  if (after.length > 2 && src.includes(after)) return src.indexOf(after)
  return src.length
}
