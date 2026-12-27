// Smoke: who a row is, said short (T510) — the group's mark, «Прізвище І.».
// Run: node core/ui/tests/smoke_who.mjs
import { pathToFileURL } from 'node:url'
import { resolve } from 'node:path'

const { groupShorts, nameShorts } = await import(pathToFileURL(resolve(import.meta.dirname, '..', 'tableWho.js')).href)

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }

const marks = (...names) => Object.values(groupShorts(names))
const MAIN = ['ПЗПІ-25-1', 'ПЗПІ-25-2', 'ПЗПІ-25-3']
eq('groups of one start: the last part', marks(...MAIN), ['1', '2', '3'])
eq('a start longer by a letter leaves the letter', marks(...MAIN, 'ПЗПІи-25-1').at(-1), 'и-1')
eq('another year', marks(...MAIN, 'ПЗПІ-24-1').at(-1), '24-1')
eq('another speciality', marks(...MAIN, 'КІУКІ-25-2').at(-1), 'КІУКІ-2')
eq('both differ', marks(...MAIN, 'КІУКІ-24-2').at(-1), 'КІУКІ-24-2')
eq('no hyphen — as it is', marks(...MAIN, 'TEST').at(-1), 'TEST')
eq('the main start is the most groups’, not the first one', marks('ПЗПІ-24-1', ...MAIN), ['24-1', '1', '2', '3'])
eq('a group counts once, however many rows it has', groupShorts(['ПЗПІ-24-1', 'ПЗПІ-24-1', 'ПЗПІ-24-1', 'ПЗПІ-24-1', ...MAIN])['ПЗПІ-24-1'], '24-1')
eq('one group', marks('ПЗПІ-25-3'), ['3'])
eq('two alike — both in full', groupShorts([...MAIN, '3']), { 3: '3', 'ПЗПІ-25-1': '1', 'ПЗПІ-25-2': '2', 'ПЗПІ-25-3': 'ПЗПІ-25-3' })
eq('a start cut shorter — in full', marks(...MAIN, 'ПЗПІ-7').at(-1), 'ПЗПІ-7')
eq('a start longer by a part', marks(...MAIN, 'ПЗПІ-25-3-1').at(-1), '3-1')
eq('rows with no group', [groupShorts(['', ...MAIN])[''], groupShorts(['', ''])[''], marks()], ['', '', []])

const names = (...list) => Object.values(nameShorts(list.map((name, i) => ({ nick: `n${i}`, name }))))
eq('surname and the initial', names('Коваль Андрій', 'Шевченко Олена'), ['Коваль А.', 'Шевченко О.'])
eq('two alike take more of the name', names('Коваль Андрій', 'Коваль Анна'), ['Коваль Анд.', 'Коваль Анн.'])
eq('three alike: each only as much as it needs', names('Коваль Андрій', 'Коваль Анна', 'Коваль Артем', 'Коваль Олег'), ['Коваль Анд.', 'Коваль Анн.', 'Коваль Ар.', 'Коваль О.'])
eq('a whole name has no dot', names('Коваль Анна', 'Коваль Аннабель'), ['Коваль Анна', 'Коваль Аннаб.'])
eq('namesakes in full', names('Коваль Анна', 'Коваль Анна', 'Коваль Анна'), ['Коваль Анна', 'Коваль Анна', 'Коваль Анна'])
eq('three words', names('Коваль Анна Іванівна'), ['Коваль А.'])
eq('one letter of a name is all of it', names('Коваль А', 'Коваль Анна'), ['Коваль А', 'Коваль Ан.'])
eq('one word, spaces around', names('Коваль', ' Коваль  Анна '), ['Коваль', 'Коваль А.'])
eq('no name — the nick', nameShorts([{ nick: 'bob', name: '' }, { nick: 'ann' }]), { bob: 'bob', ann: 'ann' })

console.log(bad ? `${bad} of ${n} failed` : `ok ${n}/${n}`)
process.exit(bad ? 1 : 0)
