import { reactive } from 'vue'

// one quiet line over the page's foot (T460 §6): what was just done to a view and a way to take it back — «в архіві ·
// повернути», «у папці „Чернетки“ · на вкладки». ViewNotice.vue shows it for `ms`: a line that waits for a decision asks for more
export const notice = reactive({ text: '', act: '', run: null, ms: 0, at: 0 })
export const say = (text, act = '', run = null, ms = 9000) => Object.assign(notice, { text, act, run, ms, at: Date.now() })
export const hush = () => Object.assign(notice, { text: '', act: '', run: null })
