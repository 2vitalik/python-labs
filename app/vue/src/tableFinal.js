// /table, what goes to the record book (T538): the labs, the lecturer's tests (the field `fin-test`) and their mean. The labs —
// the teacher's word by hand (`fin-lab`), else the grade after a defense; one that may still go up is pale, its mean too
const hand = (s) => s.fields['fin-lab'] ?? null
const lab = (s) => hand(s) ?? s.grade?.value ?? null
const test = (s) => s.fields['fin-test'] ?? null
const mean = (s) => (lab(s) === null || test(s) === null ? null : (lab(s) + test(s)) / 2)
const early = (s) => lab(s) !== null && hand(s) === null && !s.grade.final
const whence = (s) => (hand(s) !== null ? ['✍️', 'поставлено вручну'] : early(s) ? ['⏫', 'після захисту, ще може зрости'] : ['🔒', 'після захисту, остаточна'])
const sum = (s) => mean(s) !== null && `лаби ${lab(s)}, тести ${test(s)}: середнє ${mean(s)}`

const C = (key, name, short, get, about, more) => ({ key, type: 'number', name, title: name, short, get, about, fam: 'fin', sum: false, paint: 'grade', dim: early, ...more })
export const FINAL_COLS = [
  C('fin.lab', 'Фінальна оцінка за лаби', '📘 Лаби', lab, 'Оцінка за лабораторні: число з «✍️ Лаби вручну», а без нього — «🎖 Оцінка» після захисту. '
    + 'Під числом — звідки воно: ✍️ вручну, 🔒 остаточна після захисту, ⏫ ще може зрости (тоді бліде)',
    { sub: (s) => (lab(s) === null ? '' : whence(s)[0]), hint: (s) => lab(s) !== null && whence(s)[1] }),
  C('fin', 'Оцінка в заліковку', '📘 Разом', (s) => (mean(s) === null ? null : Math.round(mean(s))), 'Середнє арифметичне фінальної за лаби й тестів '
    + 'лектора, половина — вгору; порожньо, поки нема одного з двох; бліде — оцінка за лаби ще може зрости', { hint: sum }),
]
