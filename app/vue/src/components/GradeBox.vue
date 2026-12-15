<script setup>
import { computed } from 'vue'

import Tip from '@core/components/Tip.vue'
import { vHint } from '@core/hint.js'
import { vocab } from '../catalog.js'
import { bandOf, wordOf } from '../defensePlan.js'
import { gradeOf, gradeText, nextWords } from '../grade.js'
import GradeBar from './GradeBar.vue'

// the grade the coins give — a guide, not the grade (T423, T425). The plan of defense (PlanBox, over it) sets the ceiling;
// what the coins give without it stays in sight, hatched on the strip. Two columns as the wallet's: claimed — if every
// claim holds after the check; checked — a dash until the check reaches 60, not «< 60» (Vitalik, 2026-11-29)
const props = defineProps({ g: Object, plan: String, chosen: String, wood: Number, gold: Number, due: Object, defended: Boolean })  // defended — a grade came after a defense (T441): this is the coins' word only
const band = computed(() => bandOf(props.plan))
const forWords = computed(() => (band.value[1] >= 100 ? 'без стелі' : `стеля ${band.value[1]}`))
const next = computed(() => nextWords(props.wood, props.gold))
const checked = (x) => (x === null || x < 60 ? '—' : gradeText(x))
// over 85 the gold cards count (the page «Бали»): said in the box when it is the gold that holds an online grade back
const goldLine = computed(() => {
  const { over, cards } = vocab.value.grade.gold
  return band.value[1] >= 100 && gradeOf(props.wood) > over && props.gold < cards ? `понад ${over} рахує золото: карток ${props.gold} з ${cards}` : ''
})
const COINS_TIP = 'Що дають монетки за шкалою зі сторінки «Бали», якби стелі захисту не було'
const MAIN_TIP = 'Те саме під стелею захисту'
const CHECKED = { title: 'Перевірено', text: 'викладачем і ШІ\n⏳ прочерк — ще не перевірено: перевірка буде згодом' }
</script>

<template>
  <div class="group-box grade-box" data-dock>
    <div class="group-cap">{{ defended ? 'Орієнтир за монетками' : 'Оцінка — орієнтир' }}<span class="tip-dock" /><span v-if="vocab.grade.draft" class="draft">· бачиш лише ти</span>
      <span class="for" :class="{ none: !chosen && !defended }">{{ chosen ? `«${wordOf(plan)}» · ${forWords}` : `захист не обрано · ${forWords}` }}</span></div>
    <table class="nums">
      <thead><tr><th /><th>заявлено</th><th v-hint="CHECKED" class="more" tabindex="0">перевірено</th></tr></thead>
      <tbody>
        <tr><td><span v-hint="COINS_TIP" class="more" tabindex="0">з монеток</span></td>
          <td><span v-hint="next || null" :class="{ more: next }" :tabindex="next ? 0 : undefined">{{ gradeText(g.claimed) }}</span></td><td class="ok">{{ checked(g.accepted) }}</td></tr>
        <tr class="main"><td><span v-hint="MAIN_TIP" class="more" tabindex="0">орієнтир</span></td><td>{{ gradeText(g.cut.claimed) }}</td><td class="ok">{{ checked(g.cut.accepted) }}</td></tr>
      </tbody>
    </table>
    <GradeBar :claimed="g.claimed" :accepted="g.accepted" :cap="g.cap" :due />
    <div v-if="goldLine" class="cut">{{ goldLine }}</div>
    <Tip id="grade-how" folded>
      <ul>
        <li>під поділками — скільки ☘️ треба на цю оцінку</li>
        <li><b>штрихи</b> — що дають монетки понад стелю твого захисту: не рахується, поки не обереш вищий</li>
        <li>остаточна оцінка — наприкінці семестру · <RouterLink to="/score#guide">як рахується</RouterLink></li>
      </ul>
    </Tip>
  </div>
</template>

<style scoped>
.grade-box { font-size: .8rem; }
.grade-box .group-cap { flex-wrap: wrap; }
.for { margin-left: auto; font-weight: 400; letter-spacing: 0; text-transform: none; white-space: nowrap; }
.for.none { color: var(--bs-danger-text-emphasis); }
.draft { font-weight: 400; letter-spacing: 0; }
.nums { width: 100%; font-variant-numeric: tabular-nums; }
.nums th { padding: 0 0 .15rem .9rem; font-size: .68rem; font-weight: 600; letter-spacing: .03em; color: var(--bs-secondary-color); text-align: end; }
.nums td { padding: .05rem 0 .05rem .9rem; text-align: end; }
.nums td:first-child { padding-left: 0; text-align: start; color: var(--bs-secondary-color); }
.nums tbody tr + tr td { border-top: 1px dotted var(--bs-border-color); }
.nums .main td { font-weight: 700; font-size: .95rem; color: var(--bs-body-color); }
.nums .main td:first-child { font-size: .8rem; font-weight: 600; }
.nums .ok { color: var(--bs-success-text-emphasis); }
.more { cursor: help; text-decoration: underline dotted; text-underline-offset: 3px; }
.cut { font-size: .7rem; line-height: 1.3; color: var(--bs-secondary-color); }
.grade-box :deep(.tipbox) { margin-top: .4rem; }
</style>
