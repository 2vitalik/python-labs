import { ANSWER, CASE, FLAG, SAYS, lateText } from './dueCase.js'
import { STATES, doneOf, extended, fmtWhen, labName } from './labs.js'
import { site } from './site.js'
import { col } from './tableColsProfile.js'

// a lab's columns (T240, T340, T470 §2): each lab has them in its band, a view says them of «this lab»: lab.answer → lab3.answer
export const EXT = { until: { emoji: '⏳', text: 'подовжено до дати', color: 'yellow' }, open: { emoji: '⏳', text: 'подовжено, дата невідома', color: 'orange' } }
export const MET = { yes: { emoji: '✅', text: 'вклався', color: 'green' }, grace: { emoji: '🤝', text: 'з поблажкою', color: 'green' }, no: { emoji: '❌', text: 'не вклався', color: 'red' } }
export const VERDICT = { done: { emoji: '🟢', text: 'зроблено', color: 'green' }, partial: { emoji: '🟡', text: 'частково', color: 'yellow' }, none: { emoji: '🔴', text: 'нема', color: 'red' } }
export const KIND = { game: { emoji: '🎮', text: 'гра на клітинках', color: 'green' }, tasks: { emoji: '📝', text: 'вправи без гри', color: 'yellow' }, other: { emoji: '🧩', text: 'інший код', color: 'orange' }, none: { emoji: '∅', text: 'коду нема', color: 'red' } }
const TONE = { ok: 'green', bad: 'red', meh: 'yellow' }
const LAB = Object.fromEntries(Object.entries(STATES).map(([k, s]) => [k, { emoji: s.emoji, text: s.text, color: TONE[s.cls] }]))
// what reads repositories and the agent's reports: on a site without them these stand empty — no value, no line under it, no
// hint: «🚫 без репозиторію» there would be a lie (ODS keeps them in its catalog, T454 K14)
const REPOS = ['', '.answer', '.case', '.late', '.says', '.flags', '.review', '.required', '.kind']
const OFF = { off: 'На цьому сайті порожня: читає репозиторії й звіти агента, яких тут нема', get: () => null, sub: undefined, hint: undefined }

export function lab(n) {
  const g = labName(n)
  const c = (r) => r.labs[n]
  const m = (r) => c(r).mark || {}
  const k = (r) => c(r).case || {}  // the verdict of the deadline (T340, core/due_case.py)
  const ext = (r) => extended(c(r))  // an extension in force: a shorter one counts for nothing (T458)
  const L = (key, type, name, short, get, about, more = {}) => ({ ...col(`lab${n}${key}`, 'Лаба', type, name, short, get, about, more),
    group: g, lab: n, title: `${g}: ${name.toLowerCase()}`, ...(!site.repos && REPOS.includes(key) ? OFF : {}) })
  return [
    L('', 'lab', 'Стан', '📅 Стан', (r) => c(r).state, 'Стан лаби на строк студента: зроблено, частково, нема, подовжено; під значком — '
      + 'останній коміт до строку або дата подовження. Клік — редактор лаби', { fam: 'state', options: LAB,
      sub: (r) => (ext(r) ? { pre: '→', at: m(r).until } : c(r).facts.last && { at: c(r).facts.last }) }),
    L('.due', 'date', 'Строк студента', '⏰ Строк', (r) => c(r).due,
      'Діючий строк лаби для цього студента: пізніший із загального (чи групи) й особистого подовження', { fam: 'state' }),
    L('.answer', 'enum', 'Вклався в строк', '🏁 Вклався', (r) => k(r).answer, 'Вердикт сайту: вклався чи ні — зі звіту агента, комітів, '
      + 'подовження й опитування; під ним — який це випадок', { fam: 'verdict', options: ANSWER, sub: (r) => CASE[k(r).code]?.text, hint: (r) => CASE[k(r).code]?.why }),
    L('.case', 'enum', 'Випадок', '🔀 Випадок', (r) => k(r).code, 'Який саме випадок вердикту: вчасно, з подовженням, запізнився на '
      + 'стільки-то; пояснення — у підказці', { fam: 'verdict', twin: 'lab.answer', options: CASE, sub: (r) => lateText(k(r).late), hint: (r) => CASE[k(r).code]?.why }),
    L('.late', 'number', 'Запізнення, год', '🐌 Пізніше', (r) => k(r).late, 'На скільки годин потрібний коміт пізніший за строк',
      { fam: 'verdict', sum: false, sub: (r) => (k(r).late >= 48 ? lateText(k(r).late) : '') }),
    L('.says', 'enum', 'Каже сам', '🗣 Каже сам', (r) => k(r).says, 'Що студент відповів в опитуванні про цю лабу: вклався, вклався з '
      + 'подовженням, ще працює; час голосу — у підказці', { fam: 'verdict', options: SAYS, hint: (r) => k(r).said_at && `голос ${fmtWhen(k(r).said_at)}` }),
    L('.flags', 'multi', 'На що глянути', '👀 Глянути', (r) => k(r).flags,
      'Що у вердикті варто перевірити очима: слова студента, коміти й звіт агента розходяться', { fam: 'verdict', options: FLAG }),
    L('.before', 'number', 'Комітів до строку', '⏮ До строку', (r) => c(r).facts.before, 'Скільки комітів зроблено до строку студента', { fam: 'labc' }),
    L('.after', 'number', 'Комітів після строку', '⏭ Після', (r) => c(r).facts.after, 'Скільки комітів зроблено після строку студента', { fam: 'labc' }),
    L('.last', 'date', 'Останній коміт до строку', '🕒 Останній', (r) => c(r).facts.last,
      'Дата останнього коміту до строку — та сама, що підрядком у «Стані»', { fam: 'labc', twin: 'lab' }),
    L('.review', 'enum', 'Звіт агента', '🔬 Звіт', (r) => c(r).review?.verdict, 'Висновок агента, який читав код на зрізі строку: зроблено, '
      + 'частково чи нема; під ним — скільки обовʼязкових завдань', { fam: 'review', src: 'ai', options: VERDICT, hint: (r) => c(r).review?.summary,
      sub: (r) => doneOf(c(r).review?.required) }),
    L('.required', 'text', 'Обовʼязкових зроблено', '☑️ Обовʼязкові', (r) => doneOf(c(r).review?.required) || null,
      'Скільки обовʼязкових завдань агент знайшов у коді на зрізі, «4/6» — те саме, що підрядком у «Звіті»', { fam: 'review', src: 'ai', twin: 'lab.review' }),
    L('.kind', 'enum', 'Що за код', '🧬 Що за код', (r) => c(r).review?.kind || null, 'Що агент побачив у репозиторії: гра на клітинках, '
      + 'вправи без гри, інший код чи нічого', { fam: 'review', src: 'ai', options: KIND, hint: (r) => c(r).review?.summary }),
    L('.asked', 'bool', 'Просив подовжити', '🙋 Просив', (r) => m(r).asked, 'Мітка викладача: студент просив подовжити строк; під нею — на скільки',
      { fam: 'ext', src: 'hand', edit: 'mark', field: 'asked', sub: (r) => m(r).asked_for }),
    L('.asked_for', 'text', 'На скільки просив', '🙋 На скільки', (r) => m(r).asked_for, 'Текст прохання: на скільки чи до якої дати — '
      + 'те саме, що підрядком у «Просив»', { fam: 'ext', src: 'hand', twin: 'lab.asked', edit: 'mark', field: 'asked_for' }),
    L('.ext', 'enum', 'Подовження', '⏳ Подовження', (r) => (ext(r) ? 'until' : m(r).open ? 'open' : null),
      'Особисте подовження строку, яке діє: до дати (під значком) або без дати', { fam: 'ext', src: 'hand', options: EXT, sub: (r) => ext(r) && { at: m(r).until } }),
    L('.met', 'enum', 'Слово викладача', '✍ Слово', (r) => (m(r).met === true ? (m(r).grace ? 'grace' : 'yes') : m(r).met === false ? 'no' : null),
      'Останнє слово викладача про строк: вклався, з поблажкою чи ні — перекриває вердикт сайту',
      { fam: 'ext', src: 'hand', options: MET, edit: 'mark', patch: (v) => ({ met: v ? v !== 'no' : null, grace: v === 'grace' }) }),
    L('.note', 'text', 'Нотатка до лаби', '📝 Нотатка', (r) => m(r).note, 'Нотатка викладача до цієї лаби студента', { src: 'hand', edit: 'mark', field: 'note' }),
    // the lab at a glance (T470 §4): the verdict, else the state; the last commit under it; the agent's report and the repo aside
    ...(site.repos ? [L('.look', 'enum', 'Огляд', '🔭 Огляд', (r) => k(r).answer, 'Лаба одним поглядом: вклався чи ні (без вердикту — стан), '
      + 'під ним останній коміт до строку, збоку звіт агента й посилання на репозиторій; колір — за вердиктом', { fam: 'look', options: ANSWER,
      cell: { main: ['lab.answer', 'lab'], sub: 'lab.last', tone: (r) => ANSWER[k(r).answer]?.color || LAB[c(r).state]?.color, mark: 'lab.review', link: 'gh' } })] : []),
  ].filter((x) => site.repos || x.fam !== 'labc')
}
