<script setup>
import { computed, onMounted, ref } from 'vue'

import { getStudentGame } from '../api.js'
import { loadCatalog } from '../catalog.js'
import { capped, wordOf } from '../defensePlan.js'
import { allOf, goldOf, gradeOf, gradeText, woodOf } from '../grade.js'
import WalletBox from './WalletBox.vue'

// the student's game in numbers on the defense's desk: the plan of defense, the grade the coins give, the gold cards,
// what is described, what waits for the teacher's word — and the wallet. A request of its own: when it fails, the desk
// works without it
const props = defineProps({ nick: String })
const g = ref(null)
const mine = computed(() => allOf(g.value.coins))
const plan = computed(() => g.value.game.defense || '')
const grade = computed(() => {
  const of = (coins) => capped(gradeOf(woodOf(coins), goldOf(coins)), plan.value)
  const claimed = of(mine.value)
  return claimed === null ? null : { claimed: gradeText(claimed), accepted: gradeText(of(g.value.coins.accepted)) }
})
const parts = (kind) => g.value.parts.filter((p) => p.kind === kind).length
const claims = computed(() => g.value.claims || [])
const rows = computed(() => [
  ['план захисту', (plan.value ? '' : 'не обрано → ') + wordOf(plan.value)],
  grade.value && ['оцінка за монетками', `${grade.value.claimed} заявлено · ${grade.value.accepted} перевірено`],
  ['золотих карток', `${goldOf(mine.value)} заявлено · ${goldOf(g.value.coins.accepted)} перевірено`],
  ['описано', `сутностей ${parts('entity')} · вікон ${parts('window')} · рівнів ${parts('level')} · правил ${g.value.rules.length}`],
  ['картки', `${claims.value.length} · прийнято ${claims.value.filter((c) => c.status === 'accepted').length}`
    + ` · чекають слова ${claims.value.filter((c) => c.status === 'claimed' && !c.auto && !c.code?.sha).length}`],
].filter(Boolean))

onMounted(async () => {
  try {
    await loadCatalog()
    const data = await getStudentGame(props.nick)
    if (data.game && data.coins) g.value = data
  } catch { /* the desk does without */ }
})
</script>

<template>
  <details v-if="g" class="dgame" open>
    <summary>Гра в числах<template v-if="g.game.title"> · «{{ g.game.title }}»</template></summary>
    <div v-for="[label, text] in rows" :key="label" class="drow"><span class="dlbl">{{ label }}</span><span>{{ text }}</span></div>
    <WalletBox :coins="g.coins" class="mt-2" />
  </details>
</template>

<style scoped>
.dgame { margin-top: .8rem; padding: .3rem .6rem .5rem; border: 1px solid var(--bs-border-color); border-radius: .45rem; font-size: .86rem; }
.dgame summary { font-weight: 600; }
.dgame :deep(.wallet-box) { max-width: 26rem; }
</style>
