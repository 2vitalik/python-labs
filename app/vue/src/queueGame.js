import { COIN_ORDER, COINS } from './catalog.js'
import { gradeText } from './grade.js'

// the teacher's numbers of a turn in the queue (T448, T451): «20,5», coins as «🥇1 🥈3 🥉22» (`only` — some of them), a grade or «—»
export const fmt = (n) => String(+(n || 0).toFixed(1)).replace('.', ',')
export const coins = (of, only = COIN_ORDER) => only.filter((c) => of?.[c]).map((c) => `${COINS[c]}${fmt(of[c])}`).join(' ')
export const num = (v) => (v === null || v === undefined ? '—' : gradeText(v))
