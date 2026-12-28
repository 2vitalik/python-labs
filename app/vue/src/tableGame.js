import { COINS } from './catalog.js'
import { est } from './tableEst.js'

// /table, the site's own columns (T240, T470 §2): the student's game as the API row carries it (`game`), the videos of
// «Супровід», the grade after a defense; they stand in the section «Гра» (students.page)
const C = (key, type, name, short, get, about, more = {}) => ({ key, type, name, title: name, short, get, about, ...more })
// how far a student's game description has got — entities, windows, rules
const FILL = { full: { emoji: '🟢', text: 'є сутності, вікна й правила', color: 'green' }, part: { emoji: '🟡', text: 'почато', color: 'yellow' },
               name: { emoji: '🌱', text: 'лише назва', color: 'orange' }, none: { emoji: '∅', text: 'гри нема', color: 'red' } }
const parts = (s) => [s.game.entities || 0, s.game.windows || 0, s.game.rules || 0]
const filled = (s) => (!s.game.id ? 'none' : parts(s).every(Boolean) ? 'full' : parts(s).some(Boolean) ? 'part' : 'name')
// a video of «Супровід» as `game.videos[key]` carries it — { at, n, link, status, need }
const VIDEO = { ok: { emoji: '✅', text: 'прийнято', color: 'green' }, sent: { emoji: '🎬', text: 'надіслано, чекає слова', color: 'yellow' },
                back: { emoji: '↩️', text: 'повернуто на доробку', color: 'orange' }, must: { emoji: '❗', text: 'обовʼязкове, ще нема', color: 'red' },
                skip: { emoji: '➖', text: 'не потрібно', color: 'gray' } }
function video(s, key) {
  const v = s.game.videos?.[key]
  if (!v) return null
  if (v.need === 'skip') return 'skip'
  if (!v.n) return v.need === 'must' ? 'must' : null
  return { accepted: 'ok', returned: 'back' }[v.status] || 'sent'
}
// when the first link came; «🕒» — after the lab's deadline of that student
function sent(s, key, lab) {
  const at = s.game.videos?.[key]?.at
  const due = lab && s.labs?.[lab]?.due
  return at ? { at, pre: due && new Date(at) > new Date(due) ? '🕒 ' : '' } : ''
}
const videoCol = (key, name, short, lab, about) => C(key, 'enum', name, short, (s) => video(s, key), about, { fam: key.replace(/\d/, ''), options: VIDEO,
  link: (s) => s.game.videos?.[key]?.link, sub: (s) => sent(s, key, lab), hint: (s) => s.game.videos?.[key]?.n > 1 && `версій: ${s.game.videos[key].n}` })
// {gold: 2, silver: 1.5} → «🥇2 🥈1.5»
const coins = (c) => Object.entries(c || {}).map(([kind, n]) => `${COINS[kind] || kind}${Number.isInteger(n) ? n : n.toFixed(1)}`).join(' ')
// the grade after a defense in signs, each with its word: final or may go up · sent or not, and what the student sees
// meanwhile · the student's answer
const WISH = { take: ['🆗', 'студента влаштовує'], raise: ['⬆️', 'студент покращує'] }
const signs = ({ final, sent, told, wish }) => [final ? ['🔒', 'остаточна'] : ['⏫', 'може зрости'], sent ? ['✉️', 'надіслано студентові'] : ['✏️', 'ще не надіслано'],
  !sent && told != null && [`👁 ${told}`, '— стільки студент бачить зараз'], WISH[wish]].filter(Boolean)
export const GAME_COLS = [
  C('gname', 'text', 'Назва гри', '🕹 Гра', (s) => s.game.title, 'Назва гри студента з «Моєї гри»; клік — його сторінка',
    { link: (s) => s.game.id && `/students/${s.nick}` }),
  // how far the game's description has got (T315 §10): what deadline 2 and lab 3 ask for
  C('gfill', 'enum', 'Опис гри', '📖 Заповнено', filled, 'Наскільки заповнено опис гри: є сутності, вікна й правила; почато; лише назва; '
    + 'гри нема. Під значком — скільки чого', { fam: 'gfill', options: FILL, sub: (s) => (parts(s).some(Boolean) ? `🧩${parts(s)[0]} 🪟${parts(s)[1]} ⚡${parts(s)[2]}` : '') }),
  C('gents', 'number', 'Сутностей', '🧩 Сутностей', (s) => s.game.entities, 'Скільки сутностей описано в грі', { fam: 'gfill' }),
  C('gwins', 'number', 'Вікон', '🪟 Вікон', (s) => s.game.windows, 'Скільки вікон описано в грі', { fam: 'gfill' }),
  C('grules', 'number', 'Правил', '⚡ Правил', (s) => s.game.rules, 'Скільки правил описано в грі', { fam: 'gfill' }),
  C('glevels', 'number', 'Рівнів', '🗺 Рівнів', (s) => s.game.levels, 'Скільки рівнів описано в грі', { fam: 'gfill' }),
  // the videos of «Супровід» (T318): a demo for labs 3 and 4, the defenses — the mark is the teacher's word, the link opens it
  ...[3, 4].map((n) => videoCol(`demo${n}`, `Демо до лаби ${n}`, `🎬 Демо ${n}`, n, `Демо-відео до лаби ${n} у «Супроводі»: прийнято, чекає слова, `
    + 'повернуто чи обовʼязкове й ще нема; під значком — коли надіслано (🕒 — після строку); клік — відео')),
  ...[1, 2].map((n) => videoCol(`defense${n}`, `Відео-захист ${n}`, `📼 Відео ${n}`, 0, `Відео-захист ${n} у «Супроводі»: стан і коли надіслано; клік — відео`)),
  C('claims', 'number', 'Заявок', '📋 Заявок', (s) => s.game.claims, 'Скільки заявок на картки студент подав у «Моїй грі»', { fam: 'claims' }),
  C('waiting', 'number', 'Заявок чекають', '🕰 Чекають', (s) => s.game.waiting, 'Скільки заявок ще чекають слова викладача', { fam: 'claims' }),
  C('coins', 'text', 'Монетки', '🪙 Монетки', (s) => coins(s.game.coins), 'Монетки за поданими заявками, за видами; скільки з них зараховано — у «☘️ Зараховано»', { fam: 'coins' }),
  C('wood', 'number', 'Заявлено, ☘️', '☘️ Заявлено', (s) => s.game.wood_claimed, 'Скільки зелених монеток студент просить заявками', { fam: 'coins' }),
  C('wood_ok', 'number', 'Зараховано, ☘️', '☘️ Зараховано', (s) => s.game.wood_accepted, 'Скільки зелених монеток зарахував викладач', { fam: 'coins' }),
  C('est', 'number', 'Орієнтовна оцінка за монетками', '🧮 Орієнтовно', (s) => est(s).value,
    'Оцінка, до якої ведуть монетки: усе заявлене, із запитами, за шкалою «Балів» — як «оцінка зараз» у «Моїй грі»; у межах, які відкриває '
    + 'шлях захисту: без захисту — до 69, записом — до 79, онлайн чи наживо — до 100. Монетки ведуть вище — число без стелі сіре, а стеля, тобто діюча оцінка, — жирним під ним. '
    + 'Під числом — за вже зарахованим, коли щось зараховано; менше 60 — ще не оцінка, без монеток — порожньо',
    { fam: 'coins', sum: false, paint: 'grade', show: (v, s) => est(s).bare, moot: (s) => est(s).over, sub: (s) => est(s).sub, hint: (s) => est(s).hint }),
  // the grade after a defense (T441): the teacher's newest word — final or not, sent or not, the student's answer
  C('grade', 'number', 'Оцінка після захисту', '🎖 Оцінка', (s) => s.grade?.value ?? undefined, 'Оцінка викладача після захисту; під числом: '
    + '🔒 остаточна чи ⏫ може зрости; ✉️ надіслано студентові чи ✏️ ще не надіслано (👁 N — студент бачить попередню оцінку N); відповідь студента: '
    + '🆗 влаштовує, ⬆️ покращує. Клік — сторінка захисту', { fam: 'grade', src: 'hand', sum: false, paint: 'grade',
    link: (s) => s.grade && `/defenses/${s.grade.defense}`,
    sub: (s) => s.grade && signs(s.grade).map(([sign]) => sign).join(' '), hint: (s) => s.grade && signs(s.grade).map((x) => x.join(' ')).join('\n') }),
]
