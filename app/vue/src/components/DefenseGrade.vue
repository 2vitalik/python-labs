<script setup>
import { computed, ref, watch } from 'vue'

import { useAutosave } from '@core/autosave.js'
import { fmtWhen } from '@core/labs.js'
import GrowArea from '@core/components/GrowArea.vue'
import Icon from '@core/components/Icon.vue'
import { putDefense } from '../api.js'
import { MISSED, vocab, word } from '../defense.js'
import '../defense.css'

// the grade after the defense (T441), in «Підсумок» between the result and «send»: a number typed or taken from what the
// coins give (`coins` — from «Гра в числах»: under this defense's ceiling, minus the deadlines missed), «може зрости» or
// «остаточна», a line to the student. Saved at once, the student gets it with «Надіслати»; the student's answer to a grade
// that may go up stands under it
const props = defineProps({ d: Object, coins: Object })
const emit = defineEmits(['set'])
const [lo, hi] = vocab.value.grades
const typed = ref(props.d.grade ?? '')
watch(() => props.d.grade, (v) => (typed.value = v ?? ''))
const bad = ref(false)
function put() {
  const raw = String(typed.value).trim(), n = raw === '' ? null : Number(raw)
  bad.value = n !== null && !(Number.isInteger(n) && n >= lo && n <= hi)
  if (!bad.value && n !== props.d.grade) emit('set', { grade: n })
}
const pick = (n) => { typed.value = n; put() }
// what the coins give, as whole points a chip sets; over the grade that may go up — the coins have grown since
const tips = computed(() => {
  const c = props.coins, minus = MISSED * (c?.missed || 0)
  if (!c) return []
  return [['accepted', 'перевірено', 'перевірено викладачем і ШІ'], ['claimed', 'заявлено', 'якщо все заявлене підтвердиться']]
    .filter(([k]) => c[k] !== null && c[k] >= 60)
    .map(([k, text, what]) => {
      const value = Math.max(0, Math.floor(c[k] + 1e-9) - minus)
      return { k, text, value, up: props.d.grade !== null && !props.d.grade_final && value > props.d.grade,
               title: `Що дають монетки: ${what}, під стелею цього захисту${minus ? `, мінус ${minus} за дедлайни` : ''}` }
    })
})
const note = useAutosave(() => putDefense(props.d.id, { grade_note: props.d.grade_note }))
const wish = computed(() => props.d.wish?.state && word('wishes', props.d.wish.state))
</script>

<template>
  <div class="dgrade">
    <div class="drow">
      <span class="dlbl">Оцінка</span>
      <span class="d-flex flex-wrap align-items-center gap-1">
        <input v-model="typed" type="number" inputmode="numeric" :min="lo" :max="hi" step="1" class="form-control num" :class="{ 'is-invalid': bad }"
               placeholder="—" aria-label="оцінка" @change="put" @keydown.enter="put" />
        <template v-if="tips.length">
          <span class="dhint ms-1">з монеток:</span>
          <button v-for="t in tips" :key="t.k" type="button" class="dchip" :class="{ on: d.grade === t.value, near: t.up }" :title="t.title" @click="pick(t.value)">
            <b>{{ t.value }}</b> {{ t.text }}<Icon v-if="t.up" name="up" class="ms-1" /></button>
          <span v-if="coins.missed" class="dhint">— уже мінус {{ MISSED * coins.missed }} за дедлайни</span>
        </template>
        <span v-if="bad" class="text-danger small ms-1">ціле від {{ lo }} до {{ hi }}</span>
      </span>
    </div>
    <div class="drow">
      <span />
      <span class="d-flex flex-wrap align-items-center gap-1">
        <button type="button" class="dchip" :class="{ on: d.grade !== null && !d.grade_final }" :disabled="d.grade === null" @click="emit('set', { grade_final: false })">
          <Icon name="up" /> може зрости</button>
        <button type="button" class="dchip" :class="{ on: d.grade !== null && d.grade_final }" :disabled="d.grade === null" @click="emit('set', { grade_final: true })">
          <Icon name="lock" /> остаточна</button>
        <span class="dhint ms-1">{{ d.grade === null ? 'спершу оцінка' : d.grade_final ? 'студент бачить її як підсумок' : 'студент скаже, чи вона його влаштовує' }}</span>
      </span>
    </div>
    <div class="drow">
      <span class="dlbl">Рядок студентові <span class="saved">{{ { dirty: '…', saving: 'зберігаю', failed: 'не збереглось' }[note.state.value] }}</span></span>
      <GrowArea v-model="d.grade_note" class="form-control form-control-sm" :disabled="d.grade === null" placeholder="за що оцінка і як її підняти — студент побачить поруч"
                @input="note.touch()" />
    </div>
    <div v-if="wish" class="drow">
      <span class="dlbl">Студент</span>
      <span class="wish" :class="d.wish.state"><Icon :name="d.wish.state === 'take' ? 'check' : 'up'" /> {{ wish.text }}
        <span class="dhint">· до оцінки {{ d.wish.grade }} · {{ fmtWhen(d.wish.at, true) }}</span></span>
    </div>
  </div>
</template>

<style scoped>
.num { width: 4.6rem; padding: .1rem .4rem; font-size: 1.15rem; font-weight: 700; font-variant-numeric: tabular-nums; text-align: center; }
.dchip:disabled { opacity: .45; }
.dchip b { font-variant-numeric: tabular-nums; }
.saved { display: block; font-size: .7rem; }
.wish { font-weight: 600; }
.wish.take { color: var(--act-met); }
.wish.raise { color: var(--bs-primary-text-emphasis); }
</style>
