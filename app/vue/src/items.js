import { asked } from './asked.js'
import { aliasesOf, COINS, kidsOf, kindOf, subzoneTitle, taskIndex, tasks, vocab, zones } from './catalog.js'
import { homeOf } from './features.js'
import { drawn } from './taskMeta.js'

// rows for Picker.vue built from the catalog and the vocab: what may be picked where (T270 §5)

const coin = (t) => COINS[t.coin] || ''
const home = (t) => [zones.value[t.zone]?.title, subzoneTitle(t)].filter(Boolean).join(' · ')

// a card «за запитом» (T319): Picker dims a row with a `tag` and shows the word by its title
const ASKED = { text: 'за запитом', title: 'картки ще нема в основі курсу: додаєш з реченням, монетка одразу в орієнтирі — зарахує викладач' }
const tag = (on) => (on ? ASKED : null)
// such rows after the core ones of their group, the groups as they come
function coreFirst(items) {
  const at = new Map()
  items.forEach((it, i) => at.has(it.group) || at.set(it.group, i))
  return items.sort((a, b) => at.get(a.group) - at.get(b.group) || !!a.tag - !!b.tag)
}

// a card as a row: its coin, its home as the group, the description and the synonyms for the search; `taken` — slugs already here
export function cardItem(t, taken) {
  const parent = t.parent && taskIndex.value[t.parent]
  return {
    key: t.slug, title: parent ? `${parent.title}: ${t.title}` : t.title, icon: t.icon || coin(t) || '·', hint: t.icon ? coin(t) : '',
    group: home(t), desc: t.description || parent?.description, words: aliasesOf(t), taken: taken?.has(t.slug), task: t, tag: tag(asked(t)),
  }
}
// the cards of the given kinds one may claim (a family's parent is a heading — its children are the cards; a card that
// claims itself is not picked)
export const cardItems = (kinds, taken, filter = () => true) => coreFirst(
  tasks.value.filter((t) => t.status !== 'archived' && kinds.includes(kindOf(t)) && !kidsOf.value[t.slug] && !drawn(t) && filter(t)).map((t) => cardItem(t, taken)))
export const windowTypeItems = () => coreFirst(cardItems(['window']).map((it) => ({ ...it, group: '' })))

// the vocab's types and parameters come from cards too: a missing `core` is the core
const words = (slug) => aliasesOf(taskIndex.value[slug])
export const roleItems = () => coreFirst(Object.entries(vocab.value.roles).map(([key, r]) =>
  ({ key, title: r.label, icon: r.icon, group: r.group, desc: r.desc, hint: COINS[r.coin] || '', words: words(r.slug), tag: tag(r.core === false) })))
export const statItems = (taken) => coreFirst(vocab.value.stats.map((s) =>
  ({ key: s.key, title: s.label, icon: s.icon, desc: s.desc, hint: s.unit, words: words(s.slug), taken: taken?.has(s.key), stat: s, tag: tag(s.core === false) })))

// «＋ Додати» over the whole description (AddBar): types, sections, parameters, then the cards, a group per kind — a field's
// option among them (T386), set on the field as the plus on «Таски» sets it. `offered(feature)` — a closed feature's things
// are left out; `taken` — slugs the game has already
const FORMS = [
  { key: 'form:rule', title: 'Правило', icon: '⚡', desc: 'КОЛИ подія — ЯКЩО умова — ТО ефект', words: ['коли', 'якщо', 'взаємодія', 'подія', 'rule'], open: 'rule' },
  { key: 'form:level', title: 'Рівень', icon: '🪜', desc: 'звідки береться, розмір, параметри, скриншот', words: ['мапа', 'карта', 'level'], open: 'level', feature: 'levels' },
  { key: 'form:field', title: 'Поле', icon: '🗺️', desc: 'сітка, вид, час, керування', words: ['сітка', 'grid', 'field'], go: 'field', feature: 'field' },
]
const grouped = (list, group, more = () => ({})) => list.map((it) => ({ ...it, key: `${group}:${it.key}`, group, ...more(it) }))
const kindName = (t) => vocab.value.kinds[kindOf(t)] || 'картка'
// a field's option names its property — «Вниз» alone says little, and «гравітація» finds it
const propOf = (t) => vocab.value.field.find((s) => s.key === t.opt?.split(':')[0])?.label.split(/[:(]/)[0].trim() || subzoneTitle(t)
const kindHint = (t) => (kindOf(t) === 'fieldopt' ? `${kindName(t)} · ${propOf(t)}` : kindName(t))
export const addItems = (offered, taken) => [
  ...grouped(roleItems(), 'Нова сутність — обери тип', (it) => ({ open: 'entity', prefill: { role: it.key } })),
  ...grouped(windowTypeItems(), 'Нове вікно — обери тип', (it) => ({ open: 'window', prefill: { task: it.key } })),
  ...grouped(FORMS.filter((f) => offered(f.feature)), 'Розділи опису'),
  ...(offered('stats') ? grouped(statItems(), 'Параметр сутності') : []),
  ...cardItems(['fieldopt', 'mechanic', 'rule', 'element', 'field', 'level', 'game'], taken, (t) => offered(homeOf(t)))
    .map((it) => ({ ...it, hint: kindHint(it.task), group: `${kindName(it.task)} · ${it.group}` })),
]

// a word of a rule as a row; its sentence shape is the description: «А стає … на … тіків»
const shape = (tpl) => tpl.replace(/[[\]]/g, '').replace(/\{a\}/g, 'А').replace(/\{b\}/g, 'Б').replace(/\{\w+(:\+)?\}/g, '…')
// T419: the shelf (`core`, `off` — put off, what to use instead), a line of help, an example, synonyms, the side «хто» starts at
export const wordItems = (dic) => Object.entries(vocab.value[dic] || {}).map(([key, w]) => ({
  key, title: w.label, group: w.group, desc: shape(w.tpl), shape: shape(w.tpl),
  core: w.core, off: w.off, hint: w.hint, eg: w.eg, words: w.words, side: w.side,
}))
