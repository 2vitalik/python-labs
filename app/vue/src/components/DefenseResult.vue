<script setup>
import { computed, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import { fmtWhen } from '@core/labs.js'
import { sendDefense } from '../api.js'
import { unsent, vocab } from '../defense.js'
import '../defense.css'

// the word that ends a defense (T329 §4), the grade under it (the slot, T441) and the one button that opens it to the
// student: the result, the grade and every remark still a draft. Sent once, the button sends what changed since — and says
// what exactly will go. `before` — what is typed is saved first, or nothing goes (T449)
const props = defineProps({ d: Object, before: Function })
const emit = defineEmits(['set', 'sent'])
const busy = ref(false)
const error = ref('')
const drafts = computed(() => props.d.remarks.filter((r) => r.state === 'draft').length)
const debts = computed(() => props.d.remarks.filter((r) => r.kind === 'debt' && r.state !== 'accepted').length)
const graded = computed(() => unsent(props.d))
const idle = computed(() => !!props.d.sent_at && !drafts.value && !graded.value)
const gradeWords = (g, final) => `оцінку ${g} (${final ? 'остаточна' : 'може зрости'})`
// what «send» gives now, in words: the result first time, a new grade, the remarks not sent yet
const going = computed(() => {
  const d = props.d, out = d.sent_at ? [] : ['результат']
  if (graded.value) out.push(d.grade === null ? 'що оцінку знято' : gradeWords(d.grade, d.grade_final) + (d.told?.grade !== undefined && d.told.grade !== d.grade ? ` замість ${d.told.grade}` : ''))
  if (drafts.value) out.push(`нові зауваження (${drafts.value})`)
  return out.join(', ')
})
const seen = computed(() => ['результат', props.d.told?.grade !== undefined && gradeWords(props.d.told.grade, props.d.told.final), props.d.remarks.length && 'зауваження']
  .filter(Boolean).join(', '))
async function send() {
  busy.value = true
  try {
    if (props.before && !(await props.before())) throw new Error('Не все набране збереглось — надішли ще раз за мить')
    await sendDefense(props.d.id)
    error.value = ''
    emit('sent')
  } catch (e) {
    error.value = e.message
  }
  busy.value = false
}
</script>

<template>
  <div>
    <div class="drow">
      <span class="dlbl">Результат</span>
      <span class="d-flex flex-wrap align-items-center gap-1">
        <button v-for="r in vocab.results" :key="r.key" type="button" class="dchip" :class="{ on: d.result === r.key }"
                @click="emit('set', { result: d.result === r.key ? '' : r.key })">{{ r.icon }} {{ r.text }}</button>
        <span v-if="debts && d.result !== 'again'" class="dhint ms-1">незакритих боргів: {{ debts }} — «зараховано» вони блокують</span>
      </span>
    </div>
    <slot />
    <div class="d-flex flex-wrap align-items-center gap-2 mt-2">
      <button type="button" class="btn btn-success" :disabled="busy || idle" @click="send"><Icon name="send" /> {{ d.sent_at ? 'Надіслати зміни' : 'Надіслати студентові' }}</button>
      <span class="dhint">
        <template v-if="idle">надіслано {{ fmtWhen(d.sent_at, true) }} — студент бачить {{ seen }}</template>
        <template v-else>студент побачить {{ going }}; враження й нотатка лишаються твоїми</template>
      </span>
    </div>
    <div v-if="error" class="text-danger small mt-1">{{ error }}</div>
  </div>
</template>
