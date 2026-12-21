import { fmtWhen, labName } from '@core/labs.js'

import { FACT_COLS } from './factCols.js'

// the site's part of a student's row (routes/student_variants.py → `variants`: lab n → the card): columns of /table and of /students
const LABS = [1, 2, 3, 4, 5]  // as LABS in site.js, which imports this file
const ANSWERS = { all: { emoji: '✅', text: 'усі відповіді правильні', color: 'green' }, some: { emoji: '🟡', text: 'частина правильна', color: 'yellow' },
                  none: { emoji: '❌', text: 'жодної правильної', color: 'red' } }
const right = (v) => (!v?.attempts ? null : v.ok === v.total ? 'all' : v.ok ? 'some' : 'none')  // no line handed in — nothing to say
const WAYS = { none: { emoji: '🚫', text: 'без захисту', color: 'gray' }, record: { emoji: '🎥', text: 'записом', color: 'blue' },
               live: { emoji: '🎤', text: 'наживо', color: 'green' } }
const VIA = { site: { emoji: '🌐', text: 'на сайті', color: 'green' }, telegram: { emoji: '✈️', text: 'з Telegram', color: 'blue' } }
const DEFENDED = { record: WAYS.record, live: WAYS.live }

// a lab's columns stand in its band next to the platform's, and a view says them of «this lab»: lab.vid → lab3.vid;
// `about` — what a column means and where it comes from, one line (T453)
function lab(n) {
  const g = labName(n)
  const v = (r) => r.variants[n]
  const L = (key, type, name, short, get, more = {}) => ({ key: `lab${n}.${key}`, type, name, title: `${g}: ${name.toLowerCase()}`, short, get,
    group: g, cat: 'Лаба', lab: n, ...more })
  return [
    L('vid', 'text', 'Варіант', '🎴', (r) => v(r)?.vid, { fam: 'variant', link: (r) => v(r) && `/labs/${n}/results/${v(r).vid}`,  // the teacher's desk for this work
      hint: (r) => v(r)?.assigned_at && `картку взято ${fmtWhen(v(r).assigned_at)}`, about: 'Картка лаби, закріплена за студентом; клік — його робота на «Результатах»' }),
    L('ok', 'enum', 'Відповіді', '🎯', (r) => right(v(r)), { fam: 'variant', options: ANSWERS, sub: (r) => (right(v(r)) ? `${v(r).ok}/${v(r).total}` : ''),
      about: 'Скільки відповідей рядка правильні за ключем картки — з останньої здачі рядка' }),
    L('tries', 'number', 'Спроб', '🔁', (r) => v(r)?.attempts, { fam: 'variant', about: 'Скільки разів студент здавав рядок відповідей' }),
    L('checked', 'date', 'Здано', '📨', (r) => v(r)?.checked_at, { fam: 'variant', title: `${g}: коли перевірено останній рядок`,
      about: 'Коли сайт перевірив останній рядок відповідей' }),
    L('nb', 'link', 'Ноутбук', '📓', (r) => v(r)?.notebook, { fam: 'variant', about: 'Посилання на Colab чи Drive, яке студент зберіг на «Моїй лабі»' }),
    L('file', 'date', 'Файл', '📎', (r) => v(r)?.file_at, { fam: 'variant', title: `${g}: коли завантажено останню версію ноутбука`,
      sub: (r) => (v(r)?.files > 1 ? `версій ${v(r).files}` : ''), about: 'Коли прийшла остання версія ноутбука: з сайту — час завантаження, з Telegram — час повідомлення' }),
    L('via', 'enum', 'Як здано', '📥 Канал', (r) => v(r)?.via, { fam: 'variant', options: VIA, title: `${g}: як прийшла остання версія ноутбука`,
      about: 'Остання версія ноутбука: студент завантажив на сайт або викладач переніс із Telegram (переслав боту)' }),
    L('late_days', 'number', 'Запізнення, днів', '🐢 Днів пізно', (r) => v(r)?.late_days, { fam: 'variant', sum: false,
      sub: (r) => (v(r)?.late_open ? 'не здано' : ''), title: `${g}: на скільки днів пізніше за строк`,
      about: 'Днів від строку студента (з подовженням) до першої здачі після нього; порожньо — вчасно або строку нема; «не здано» — дні до сьогодні' }),
    // what the rules of the lab give for this work: the hint is never the mark (sum: false — a total of hints says nothing)
    L('work', 'number', 'Рівень роботи', '🪜', (r) => v(r)?.work, { fam: 'points', sum: false, title: `${g}: якого рівня сягає сама робота`,
      about: 'Якого рівня сягає робота за правилами лаби: відповіді, ноутбук, зірочки' }),
    L('hint', 'number', 'Підказка', '💡', (r) => v(r)?.hint, { fam: 'points', sum: false, title: `${g}: підказка оцінки — рівень роботи й форма захисту`,
      about: 'Підказка оцінки: рівень роботи, обмежений формою захисту; не оцінка' }),
    L('way', 'enum', 'Захист', '🎓', (r) => v(r)?.defended || v(r)?.way || null, { fam: 'points', options: WAYS,
      sub: (r) => (v(r)?.defended ? 'прийнято' : v(r)?.way ? 'намір' : ''), about: 'Захист, прийнятий викладачем, а без нього — форма, яку студент обрав на «Моїй лабі»' }),
    L('defended', 'enum', 'Захист прийнято', '🛡 Прийнято', (r) => v(r)?.defended || null, { fam: 'defence', options: DEFENDED,
      sub: (r) => v(r)?.defended_at && { at: v(r).defended_at }, about: 'Захист, який прийняв викладач на «Результатах»: записом чи наживо' }),
    L('defended_at', 'date', 'Дата захисту', '🗓 Захищено', (r) => v(r)?.defended_at, { fam: 'defence',
      about: 'Коли прийнято захист: день, коли викладач уперше його поставив, або виправлений ним на «Результатах»' }),
    L('video', 'link', 'Запис захисту', '📹 Запис', (r) => v(r)?.video, { fam: 'defence',
      about: 'Посилання на запис, яке студент дав на «Моїй лабі»; відео, надіслане в Telegram, тут не видно' }),
    L('stars', 'number', 'Зірочок', '⭐', (r) => v(r)?.stars, { fam: 'points', sum: false, sub: (r) => (v(r)?.stars_file && v(r).stars ? 'з файла' : ''),
      title: `${g}: зірочки, що враховуються — слово викладача, а без нього — з файла`, about: 'Зірочки: слово викладача, а без нього — скільки їх у файлі' }),
    L('points', 'number', 'Бали', '💯', (r) => v(r)?.points, { fam: 'points', hint: (r) => v(r)?.note, about: 'Бали за лабу, які поставив викладач (0–20)' }),
    L('pnote', 'text', 'Нотатка до балів', '🗒', (r) => v(r)?.note, { fam: 'points', about: 'Нотатка викладача до балів' }),
  ]
}
export const TABLE_COLS = [...LABS.flatMap(lab), ...FACT_COLS]

// /students: a lab a word — the points, else the answers right, else just the card: «Л1 14б · Л2 2/3 · Л3 🎴»
const word = (n, v) => `Л${n} ${v.points !== null ?`${v.points}б` : v.attempts ? `${v.ok}/${v.total}` : '🎴'}`
const held = (s) => Object.entries(s.variants || {}).sort(([a], [b]) => a - b)  // the teacher's rows carry them, a student's do not
export const STUDENT_COLS = [{ title: 'Лаби', text: (s) => held(s).map(([n, v]) => word(n, v)).join(' · '),
                               to: (s) => `/labs/${held(s).at(-1)?.[0]}/results` }]
export const FACETS = [
  { key: 'card', text: '🎴 картка', title: 'Взяв картку хоч однієї лаби', has: (s) => held(s).length },
  { key: 'line', text: '📨 рядок', title: 'Здав рядок відповідей хоч однієї лаби', has: (s) => held(s).some(([, v]) => v.attempts) },
]
