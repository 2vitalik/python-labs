import { reactive } from 'vue'

// one quiet line over the page's foot (T460 §6): what was just done to a view and a way to take it back — «в архіві ·
// повернути», «у папці „Чернетки“ · на вкладки». ViewNotice.vue shows it for some seconds
export const notice = reactive({ text: '', act: '', run: null, at: 0 })
export const say = (text, act = '', run = null) => Object.assign(notice, { text, act, run, at: Date.now() })
export const hush = () => Object.assign(notice, { text: '', act: '', run: null })
