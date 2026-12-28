// the grade for the labs in words (T545): the rows of its count and what a defense would change. The numbers come counted
// (app/api/labs_grade.py); one whose facts moved on since comes without the rows
const WAY = { demo: 'лише демка', async: 'асинхронний', online: 'онлайн' }
export const signed = (n) => (n < 0 ? `−${-n}` : n ? `+${n}` : '0')

// why the grade did not move by the whole balance
function held(g) {
  const moved = g.count - g.base
  if (moved === g.balance) return ''
  if (g.balance > 0) return 'більше 100 не буває'
  if (g.defended) return 'оцінку після захисту мінус не зменшує'
  return g.count === 60 ? 'нижче 60 не опускається' : 'мінус покрив запас монеток'
}

function dues(g) {
  const n = g.missed.length, late = n && `пропущено: ${n > 1 ? 'лаби' : 'лаба'} ${g.missed.join(', ')}`
  return [`вчасно ${4 - n} з 4`, late, held(g)].filter(Boolean).join(' · ')
}

// → [{ icon, name, say, value }], the last one before the grade itself
export function rowsOf(g) {
  const word = g.word && { icon: '✍️', name: 'Слово викладача', say: '', value: g.grade }
  if (g.base === undefined) return [word].filter(Boolean)
  const from = g.defended ? [{ icon: '🎓', name: g.way === 'online' ? 'Після онлайн-захисту' : 'Після захисту', say: 'оцінка викладача', value: g.base }]
    : [{ icon: '🪙', name: 'Монетки', say: 'заявлене у «Моїй грі»', value: g.coins },
      { icon: '🎓', name: 'Захист', say: `${WAY[g.way] || 'захист'} · ${g.cap < 100 ? `стеля ${g.cap}` : 'без стелі'}`, value: g.base }]
  return [...from, { icon: '⏱', name: 'Дедлайни', say: dues(g), value: signed(g.balance) }, word].filter(Boolean)
}

const WITH = { async: 'З асинхронним захистом, якщо надішлеш', online: 'З онлайн-захистом, якщо відбудеться' }
export const waysOf = (g) => (g.ways.length ? [{ say: 'Зараз, без захисту', grade: g.grade }, ...g.ways.map((w) => ({ say: WITH[w.way], grade: `до ${w.grade}` }))] : [])
// no defense, and one would not lift the number: the coins hold it, not the ceiling
export const stuckOf = (g) => g.base !== undefined && !g.defended && !g.word && g.way === 'demo' && !g.ways.length
