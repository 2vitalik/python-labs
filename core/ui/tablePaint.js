import { numberOf } from './table.js'

// a number's colour by what it means: a grade, missed deadlines, points lost, a move up or down (tablePaint.css). Put by hand until the table has
// settings of its own for this (Vitalik, 28.12)
const RULES = {
  grade: (n) => (n >= 90 ? 'top' : n >= 75 ? 'good' : n > 60 ? 'pass' : n === 60 ? 'edge' : ''),
  miss: (n) => (n >= 2 ? 'bad' : n === 1 ? 'warn' : n === 0 ? 'nil' : ''),
  loss: (n) => (n < 0 ? 'bad' : n === 0 ? 'nil' : ''),
  move: (n) => (n > 0 ? 'top' : n < 0 ? 'bad' : 'nil'),
}
// the teacher's own fields that a script keeps, by their keys (.dev/.drafts/T530/push.py)
const OWN = [[/^dl-(grade|bare)|^fin-/, 'grade'], [/^dl-n(-soft)?$/, 'miss'], [/^dl-delta/, 'loss']]
const ruleOf = (col) => col.paint || OWN.find(([key]) => key.test(col.field?.key || ''))?.[1]

export function paint(col, value) {
  const n = numberOf(value), rule = RULES[ruleOf(col)]
  const name = n !== null && rule ? rule(n) : ''
  return name && `paint-${name}`
}
