<script setup>
import { computed, onMounted, ref, watch } from 'vue'

import { getStudentLabs } from '@core/api.js'
import { ANSWER, CASE } from '@core/dueCase.js'
import { getStudentGame } from '../api.js'
import { loadCatalog } from '../catalog.js'
import { MISSED, PLAN_OF } from '../defense.js'
import { bandOf, capped, wordOf } from '../defensePlan.js'
import { fresh } from '../defenseSeen.js'
import { allOf, goldOf, gradeOf, gradeText, woodOf } from '../grade.js'
import WalletBox from './WalletBox.vue'

// the student's game in numbers on the defense's desk: the plan the student chose, the grade the coins give under the
// ceiling of this very defense (an online one opens 100 whatever the plan said, T441), the deadlines with the minus they
// cost, the gold cards, what is described, what waits for the teacher's word — and the wallet. Two requests of their own:
// when they fail, the desk works without them. The numbers go up to the grade's row (`grade`)
const props = defineProps({ nick: String, kind: String })
const emit = defineEmits(['grade'])
const g = ref(null)
const labs = ref(null)
const plan = computed(() => g.value.game.defense || '')
const band = computed(() => bandOf(PLAN_OF[props.kind]))
const of = (coins) => capped(gradeOf(woodOf(coins), goldOf(coins)), PLAN_OF[props.kind])
const grade = computed(() => {
  const claimed = of(allOf(g.value.coins))
  return claimed === null ? null : { claimed, accepted: of(g.value.coins.accepted) }
})
const missed = computed(() => (labs.value || []).filter((l) => l.case?.answer === 'no').length)
const lab = (l) => `${l.n} ${ANSWER[l.case?.answer]?.emoji || '·'}`
const parts = (kind) => g.value.parts.filter((p) => p.kind === kind).length
const claims = computed(() => g.value.claims || [])
const rows = computed(() => [
  ['план студента', (plan.value ? '' : 'не обрано → ') + wordOf(plan.value)],
  grade.value && ['оцінка за монетками', `${gradeText(grade.value.claimed)} заявлено · ${gradeText(grade.value.accepted)} перевірено`
    + (band.value[1] < 100 ? ` · стеля цього захисту ${band.value[1]}` : '')],
  labs.value && ['дедлайни', labs.value.map(lab).join(' · ') + (missed.value ? ` — не вклався: ${missed.value}, мінус ${MISSED * missed.value}` : ''),
                 labs.value.map((l) => `лаба ${l.n}: ${CASE[l.case?.code]?.text || 'невідомо'}`).join('\n')],
  ['золотих карток', `${goldOf(allOf(g.value.coins))} заявлено · ${goldOf(g.value.coins.accepted)} перевірено`],
  ['описано', `сутностей ${parts('entity')} · вікон ${parts('window')} · рівнів ${parts('level')} · правил ${g.value.rules.length}`],
  ['картки', `${claims.value.length} · прийнято ${claims.value.filter((c) => c.status === 'accepted').length}`
    + ` · чекають слова ${claims.value.filter((c) => c.status === 'claimed' && !c.auto && !c.code?.sha).length}`],
].filter(Boolean))
watch(() => g.value && grade.value && { ...grade.value, missed: missed.value }, (v) => emit('grade', v || null))  // the kind may change

onMounted(async () => {
  try {
    await loadCatalog()
    const data = await getStudentGame(props.nick)
    if (data.game && data.coins) g.value = data
  } catch { /* the desk does without */ }
  try {
    labs.value = (await getStudentLabs(props.nick)).labs
  } catch { /* …and without the deadlines */ }
})
</script>

<template>
  <details v-if="g" class="dgame" open>
    <summary>Гра в числах<template v-if="g.game.title"> · «{{ g.game.title }}»</template></summary>
    <div v-for="[label, text, hint] in rows" :key="label" class="drow"><span class="dlbl" v-bind="label === 'дедлайни' && fresh() ? { class: 'dnew', title: 'нове' } : {}">{{ label }}</span><span :title="hint">{{ text }}</span></div>
    <WalletBox :coins="g.coins" class="mt-2" />
  </details>
</template>

<style scoped>
.dgame { margin-top: .8rem; padding: .3rem .6rem .5rem; border: 1px solid var(--bs-border-color); border-radius: .45rem; font-size: .86rem; }
.dgame summary { font-weight: 600; }
.dgame :deep(.wallet-box) { max-width: 26rem; }
</style>
