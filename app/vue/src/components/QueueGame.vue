<script setup>
import { computed } from 'vue'

import { ANSWER } from '@core/dueCase.js'
import Icon from '@core/components/Icon.vue'
import { vHint } from '@core/hint.js'
import { COIN_ORDER, COINS } from '../catalog.js'
import { MISSED } from '../defense.js'
import { gradeText } from '../grade.js'

// the student in short, the teacher's eyes only (T448): the game, the coins, the grade they give, the minus for the
// deadlines, the last grade, and what the student says they are going for — enough to plan the queue by; the slot —
// the row's way to the defense, at the right of the numbers
const props = defineProps({ t: { type: Object, required: true } })
const g = computed(() => props.t.game)
const fmt = (n) => String(+(n || 0).toFixed(1)).replace('.', ',')
const coins = (of) => COIN_ORDER.filter((c) => of?.[c]).map((c) => `${COINS[c]}${fmt(of[c])}`).join(' ')
const checked = computed(() => `перевірено: ${coins(g.value.coins_accepted) || 'нічого'} · ${fmt(g.value.wood_accepted)} ☘️`)
const labs = computed(() => Object.entries(props.t.labs || {}).map(([n, a]) => `лаба ${n} ${ANSWER[a]?.emoji || '·'} ${ANSWER[a]?.text || ''}`).join('\n'))
const num = (v) => (v === null || v === undefined ? '—' : gradeText(v))
</script>

<template>
  <div class="qgame">
    <div class="qblocks">
      <template v-if="g">
        <a :href="`/students/${t.student.nick}`" target="_blank" class="qb qlink" title="Гра в сусідній вкладці">
          <span class="qn qname">{{ g.icon || '🎮' }} {{ g.title || 'без назви' }}</span>
          <span class="qw">гра<template v-if="g.waiting"> · <b class="qwait">{{ g.waiting }} чекають слова</b></template></span>
        </a>
        <span v-hint="checked" class="qb">
          <span class="qn">{{ coins(g.coins) || '—' }}</span><span class="qw">монетки · {{ fmt(g.wood) }} ☘️</span>
        </span>
        <span class="qb">
          <span class="qn qbig">{{ num(g.grade) }}<small v-hint="'за перевіреними монетками'">{{ num(g.grade_accepted) }}</small></span>
          <span class="qw">за заявленим · перевірено</span>
        </span>
      </template>
      <span v-else class="qb"><span class="qn qnone">ще нема</span><span class="qw">гра</span></span>
      <span v-if="t.missed" v-hint="labs" class="qb">
        <span class="qn qminus">−{{ MISSED * t.missed }}</span><span class="qw">дедлайни: {{ t.missed }}</span>
      </span>
    </div>
    <div v-hint="'бачиш лише ти'" class="qaim"><span class="qw"><Icon name="lock" class="qlock" />Йде на:</span>
      <span v-if="t.aim" class="qaimtext">{{ t.aim }}</span><span v-else class="qw">не сказано, на яку оцінку</span></div>
    <div v-if="t.before" class="qaim"><span class="qw"><Icon name="shield" class="qlock" />Уже має:</span>
      <span>{{ t.before.grade ?? '—' }}</span><span class="qw">{{ t.before.final ? 'остаточна' : 'може зрости' }}</span></div>
    <span class="qgo"><slot /></span>
  </div>
</template>

<style scoped>
.qgame { display: grid; grid-template-columns: minmax(0, 1fr) auto; column-gap: 1rem; margin: .45rem calc(-1 * var(--q-pad)) -.45rem; padding: .4rem var(--q-pad) .45rem;
         border-top: 1px solid var(--bs-border-color-translucent); border-radius: 0 0 .4rem .4rem; background: var(--bs-tertiary-bg); font-size: .84rem; }
.qblocks { display: flex; flex-wrap: wrap; gap: .3rem 1.3rem; }
.qb { display: flex; flex-direction: column; min-width: 0; color: inherit; text-decoration: none; }
.qn { font-weight: 600; white-space: nowrap; font-variant-numeric: tabular-nums; }
.qname { max-width: 14rem; overflow: hidden; text-overflow: ellipsis; }
.qlink:hover .qname { text-decoration: underline; }
.qbig { font-size: 1.15rem; line-height: 1.2; color: var(--bs-primary-text-emphasis); }
.qbig small { margin-left: .4rem; font-size: .8rem; font-weight: 500; color: var(--bs-secondary-color); }
.qminus { color: var(--act-miss); }
.qnone { font-weight: 400; color: var(--bs-secondary-color); }
.qw { font-size: .7rem; color: var(--bs-secondary-color); white-space: nowrap; }
.qwait { font-weight: 600; color: var(--bs-warning-text-emphasis); }
.qgo { grid-area: 1 / 2 / 4; align-self: center; display: flex; flex-direction: column; gap: .3rem; }
.qaim { display: flex; align-items: baseline; gap: .35rem; margin-top: .3rem; }
.qlock { margin-right: .2rem; }
.qaimtext { white-space: pre-line; }
@media (max-width: 575px) {
  .qgame { grid-template-columns: minmax(0, 1fr); }
  .qgo { grid-area: auto; flex-flow: row wrap; justify-self: start; margin-top: .4rem; }
}
</style>
