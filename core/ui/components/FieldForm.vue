<script setup>
import { computed, onMounted, reactive, ref, watch } from 'vue'

import { deleteField, postField, putField } from '../api.js'
import { draftOf, dropDraft, keepDraft } from '../fieldDraft.js'
import { vHint } from '../hint.js'
import { parseOption } from '../polls.js'
import { iconTaken } from '../tableCatalog.js'
import { useTable } from '../tableCtx.js'
import { draft, toCell, toForm } from '../tableLook.js'
import FieldCell from './FieldCell.vue'
import FieldDel from './FieldDel.vue'
import FieldMore from './FieldMore.vue'
import FieldType from './FieldType.vue'
import Icon from './Icon.vue'
import Reveal from './Reveal.vue'
import SetupOptions from './SetupOptions.vue'

// a column of one's own (T240, T315 §3, T470 §5), made or changed in place and no bigger than what it edits: the icon, the
// name and the type on one line — an icon another column wears is said under it, saving goes on — what it is on, a choice's
// answers in rows (SetupOptions), a composite's parts (FieldCell), its about and where it stands (FieldMore). A field with
// values keeps its type and what it is on: they stay grey and say why. Esc goes back to the catalog, not out of the panel.
// What is typed and not saved waits (fieldDraft.js) — only «Скасувати» lets it go
// `@saved`, `@deleted` come as props: an answer that finds the form already shut must still reach the view, an emit would not
const props = defineProps({ field: { type: Object, required: true }, locked: Boolean, onSaved: { type: Function, required: true }, onDeleted: { type: Function, required: true } })
const emit = defineEmits(['close'])
const SCOPES = [['student', 'на студента'], ['lab', 'на кожну лабу']]
const WHY = 'У колонці вже є значення — тип і «на що» не змінити; створи нову'
const t = useTable()
const f = props.field
const start = () => ({ title: f.title || '', emoji: f.emoji || '', type: f.type || 'bool', scope: f.scope || 'student', about: f.about || '', watch: f.watch || '',
                        spread: f.key ? f.spread ?? true : false,  // a new one stands only in the view it is added to
                        options: (f.options || []).map((o) => ({ ...o, line: [o.emoji, o.text].filter(Boolean).join(' ') })), cell: toForm(f.cell) })
const form = reactive(draftOf(f) || start())
const asIs = JSON.stringify(start())
const kept = ref(!!draftOf(f))  // the form opened on what was left unsaved
watch(form, () => (JSON.stringify(form) === asIs ? dropDraft(f) : keepDraft(f, form)), { deep: true })
function again() {
  Object.assign(form, start())
  kept.value = false
}
const typing = ref(false)
const picking = ref('')  // the part of a composite whose column is being picked
const look = () => form.type === 'look'
// what saving waits for: a name; a composite — a big value whose column the table has
const lacks = computed(() => (!form.title.trim() ? 'Назви колонку'
  : look() && !draft(form, t?.byKey || {}, t?.state.lab).parts.main ? 'Складеній клітинці потрібне велике значення — колонка, що є в таблиці' : ''))
const busy = ref(false)
const error = ref('')
const name = ref()
const choice = () => form.type === 'select' || form.type === 'multi'
watch(() => form.type, () => choice() && !form.options.length && form.options.push({ id: '', line: '', color: '' }))
const taken = computed(() => iconTaken(t?.cols || [], form.emoji, f.key))
async function run(work) {
  busy.value = true
  error.value = ''
  await work().catch((e) => (error.value = e.message))
  busy.value = false
}
const save = () => run(async () => {
  const options = choice() ? form.options.map((o) => ({ id: o.id, color: o.color, ...parseOption(o.line) })) : []
  const watching = form.type === 'bool' && form.scope === 'student'
  const data = { title: form.title, emoji: form.emoji, type: form.type, scope: form.scope, options, about: form.about, watch: watching ? form.watch : '', spread: form.spread,
                 cell: look() ? toCell(form.cell) : null }
  const saved = await (f.key ? putField(f.key, data) : postField(data))
  dropDraft(f)
  props.onSaved(saved)
})
const drop = () => run(async () => {
  await deleteField(f.key)
  dropDraft(f)
  props.onDeleted()
})
function cancel() {
  dropDraft(f)
  emit('close')
}
const esc = () => (typing.value ? (typing.value = false) : picking.value ? (picking.value = '') : emit('close'))
onMounted(() => name.value?.focus({ preventScroll: true }))
</script>

<template>
  <form class="ff editing" :class="{ new: !f.key }" tabindex="-1" @submit.prevent="save" @keydown.esc.stop="esc">
    <div v-if="kept" class="ff-kept">Незбережене з минулого разу · <button type="button" @click="again">почати заново</button></div>
    <div class="d-flex align-items-center gap-1">
      <input v-model="form.emoji" v-hint="'Значок — у заголовку колонки, над назвою'" class="form-control form-control-sm ff-emoji" placeholder="✨" aria-label="Значок">
      <input ref="name" v-model="form.title" class="form-control form-control-sm" placeholder="Назва колонки" aria-label="Назва" required>
      <FieldType v-model="form.type" v-model:open="typing" :locked :why="WHY" />
    </div>
    <Reveal :show="!!taken"><div class="ff-taken"><Icon name="warn" /> {{ form.emoji.trim() }} вже стоїть у „{{ taken?.name }}“</div></Reveal>
    <div class="ff-scope mt-1" :title="locked ? WHY : null">
      <button v-for="[v, w] in SCOPES" :key="v" type="button" :class="{ on: form.scope === v }" :disabled="locked" @click="form.scope = v">{{ w }}</button>
    </div>
    <SetupOptions v-if="choice()" :options="form.options" class="mt-2" />
    <FieldCell v-if="look()" v-model:open="picking" :form="form" :self="f.key" class="mt-2" />
    <FieldMore :form="form" class="mt-2" />
    <div class="d-flex flex-wrap align-items-center gap-2 mt-2">
      <button type="submit" class="btn btn-sm btn-success" :disabled="busy || !!lacks" :title="lacks || null">Зберегти</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" @click="cancel">Скасувати</button>
      <FieldDel v-if="f.key" :field="f" class="ms-auto" @yes="drop" />
      <div v-if="error" class="w-100 small text-danger">{{ error }}</div>
    </div>
  </form>
</template>

<style scoped>
.ff { padding: .5rem .55rem; outline: none; }  /* a click on its bare ground keeps the focus in it: Esc is the form's still */
.ff-kept { margin-bottom: .35rem; color: var(--bs-secondary-color); font-size: .76rem; }
.ff-kept button { padding: 0; border: 0; background: none; color: inherit; text-decoration: underline dotted; text-underline-offset: .2em; }
.ff-kept button:hover { color: var(--bs-body-color); }
.ff-emoji { flex: 0 0 2.4rem; padding-inline: .2rem; text-align: center; }
.ff-taken { display: flex; align-items: center; gap: .3rem; padding-top: .25rem; color: var(--bs-warning-text-emphasis); font-size: .76rem; }
.ff-scope { display: inline-flex; overflow: hidden; border: 1px solid var(--bs-border-color); border-radius: .35rem; font-size: .78rem; }
.ff-scope button { padding: .05rem .55rem; border: 0; background: none; color: var(--bs-secondary-color); }
.ff-scope button.on { background: var(--bs-secondary-bg); color: var(--bs-body-color); }
.ff-scope button:disabled { opacity: .65; }
</style>
