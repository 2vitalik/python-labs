<script setup>
import { computed, reactive } from 'vue'

import GrowArea from '@core/components/GrowArea.vue'
import { FIRST, hh, hoursFrom, LAST, near, shift, STATES } from '../queue.js'
import '../defense.css'

// the teacher's day (T448): a date in a click (the next days not in the queue yet) or any date, the hours roughly, the
// words students read, and what the day is to them. `day` null — a new one
const props = defineProps({ day: Object, taken: { type: Array, default: () => [] }, today: String, busy: Boolean, error: String })
const emit = defineEmits(['save', 'cancel'])
const f = reactive({ date: '', start: null, end: null, text: '', state: 'open', ...(props.day && {
  date: props.day.date, start: props.day.start, end: props.day.end, text: props.day.text || '', state: props.day.state }) })
const free = computed(() => Array.from({ length: 8 }, (_, i) => shift(props.today, i))
  .filter((d) => d === props.day?.date || !props.taken.includes(d)))
const chip = (d) => near(d, props.today) || new Date(`${d}T12:00`).toLocaleDateString('uk-UA', { weekday: 'short', day: 'numeric' }).replace(',', '')
const hours = hoursFrom(FIRST, LAST)
const clash = computed(() => f.date !== props.day?.date && props.taken.includes(f.date))
const ready = computed(() => f.date && !clash.value && !props.busy)
const save = () => ready.value && emit('save', { ...f, text: f.text.trim() })
</script>

<template>
  <div class="card editing" :class="{ new: !day }"><div class="card-body p-2">
    <div class="drow">
      <span class="dlbl">День</span>
      <span class="d-flex flex-wrap align-items-center gap-1">
        <button v-for="d in free" :key="d" type="button" class="dchip" :class="{ on: f.date === d }" @click="f.date = d">{{ chip(d) }}</button>
        <input v-model="f.date" type="date" class="form-control form-control-sm qdate" :min="day ? null : today">
      </span>
    </div>
    <div v-if="clash" class="text-danger small ms-1">Цей день уже є в черзі</div>
    <div class="drow">
      <span class="dlbl">Орієнтовно</span>
      <span class="d-flex flex-wrap align-items-center gap-1 qwords">з
        <select v-model="f.start" class="form-select form-select-sm qhour"><option :value="null">—</option>
          <option v-for="h in hours" :key="h" :value="h">{{ hh(h) }}</option></select>
        до
        <select v-model="f.end" class="form-select form-select-sm qhour"><option :value="null">—</option>
          <option v-for="h in hours" :key="h" :value="h" :disabled="f.start !== null && h <= f.start">{{ hh(h) }}</option></select>
        <span class="dhint">«—» — не вказано</span>
      </span>
    </div>
    <div class="drow align-items-start">
      <span class="dlbl pt-1">Для студентів</span>
      <GrowArea v-model="f.text" class="form-control form-control-sm" placeholder="напр.: Орієнтовно з 18:00 і до ночі. Між 20:00 і 21:00 мене не буде." />
    </div>
    <div class="drow align-items-start">
      <span class="dlbl">Стан</span>
      <span>
        <label v-for="s in STATES" :key="s.key" class="qstate">
          <input v-model="f.state" type="radio" :value="s.key" class="form-check-input">
          <span><b>{{ s.text }}</b> <span class="dhint">— {{ s.hint }}</span></span>
        </label>
      </span>
    </div>
    <div class="d-flex flex-wrap align-items-center gap-2 mt-2">
      <button type="button" class="btn btn-sm btn-success" :disabled="!ready" @click="save">{{ day ? 'Зберегти' : 'Додати день' }}</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" @click="emit('cancel')">Скасувати</button>
      <span v-if="error" class="text-danger small">{{ error }}</span>
    </div>
  </div></div>
</template>

<style scoped>
.qwords { font-size: .86rem; }
.qdate { width: 9.5rem; }
.qhour { width: 5.6rem; }
.qstate { display: flex; align-items: baseline; gap: .45rem; padding: .1rem 0; font-size: .86rem; cursor: pointer; }
.qstate b { font-weight: 600; }
</style>
