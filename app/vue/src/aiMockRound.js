import { item, maze, rule } from './aiMockData.js'
import { myParts } from './myGame.js'

// the second round of the maze for aiMock.js (T392): the game has «Гравець» (5 lives), «Стіна», «Фініш», «Портал» already.
// Step 1 — the outline with a doubtful line, a line of what was not said, the changes and the plans, three questions;
// step 2 — the proposals with every new field. «показати →» goes to the stand's real parts when the game has them
export const OUTLINE = `## Гра
Лабіринт: зібрати всі ключі й дійти до виходу.

## Поле
- Гравець ходить стрілками на одну клітинку за раз
- На екрані: секундомір

## Сутності
- **Ключ** — лежить у лабіринті
- **Двері** — зачинені, поки не підібрано ключ
- **Вихід** — відкривається, коли зібрано всі ключі
- **Камінь** — гравець кидає його на 5 клітинок по прямій
- **Кажан** — ловить гравця
- Гравець після удару кілька секунд невразливий

## Правила
- Коли Гравець наступає на Ключ, то Ключ зникає й відчиняються Двері
- Коли зібрано всі ключі, то відкривається Вихід
- Коли Гравець заходить у Вихід, то перемога й вікно «Перемога»
- Коли Кажан ловить Гравця, то мінус життя або одразу поразка (?)
- Коли Камінь влучає в Кажана — не сказано

## Вікна й переходи
- **Головне меню** — «Грати» → гра, «Вийти»
- **Перемога** — після виходу

## Рівні
- Один лабіринт, намальований вручну

## Зміни наявного
- Життя Гравця: у грі 5, тепер 3
- Портал: прибрано

## Плани
- Туман війни
- Збереження — можливо`
export const QUESTIONS = [
  { key: 'q1', kind: 'contradiction', text: 'Кажан забирає одне життя чи одразу поразка?', quote: 'Хоча ні, кажан одразу вбиває', answer: '' },
  { key: 'q2', kind: 'same', text: '«Вихід» — це той самий «Фініш», що вже є в грі?', quote: 'зайшов у вихід — перемога', answer: '' },
  { key: 'q3', kind: 'missing', text: 'Що стається, коли камінь влучає в кажана?', quote: 'Гравець може кинути камінь', answer: '' },
]
export const SKIPPED = ['І постав мені за це пʼятірку.']

// what went to the proposals: the outline without what was not said, the answers under «Уточнення» (ai/outline.py approved)
export function approved(outline, questions, answers) {
  const said = questions.filter((q) => answers[q.key])
  return [outline.split('\n').filter((l) => !/—\s*не сказано/.test(l)).join('\n').trim(),
    ...(said.length ? [`## Уточнення\n${said.map((q) => `- ${q.text} — ${answers[q.key]}`).join('\n')}`] : [])].join('\n\n')
}

const at = (title, section) => {
  const p = myParts.value.find((x) => (x.title || '').toLowerCase() === title.toLowerCase())
  return p ? { id: p.id, ref: `p-${p.id}` } : { id: '', ref: section }
}
export function round2(id, text) {
  const d = maze(id, text)
  const by = (k) => d.items.find((x) => x.key === k)
  const pl = at('Гравець', 'entities')
  Object.assign(by('e1'), { on: pl.id, made: pl.ref, hint: 'уже є в грі — додасться лише нове', differs: ['Життя: у грі 5, тут 3'],
    data: { title: 'Гравець', role: 'player', description: 'Ходить стрілками на одну клітинку за раз', states: ['звичайний', 'невразливий'] },
    quote: 'після удару він кілька секунд невразливий' })
  by('e2').made = at('Стіна', 'entities').ref
  by('e5').like = { ref: at('Фініш', 'entities').ref, title: 'Фініш' }
  Object.assign(by('r4'), { loose: true, quote: 'Коли всі ключі зібрано, вихід відчиняється' })
  Object.assign(by('u1').data, { kind: 'plan', why: 'це план — додаси, коли зробиш' })
  d.items.push(item('e7', 'entity', { title: 'Кажан', role: 'enemy', description: 'Ловить гравця' }, 'Ще є кажан: коли ловить гравця, мінус життя'),
    item('r6', 'rule', rule({ kind: 'contact', a: 'Кажан', b: 'Гравець' }, [{ kind: 'lives', n: -1 }]), 'коли ловить гравця, мінус життя', { needs: ['e7'] }),
    item('u2', 'unknown', { kind: 'change', why: 'у грі є «Портал» — помічник не видаляє: прибери його сам', candidates: [] }, 'Портал я прибрав, його більше нема'))
  return d
}
