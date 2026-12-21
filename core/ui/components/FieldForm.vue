<script setup>
import { computed, onMounted, reactive, ref, watch } from 'vue'

import { deleteField, postField, putField } from '../api.js'
import { vHint } from '../hint.js'
import { parseOption } from '../polls.js'
import { iconTaken } from '../tableCatalog.js'
import { useTable } from '../tableCtx.js'
import DelButton from './DelButton.vue'
import FieldMore from './FieldMore.vue'
import FieldType from './FieldType.vue'
import Icon from './Icon.vue'
import Reveal from './Reveal.vue'
import SetupOptions from './SetupOptions.vue'

// a column of one's own (T240, T315 §3, T470 §5), made or changed in place and no bigger than what it edits: the icon, the
// name and the type on one line — an icon another column wears is said under it, saving goes on — what it is on, a choice's
// answers in rows (SetupOptions), its about and where it stands (FieldMore). A field with values keeps its type and what it
// is on: they stay grey and say why. Esc goes back to the catalog, not out of the panel
const props = defineProps({ field: { type: Object, required: true }, locked: Boolean })
const emit = defineEmits(['saved', 'deleted', 'close'])
const SCOPES = [['student', 'на студента'], ['lab', 'на кожну лабу']]
const WHY = 'У колонці вже є значення — тип і «на що» не змінити; створи нову'
const t = useTable()
const f = props.field
const form = reactive({ title: f.title || '', emoji: f.emoji || '', type: f.type || 'bool', scope: f.scope || 'student', about: f.about || '', watch: f.watch || '',
                        spread: f.key ? f.spread ?? true : false,  // a new one stands only in the view it is added to
                        options: (f.options || []).map((o) => ({ ...o, line: [o.emoji, o.text].filter(Boolean).join(' ') })) })
const typing = ref(false)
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
  const data = { title: form.title, emoji: form.emoji, type: form.type, scope: form.scope, options, about: form.about, watch: watching ? form.watch : '', spread: form.spread }
  emit('saved', await (f.key ? putField(f.key, data) : postField(data)))
})
const drop = () => run(async () => {
  await deleteField(f.key)
  emit('deleted')
})
const esc = () => (typing.value ? (typing.value = false) : emit('close'))
onMounted(() => name.value?.focus({ preventScroll: true }))
</script>

<template>
  <form class="ff editing" :class="{ new: !f.key }" @submit.prevent="save" @keydown.esc.stop="esc">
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
    <FieldMore :form="form" class="mt-2" />
    <div class="d-flex flex-wrap align-items-center gap-2 mt-2">
      <button type="submit" class="btn btn-sm btn-success" :disabled="busy || !form.title.trim()">Зберегти</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" @click="emit('close')">Скасувати</button>
      <DelButton v-if="f.key" class="ms-auto" title="Видалити колонку з усіма значеннями" :what="`поле «${f.title}»`" note="значення всіх студентів зникнуть" @yes="drop" />
      <div v-if="error" class="w-100 small text-danger">{{ error }}</div>
    </div>
  </form>
</template>

<style scoped>
.ff { padding: .5rem .55rem; }
.ff-emoji { flex: 0 0 2.4rem; padding-inline: .2rem; text-align: center; }
.ff-taken { display: flex; align-items: center; gap: .3rem; padding-top: .25rem; color: var(--bs-warning-text-emphasis); font-size: .76rem; }
.ff-scope { display: inline-flex; overflow: hidden; border: 1px solid var(--bs-border-color); border-radius: .35rem; font-size: .78rem; }
.ff-scope button { padding: .05rem .55rem; border: 0; background: none; color: var(--bs-secondary-color); }
.ff-scope button.on { background: var(--bs-secondary-bg); color: var(--bs-body-color); }
.ff-scope button:disabled { opacity: .65; }
</style>
