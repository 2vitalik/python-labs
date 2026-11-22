import { item, maze, rule } from './aiMockData.js'
import { myParts } from './myGame.js'

// the second round of the maze for aiMock.js (T392): the game has «Гравець» (5 lives), «Стіна», «Фініш», «Портал» already.
// Step 1 — the outline with a doubtful line, a line of what was not said, the changes and the plans, three questions;
// step 2 — the proposals with every new field, and (T400) the operations on what the game has: a value changed, a menu item
// renamed, a rule replaced, an entity removed with what goes with it, one the game has already. «показати →» goes to the
// stand's real parts when the game has them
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
- **Гравець** — життя: у грі 5, тепер 3
- **Портал** — прибрати
- **Головне меню** — пункт «Вийти» тепер зветься «Вихід»

## Плани
- Туман війни
- Збереження — можливо`
export const QUESTIONS = [
  { key: 'q1', kind: 'contradiction', topic: '', text: 'Кажан забирає одне життя чи одразу поразка?', quote: 'Хоча ні, кажан одразу вбиває',
    options: ['Мінус одне життя', 'Одразу поразка'], line: 'Коли Кажан ловить Гравця, то мінус життя або одразу поразка (?)', answer: '', skip: '' },
  { key: 'q2', kind: 'same', topic: '', text: '«Вихід» — це той самий «Фініш», що вже є в грі?', quote: 'зайшов у вихід — перемога',
    options: ['Так, це воно', 'Ні, це інше'], line: '', answer: '', skip: '' },
  { key: 'q3', kind: 'missing', topic: 'effect', text: 'Що стається, коли камінь влучає в кажана?', quote: 'Гравець може кинути камінь',
    options: [], line: 'Коли Камінь влучає в Кажана — не сказано', answer: '', skip: '' },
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
const op = (key, data, quote, more = {}) => item(key, 'op', { part: '', key: '', label: '', was: '', now: '', gone: [], lost: {}, back: false, ...data }, quote,
  { on: '', differs: [], like: null, loose: false, ...more })
// contract 2 of T400, one of each act; words with «інакше» make aiMock.js find the game changed, with «запізно» — refuse the way back
const ops = (pl, portal, menu, wall) => [
  op('x1', { act: 'set', what: 'entity', ref: pl.id, title: 'Гравець', part: 'stat', key: 'lives', label: 'Життя', was: '5', now: '3' },
    'Гравець — життя: у грі 5, тепер 3 (інакше)', { made: pl.ref }),
  op('x2', { act: 'rename', what: 'window', ref: menu.id, title: 'Головне меню', part: 'item', key: 'Вийти', label: 'пункт меню', was: 'Вийти', now: 'Вихід' },
    'Головне меню — пункт «Вийти» тепер зветься «Вихід» (запізно)', { made: menu.ref }),
  op('x3', { act: 'replace', what: 'rule', ref: '', title: 'П2', was: 'КОЛИ Гравець стає на Ключ → ТО зникає Ключ · ключів +1',
    now: 'КОЛИ Гравець стає на Ключ → ТО зникає Ключ · ключів +1 · очки +10',
    rule: rule({ kind: 'enter', a: 'Гравець', b: 'Ключ' }, [{ kind: 'disappear', a: '@b' }, { kind: 'counter', name: 'ключів', n: 1 }, { kind: 'score', n: 10 }]) },
  'за ключ тепер ще й 10 очок', { made: 'rules', needs: ['e3'] }),
  op('x4', { act: 'remove', what: 'entity', ref: portal.id, title: 'Портал',
    gone: [{ ref: 'rules', text: 'П3: КОЛИ Гравець стає на Портал → ТО телепорт на парний Портал' }, { ref: 'zone-game-logic', text: 'картка «Телепорти»', accepted: true },
      { ref: 'zone-game-logic', text: 'картка «Парні портали»' }], lost: { rules: 1, claims: 2, accepted: 1, shots: 1 } },
  'Портал — прибрати', { made: portal.ref }),
  op('x5', { act: 'set', what: 'entity', ref: wall.id, title: 'Стіна', part: 'description', label: 'опис', was: 'Через неї не пройти', now: 'Через неї не пройти' },
    'через стіну не пройти', { made: wall.ref, state: 'exists', hint: 'у грі вже так' }),
  op('x6', { act: 'remove', what: 'entity', ref: pl.id, title: 'Гравець', part: 'state', key: 'оглушений', label: 'стан', was: 'оглушений' },
    'оглушення я прибрав', { made: pl.ref, loose: true, hint: 'цей стан називають правила: 2 — вони лишаться, перевір їх' }),
  op('x7', { act: 'set', what: 'entity', ref: pl.id, title: 'Гравець', part: 'stat', key: 'speed', label: 'Швидкість', was: '1 кл/тік', now: '2 кл/тік' },
    'гравець тепер ходить удвічі швидше', { made: pl.ref }),
  // a change that takes an accepted card with it; a menu item that waits for a window of this very answer
  op('x8', { act: 'set', what: 'field', ref: '', title: 'Поле', part: 'prop', key: 'grid', label: 'Сітка', was: 'квадратна', now: 'шестикутна',
    gone: [{ ref: 'zone-game-logic', text: 'картка «Квадратна сітка»', accepted: true }], lost: { claims: 1, accepted: 1 } },
  'поле тепер із шестикутників', { made: 'field' }),
  op('x9', { act: 'set', what: 'window', ref: menu.id, title: 'Головне меню', part: 'item', key: 'Грати', label: 'пункт меню', was: 'веде на «Гра»', now: 'веде на «Вибір рівня»' },
    'Грати тепер веде на вибір рівня', { made: menu.ref, needs: ['w4'] }),
  op('x10', { act: 'rename', what: 'entity', ref: pl.id, title: 'Гравець', part: 'state', key: 'звичайний', label: 'стан', was: 'звичайний', now: 'спокійний' },
    'стан «звичайний» тепер зветься «спокійний»', { made: pl.ref, hint: 'слово зміниться і в правилах: 2' }),
  op('x11', { act: 'remove', what: 'rule', ref: '', title: 'П1', was: 'КОЛИ Гравець стає на Фініш → ТО перемога · вікно «Перемога»',
    gone: [{ ref: 'zone-game-logic', text: 'картка «Дійти до фінішу»', accepted: true }], lost: { claims: 1, accepted: 1 } },
  'перемоги на фініші більше нема', { made: 'rules' }),
]

export function round2(id, text) {
  const d = maze(id, text)
  const by = (k) => d.items.find((x) => x.key === k)
  const pl = at('Гравець', 'entities')
  by('f').differs = ['Розмір: у грі 20×15, тут 17×7']
  Object.assign(by('e1'), { on: pl.id, made: pl.ref, hint: 'уже є в грі — додасться лише нове',
    data: { title: 'Гравець', role: 'player', description: 'Ходить стрілками на одну клітинку за раз', states: ['звичайний', 'невразливий'] },
    quote: 'після удару він кілька секунд невразливий' })
  by('e2').made = at('Стіна', 'entities').ref
  by('e5').like = { ref: at('Фініш', 'entities').ref, title: 'Фініш' }
  Object.assign(by('r4'), { loose: true, quote: 'Коли всі ключі зібрано, вихід відчиняється' })
  Object.assign(by('u1').data, { kind: 'plan', why: 'це план — додаси, коли зробиш' })
  d.items.push(item('e7', 'entity', { title: 'Кажан', role: 'enemy', description: 'Ловить гравця' }, 'Ще є кажан: коли ловить гравця, мінус життя'),
    item('r6', 'rule', rule({ kind: 'contact', a: 'Кажан', b: 'Гравець' }, [{ kind: 'lives', n: -1 }]), 'коли ловить гравця, мінус життя', { needs: ['e7'] }),
    item('w4', 'window', { title: 'Вибір рівня', task: 'level-select', description: 'Список рівнів' }, 'спершу вибір рівня'),
    item('u2', 'unknown', { kind: 'change', why: 'тип сутності помічник не змінює — зміни сам на картці «Стіна»', candidates: [] }, 'Стіна тепер не просто стіна, а пастка'),
    ...ops(pl, at('Портал', 'entities'), at('Головне меню', 'windows'), at('Стіна', 'entities')))
  return d
}
