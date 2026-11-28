<script setup>
import { computed } from 'vue'

import { vHint } from '@core/hint.js'
import { vocab } from '../catalog.js'
import { bandOf, PLANS, wordOf } from '../defensePlan.js'
import { gradeOf, gradeText, nextWords } from '../grade.js'
import GradeBar from './GradeBar.vue'
import GradeDeadlines from './GradeDeadlines.vue'

// the grade the coins give — a guide, not the grade (T423). The way the student means to defend sets its ceiling; what the
// coins give without it stays in sight, the part over the ceiling hatched on the strip. Two columns as the wallet's:
// claimed — if every claim holds after the check, accepted — checked. Under it what the deadlines want of the plan
const props = defineProps({ coins: Object, plan: String, saving: Boolean, g: Object, wood: Number, gold: Number, mine: Boolean })  // mine — the owner looks
defineEmits(['pick'])
const band = computed(() => bandOf(props.plan))
const bandText = (id) => bandOf(id).join('–')
const capWords = computed(() => (band.value[1] >= 100 ? 'без стелі' : `стеля ${band.value[1]}`))
const next = computed(() => nextWords(props.wood, props.gold))
// over 85 the gold cards count (the page «Бали»): said in the box when it is the gold that holds an online grade back
const goldLine = computed(() => {
  const { over, cards } = vocab.value.grade.gold
  return band.value[1] >= 100 && gradeOf(props.wood) > over && props.gold < cards ? `понад ${over} рахує золото: карток ${props.gold} з ${cards}` : ''
})
const COINS_TIP = 'Що дають монетки за шкалою зі сторінки «Бали», якби стелі захисту не було'
</script>

<template>
  <div class="group-box grade-box">
    <div class="group-cap">Оцінка — орієнтир<span v-if="vocab.grade.draft" class="draft"> · бачиш лише ти</span></div>
    <div class="plan">
      <span class="lbl">захист</span>
      <div class="btn-group btn-group-sm" role="group" aria-label="як захищатимешся">
        <button v-for="p in PLANS" :key="p.id" type="button" class="btn" :class="plan === p.id ? 'btn-secondary' : 'btn-outline-secondary'"
                :title="p.tip" :disabled="saving" :aria-pressed="plan === p.id" @click="$emit('pick', p.id)">{{ p.word }}<small>{{ bandText(p.id) }}</small></button>
      </div>
    </div>
    <div v-if="!plan" class="ask">{{ mine ? 'Обери, як плануєш захищатись: від цього стеля оцінки й що треба на дедлайни.' : 'Студент ще не обрав захист.' }} Поки рахую як «лише демка»</div>
    <table class="nums">
      <thead><tr><th /><th>заявлено</th><th>зараховано</th></tr></thead>
      <tbody>
        <tr><td><span v-hint="COINS_TIP" class="more" tabindex="0">з монеток</span></td>
          <td><span v-hint="next || null" :class="{ more: next }" :tabindex="next ? 0 : undefined">{{ gradeText(g.claimed) }}</span></td><td class="ok">{{ gradeText(g.accepted) }}</td></tr>
        <tr class="main"><td>орієнтир · {{ capWords }}</td><td>{{ gradeText(g.cut.claimed) }}</td><td class="ok">{{ gradeText(g.cut.accepted) }}</td></tr>
      </tbody>
    </table>
    <GradeBar :claimed="g.claimed" :accepted="g.accepted" :cap="g.cap" />
    <div v-if="g.claimed > g.cap" class="cut">«{{ wordOf(plan) }}» пропускає до {{ band[1] }} — решта заштрихована</div>
    <div v-if="goldLine" class="cut">{{ goldLine }}</div>
    <template v-if="coins.trail?.length">
      <div class="sub">дедлайни для «{{ wordOf(plan) }}»</div>
      <GradeDeadlines :coins :plan />
    </template>
    <RouterLink to="/score" class="how">як рахується</RouterLink>
  </div>
</template>

<style scoped>
.grade-box { display: flex; flex-direction: column; font-size: .8rem; }
.plan { display: flex; align-items: center; gap: .4rem; margin: .1rem 0 .3rem; }
.lbl { font-size: .68rem; font-weight: 600; letter-spacing: .03em; color: var(--bs-secondary-color); }
.plan .btn { display: flex; flex-direction: column; align-items: center; padding: .1rem .5rem; font-size: .76rem; line-height: 1.15; }
.plan .btn small { font-size: .62rem; opacity: .75; font-variant-numeric: tabular-nums; }
.ask { margin-bottom: .3rem; font-size: .72rem; line-height: 1.3; color: var(--bs-warning-text-emphasis); }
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
.sub { margin-top: .45rem; font-size: .68rem; font-weight: 600; letter-spacing: .03em; color: var(--bs-secondary-color); }
.how { margin-top: auto; padding-top: .35rem; align-self: flex-end; font-size: .72rem; text-decoration: none; border-bottom: 1px dashed; }
.draft { font-size: .68rem; font-weight: 400; letter-spacing: 0; }
</style>
