<script setup>
import { computed, reactive, ref, watch } from 'vue'

import SaveCancel from '@core/components/SaveCancel.vue'
import { vHint } from '@core/hint.js'

import { putLabResult } from '../api.js'
import ReviewHint from './ReviewHint.vue'

// the teacher's word on a work: the hint on top, then the points, the note, the defence taken and its day, the stars — one PUT
// with only what changed; `dirty` — something is not saved yet. The day of a defence is today unless the teacher gives one (T455)
const props = defineProps({ n: Number, doc: Object })
const emit = defineEmits(['saved'])
const KEYS = ['points', 'note', 'defended', 'defended_at', 'stars']
const DEFENDED = [['', '—'], ['record', 'записом'], ['live', 'наживо']]
const draft = reactive({})
const busy = ref(false)
const error = ref('')
const day = (iso) => (iso ? new Date(iso).toLocaleDateString('sv-SE') : null)  // YYYY-MM-DD in the browser's zone
const today = () => new Date().toLocaleDateString('sv-SE', { timeZone: 'Europe/Kyiv' })
const base = (k) => (k === 'defended_at' ? day(props.doc.defended_at) : props.doc[k] ?? { points: null, note: '', defended: '', stars: null }[k])
const reset = () => KEYS.forEach((k) => (draft[k] = base(k)))
watch(() => props.doc, reset, { immediate: true })
const norm = (k, v) => (k === 'points' ? (v === '' || v === null ? null : Number(v)) : k === 'defended_at' ? v || null : v)
const changed = computed(() => KEYS.filter((k) => norm(k, draft[k]) !== base(k) && (k !== 'defended_at' || draft.defended)))
const ahead = computed(() => changed.value.includes('defended_at') && draft.defended_at > today())  // the API refuses it too
const fileStars = computed(() => props.doc.facts?.count?.stars?.[0] ?? 0)
defineExpose({ dirty: () => changed.value.length > 0 })

async function save() {
  busy.value = true
  error.value = ''
  try {
    emit('saved', await putLabResult(props.n, props.doc.vid, Object.fromEntries(changed.value.map((k) => [k, norm(k, draft[k])]))))
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <ReviewHint :grade="doc.grade" @put="draft.points = $event" />
  <div class="group-box mk-form">
    <div class="group-cap">Бали</div>
    <div class="d-flex gap-2">
      <input v-model="draft.points" type="number" min="0" max="20" class="form-control form-control-sm mk-pts" aria-label="Бали">
      <input v-model="draft.note" class="form-control form-control-sm" placeholder="нотатка" aria-label="Нотатка">
    </div>
    <div class="mk-row">
      <span class="mk-lbl">Захист прийнято</span>
      <div class="btn-group btn-group-sm">
        <button v-for="[k, t] in DEFENDED" :key="k" type="button" class="btn btn-outline-secondary" :class="{ active: draft.defended === k }"
                @click="draft.defended = k">{{ t }}</button>
      </div>
      <input v-if="draft.defended" v-model="draft.defended_at" type="date" :max="today()" class="form-control form-control-sm mk-date"
             :class="{ 'is-invalid': ahead }" aria-label="Дата захисту" v-hint="'Коли прийнято захист; порожньо — сьогодні'">
    </div>
    <div class="mk-row">
      <span class="mk-lbl">Зірочок</span>
      <div class="btn-group btn-group-sm">
        <button type="button" class="btn btn-outline-secondary" :class="{ active: draft.stars === null }" @click="draft.stars = null">з файла: {{ fileStars }}</button>
        <button v-for="k in 5" :key="k" type="button" class="btn btn-outline-secondary" :class="{ active: draft.stars === k - 1 }"
                @click="draft.stars = k - 1">{{ k - 1 }}</button>
      </div>
    </div>
    <SaveCancel class="mt-1" :class="{ invisible: !changed.length }" :disabled="busy || ahead" @save="save" @cancel="reset">
      <span v-if="ahead" class="small text-danger">Дата захисту ще не настала</span>
      <span v-else-if="error" class="small text-danger">{{ error }}</span>
    </SaveCancel>
  </div>
</template>

<style scoped>
.mk-form { display: flex; flex-direction: column; gap: .35rem; }
.mk-pts { width: 4.5rem; flex-shrink: 0; }
.mk-date { width: 9.5rem; }
.mk-row { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; }
.mk-lbl { min-width: 7.5rem; color: var(--bs-secondary-color); font-size: .8rem; }
</style>
