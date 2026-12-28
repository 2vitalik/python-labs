import { fmtWhen } from './labs.js'
import { site } from './site.js'

// a column of /table (T240, T315 §3, T470 §1): key · type (table.js knows how each filters, sorts, sums) · name (one to three
// words) · short («значок слово»: the header) · get(row) · about (what it means and where it comes from) · group (the band
// above its header: «Лаба 2») · cat (its section of the catalog) · fam (like columns share a line of the catalog, the first
// leads) · src (auto · hand · ai) · title (the full name, for a hover)
export const col = (key, cat, type, name, short, get, about, more = {}) => ({ key, group: cat, cat, type, name, title: name, short, get, about, ...more })
const P = 'Профіль'
const R = 'Репозиторій'
export const REG = { full: { emoji: '✅', text: 'усе: сайт, бот, GitHub', color: 'green' }, part: { emoji: '🟡', text: 'частина', color: 'yellow' }, none: { emoji: '❌', text: 'нічого', color: 'red' } }
export const REPO = { ok: { emoji: '🟢', text: 'клоновано, доступ є', color: 'green' }, err: { emoji: '⚠️', text: 'нема доступу', color: 'red' }, new: { emoji: '🐙', text: 'ще не тягнули' } }

// registered everywhere (the first deadline's bar): the site, the bot, a GitHub link where labs are repositories — and what is missing
const STEPS = () => [['🔑', (r) => r.seen], ['🤖', (r) => r.tg_linked], ...(site.repos ? [['🐙', (r) => !!r.github]] : [])]
const missing = (r) => STEPS().filter(([, f]) => !f(r)).map(([e]) => e)
const reg = (r) => { const n = missing(r).length; return !n ? 'full' : n === STEPS().length ? 'none' : 'part' }
const regWhat = () => (site.repos ? 'сайт, бот, GitHub' : 'сайт, бот')

export const profile = () => [
  col('reg', P, 'enum', 'Реєстрація', '🎫 Реєстрація', reg,
    `Чи пройдено кроки старту: зайшов на сайт, привʼязав бота${site.repos ? ', дав GitHub' : ''}; під значком — чого бракує`,
    { title: `Реєстрація: ${regWhat()}`, options: { ...REG, full: { ...REG.full, text: `усе: ${regWhat()}` } }, sub: (r) => (reg(r) === 'part' ? `без ${missing(r).join(' ')}` : '') }),
  col('group', P, 'text', 'Група', '👥 Група', (r) => r.group, 'Академічна група з профілю', { fam: 'who' }),
  col('fio', P, 'bool', 'ПІБ заповнено', '🪪 ПІБ', (r) => r.fio, 'Чи вписані в профілі прізвище й імʼя; без них у списках стоїть нік', { fam: 'who' }),
  col('email', P, 'text', 'Пошта', '📧 Пошта', (r) => r.email, 'Пошта, з якою студент входить на сайт', { fam: 'who', wide: true }),
  col('seen', P, 'bool', 'Заходив на сайт', '🔑 Заходив', (r) => r.seen, 'Чи входив на сайт хоч раз; перший вхід — у підказці',
    { fam: 'site', hint: (r) => r.seen_at && `перший вхід ${fmtWhen(r.seen_at)}` }),
  col('last', P, 'date', 'Останній візит', '👁 Візит', (r) => r.last_seen_at, 'Коли востаннє відкривав сайт', { fam: 'site', age: 'fresh' }),
  col('bot', P, 'bool', 'Бот привʼязаний', '🤖 Бот', (r) => r.tg_linked,
    'Чи привʼязав Telegram-бота — через нього йдуть нагадування й опитування; з якого дня — у підказці; 🚫 — не привʼязав',
    { fam: 'tg', no: { mark: '🚫', hint: 'бот не привʼязаний' }, hint: (r) => r.tg_linked_at && `з ${fmtWhen(r.tg_linked_at, true)}` }),
  col('tg', P, 'text', 'Чат у Telegram', '✈️ Чат', (r) => r.tg_username, 'Значок — у студента є нік у Telegram, який бачить бот; нік — у підказці, клік відкриває чат',
    { fam: 'tg', logo: 'tg', show: (nick) => `@${nick}`, link: (r) => r.tg_username && `https://t.me/${r.tg_username}` }),
  // the lessons with attendance taken (attendance_read.summary): how many the student was at, of how many for the group
  col('att', P, 'number', 'Був на парах', '🎓 Пари', (r) => r.attendance?.seen,
    'На скількох парах з відміченою присутністю був; під числом — зі скількох для його групи',
    { fam: 'att', sub: (r) => (r.attendance?.total ? `з ${r.attendance.total}` : ''), hint: (r) => r.attendance && `разом ${r.attendance.minutes} хв` }),
  col('attlast', P, 'date', 'Остання пара', '🎓 Остання', (r) => r.attendance?.last, 'Дата останньої пари, на якій був', { fam: 'att', age: 'fresh' }),
  col('graces', P, 'number', 'Поблажок', '🤝 Поблажки', (r) => Object.values(r.labs).filter((c) => c.mark?.grace).length || null,
    'Скільки разів строк зараховано «з поблажкою» — з міток лаб'),
]

export const repo = () => [
  col('gh', R, 'link', 'GitHub', '🐙 GitHub', (r) => r.github, 'Посилання на репозиторій з профілю студента', { fam: 'repo' }),
  col('repo', R, 'enum', 'Клон у викладача', '💾 Клон', (r) => (r.repo ? (r.repo.ok ? 'ok' : 'err') : r.github ? 'new' : null),
    'Чи стягнуто репозиторій на ноутбук викладача (bin/repos): доступ є, доступу нема чи ще не тягнули',
    { fam: 'repo', options: REPO, hint: (r) => r.repo?.error || (r.repo && `pull ${fmtWhen(r.repo.pulled_at)}`) }),
  col('commits', R, 'number', 'Комітів усього', '⎇ Комітів', (r) => r.repo?.commits, 'Скільки комітів у репозиторії на момент останнього pull', { fam: 'commits' }),
  col('firstc', R, 'date', 'Перший коміт', '⎇ Перший', (r) => r.repo?.first, 'Дата найпершого коміту в репозиторії', { fam: 'commits' }),
  col('lastc', R, 'date', 'Останній коміт', '⎇ Останній', (r) => r.repo?.last, 'Дата останнього коміту в репозиторії, за всі лаби разом', { fam: 'commits', age: 'fresh' }),
]
