import { EXT } from '@core/tableColsLab.js'

import { PLANS } from './defensePlan.js'

// /table: a student's defense and chat as facts (T459) — the row's def, queue, way, lost, msg (app/api/facts*.py, the teacher's
// eyes only). The way, «загубився» and their words are the same as on the ods site (sites/ods/vue/src/factCols.js, T453)
const D = 'Захист'
const TG = 'Telegram'
export const WAY = { online: { emoji: '💻', text: 'онлайн у Zoom', color: 'blue' }, live: { emoji: '🎤', text: 'наживо', color: 'green' },
              record: { emoji: '🎥', text: 'записом', color: 'blue' }, none: { emoji: '🚫', text: 'без захисту', color: 'gray' } }
const KIND = { ...WAY, none: { emoji: '∅', text: 'ще не захищався', color: 'gray' } }
const PLAN = Object.fromEntries(PLANS.map((p) => [p.id, { emoji: p.icon, text: p.word }]))
const QUEUE = { waits: 'чекає', goes: 'захищається', missed: 'день минув, захисту нема' }
const GAP = { yes: { emoji: '📜', text: 'так: є рядки до привʼязки бота', color: 'green' },
              unseen: { emoji: '🕳', text: 'не видно: бот привʼязаний, раніших рядків нема', color: 'yellow' } }
const hour = (h) => `${String(Math.floor(h) % 24).padStart(2, '0')}:${String(Math.round((h % 1) * 60)).padStart(2, '0')}`
const day = (iso) => new Date(iso).toLocaleDateString('uk-UA', { day: 'numeric', month: 'long' })
const clock = (iso) => new Date(iso).toLocaleTimeString('uk-UA', { hour: '2-digit', minute: '2-digit' })
const hm = (min) => `${Math.floor(min / 60)}:${String(min % 60).padStart(2, '0')}`  // 88 → «1:28»
// «12 грудня, 18:05–19:33 · 1:28»; one that ended on another day names that day too
const talk = ({ at, end, min }) => `${day(at)}, ${clock(at)}–${day(end) === day(at) ? '' : `${day(end)}, `}${clock(end)} · ${hm(min)}`
const whence = (s) => ({ queue: s.queue && `записаний у чергу на ${day(s.queue.day)}`, plan: `план у «Моїй грі»: ${PLAN[s.game?.defense]?.text}`,
                         def: s.def?.n > 1 && `захистів: ${s.def.n}` }[s.way?.from] || '')
const intent = (s) => !!(s.way?.from && !s.way.fact)  // no defense yet: the way is what the student means to do
// the async defense moved for a student (/due a, T512): as a lab's «Подовження», and «лише просив» is a state too
const DUE = { ...EXT, asked: { emoji: '🙋', text: 'просив, не подовжено', color: 'gray' } }
const due = (s) => (s.defdue?.until ? 'until' : s.defdue?.open ? 'open' : s.defdue?.asked ? 'asked' : null)

const C = (key, group, type, name, short, get, about, more = {}) => ({ key, group, cat: group, type, name, title: name, short, get, about, ...more })
export const FACT_COLS = [
  C('way', D, 'enum', 'Шлях захисту', '🛤 Шлях', (s) => s.way?.word,
    'Як студент захистився; факту нема — намір: запис у черзі чи план у «Моїй грі»', { options: WAY, sub: (s) => (intent(s) ? 'намір' : ''), dim: intent, hint: whence }),
  C('def.kind', D, 'enum', 'Вид захисту', '🛡 Вид', (s) => s.def?.kind,
    'Останній завершений захист: онлайн, наживо на парі (якщо внесено на сайт) чи відео-захист з посиланням', { fam: 'def', options: KIND }),
  C('def.at', D, 'date', 'Дата захисту', '🛡 Коли', (s) => s.def?.at,
    'Коли почався останній завершений захист або прийшло перше посилання на відео-захист', { fam: 'def' }),
  C('def.n', D, 'number', 'Захистів', '🛡 Скільки', (s) => s.def?.n || null,
    'Скільки завершених захистів: онлайн, наживо й відео-захистів з посиланням', { fam: 'def' }),
  C('def.time', D, 'number', 'Тривалість захистів', '🛡 Час', (s) => s.def?.time,
    'Скільки разом тривали завершені захисти онлайн і наживо, г:хх; відео-захист не рахується, кожен захист — у підказці. Фільтр — у хвилинах',
    { fam: 'def', show: hm, hint: (s) => s.def?.times?.map(talk).join('\n') }),
  C('queue', D, 'date', 'Запис у черзі', '🚶 Черга', (s) => s.queue?.day,
    'День, на який студент записаний у чергу на захист, і стан запису: чекає, захищається чи день минув',
    { sub: (s) => QUEUE[s.queue?.state] || '', hint: (s) => s.queue?.at != null && `викладач розраховує на ${hour(s.queue.at)}` }),
  C('plan', D, 'enum', 'План захисту', '🗒 План', (s) => s.game?.defense || null,
    'Що студент обрав у «Моїй грі»: онлайн, асинхронний (відео) чи лише демку; порожньо — ще не обрав', { options: PLAN }),
  C('defdue', D, 'enum', 'Подовження асинхронного захисту', '🔵 Подовження', due,
    'Слово викладача про асинхронний захист студента (/due a в боті): подовжено до дати (під значком), без дати або студент лише просив; причина — у підказці',
    { options: DUE, sub: (s) => (s.defdue?.until ? { at: s.defdue.until } : s.defdue?.asked_for || ''), hint: (s) => s.defdue?.reason && `💬 ${s.defdue.reason}` }),
  C('lost', 'Профіль', 'bool', 'Загубився', '🧭 Загубився', (s) => !!s.lost,
    'Захисту нема, і студент не заходив на сайт, або без бота, GitHub і гри, або нічого нового понад 21 день (візит, коміт, повідомлення); причина — у підказці',
    { mark: '🧭', tone: 'orange', sub: (s) => s.lost?.last && { pre: 'дія ', at: s.lost.last }, hint: (s) => s.lost?.why.join('\n') }),
  C('msg.n', TG, 'number', 'Повідомлень', '💬 Скільки', (s) => s.msg?.n || null,
    'Скільки повідомлень студента в Telegram знає сайт: з чату через Chat Automation і вставлені руками', { fam: 'msg' }),
  C('msg.first', TG, 'date', 'Перше повідомлення', '💬 Перше', (s) => s.msg?.first, 'Коли студент написав уперше — з того, що знає сайт', { fam: 'msg' }),
  C('msg.last', TG, 'date', 'Останнє повідомлення', '💬 Останнє', (s) => s.msg?.last,
    'Коли студент написав востаннє; пізніше за галочку «оброблено» — є нове', { fam: 'msg', age: 'fresh' }),
  C('msg.gap', TG, 'enum', 'Листування до бота', '💬 До бота', (s) => s.msg?.gap || null,
    '«Так» — є рядки, раніші за привʼязку бота; «не видно» — бот привʼязаний, а раніших рядків нема: давнє листування можна вставити', { fam: 'msg', options: GAP }),
]
