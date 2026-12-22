import { fmtWhen } from '@core/labs.js'

// a student's facts across the labs (sites/ods/api/student_facts.py): what the teacher forwarded from their Telegram, the way
// of the defence in one word, why they look lost — the same words as on the python site (T453)
const TG = 'Telegram'
const C = (key, group, type, name, short, get, about, more = {}) => ({ key, group, cat: group, type, name, title: name, short, get, about, ...more })
export const WAY = { online: { emoji: '💻', text: 'онлайн у Zoom', color: 'blue' }, live: { emoji: '🎤', text: 'наживо', color: 'green' },
                     record: { emoji: '🎥', text: 'записом', color: 'blue' }, none: { emoji: '🚫', text: 'без захисту', color: 'gray' } }
const LAB_WAY = (r) => Object.entries(r.variants || {}).filter(([, v]) => v.defended || v.way).sort(([a], [b]) => a - b)
  .map(([n, v]) => `Л${n} ${WAY[v.defended || v.way]?.emoji || ''} ${v.defended ? 'прийнято' : 'намір'}`).join(' · ')

export const FACT_COLS = [
  C('fw.n', TG, 'number', 'Переслано повідомлень', '✉️ Переслано', (r) => r.fw?.n,
    'Скільки повідомлень студента викладач переслав боту з Telegram («Вхідні»)', { fam: 'fw', hint: (r) => r.fw && `останнє повідомлення студента ${fmtWhen(r.fw.sent)}` }),
  C('fw.files', TG, 'number', 'Переслано файлів', '🗂 Файлів', (r) => r.fw?.files,
    'Скільки файлів і посилань на Colab чи Drive було в пересланому', { fam: 'fw' }),
  C('fw.last', TG, 'date', 'Переслано востаннє', '🕓 Востаннє', (r) => r.fw?.last,
    'Коли викладач востаннє переслав боту щось із розмови зі студентом', { fam: 'fw', hint: (r) => r.fw && `останнє повідомлення студента ${fmtWhen(r.fw.sent)}` }),
  C('fw.open', TG, 'number', 'Не розібрано з пересланого', '📬 Не розібрано', (r) => r.fw?.open || null,
    'Переслані файли, посилання й рядки відповідей, що ще не стали здачею лаби й не відкладені у «Вхідних»', { fam: 'fw' }),
  C('way', 'Захист', 'enum', 'Шлях захисту', '🛤 Шлях', (r) => r.way?.value || null,
    'Найсильніший прийнятий захист з усіх лаб; нема — намір студента з «Моєї лаби»',
    { options: WAY, sub: (r) => (r.way?.intent ? 'намір' : ''), dim: (r) => !!r.way?.intent, hint: LAB_WAY }),
  C('lost', 'Профіль', 'bool', 'Загубився', '🧭 Загубився', (r) => !!r.lost?.length,
    'Не заходив на сайт, або нема бота й жодної здачі, або нічого нового понад 21 день; причина — у підказці',
    { mark: '🧭', tone: 'orange', hint: (r) => r.lost?.join('\n') }),
]
