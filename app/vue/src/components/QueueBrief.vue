<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { vHint } from '@core/hint.js'
import { clock, MISSED } from '../defense.js'
import { coins, fmt, num } from '../queueGame.js'
import QueueGo from './QueueGo.vue'

// the short row's own cells, the teacher's (T451): the grade the claims give and the way to the defense on the first line,
// the second under the strip — the note, the game with its gold, what they already have, and the grade they go for at the
// right, under the number. The rest of QueueGame waits under the mouse on the grade
const props = defineProps({ t: { type: Object, required: true }, busy: Boolean })
const emit = defineEmits(['start'])
const g = computed(() => props.t.game)
const detail = computed(() => (!g.value ? 'гри ще нема' : [
  `за заявленим ${num(g.value.grade)} · за перевіреним ${num(g.value.grade_accepted)}`,
  `${g.value.icon || '🎮'} ${g.value.title || 'без назви'}${g.value.waiting ? ` · ${g.value.waiting} чекають слова` : ''}`,
  `монетки: ${coins(g.value.coins) || '—'} · ${fmt(g.value.wood)} ☘️`,
  `перевірено: ${coins(g.value.coins_accepted) || 'нічого'} · ${fmt(g.value.wood_accepted)} ☘️`,
  props.t.missed && `дедлайни: ${props.t.missed}, −${MISSED * props.t.missed}`,
].filter(Boolean).join('\n')))
const top = computed(() => coins(g.value?.coins, ['crown', 'gold']))
</script>

<template>
  <span v-hint="detail" class="qgrade" :class="{ none: !g }">{{ num(g?.grade) }}<small v-if="t.missed" class="qminus">−{{ MISSED * t.missed }}</small></span>
  <span class="qgo"><QueueGo :t :busy small @start="emit('start')" /></span>
  <div class="qinfo">
    <span v-if="t.live" class="qlive"><Icon name="play" /> зараз захищається · з {{ clock(t.live) }}</span>
    <span v-if="t.note" class="qinote"><Icon name="note" class="qi" />{{ t.note }}</span>
    <a v-if="g" :href="`/students/${t.student.nick}`" target="_blank" class="qigame" title="Гра в сусідній вкладці">
      {{ g.icon || '🎮' }} <span class="qgname">{{ g.title || 'без назви' }}</span><span v-if="top" class="ms-1">{{ top }}</span></a>
    <span v-if="t.before" v-hint="t.before.final ? 'оцінка остаточна' : 'оцінка ще може зрости'" class="qisoft"><Icon name="shield" class="qi" />уже має {{ t.before.grade ?? '—' }}</span>
    <span v-if="t.aim" v-hint="'на яку оцінку йде — бачиш лише ти'" class="qiaim"><Icon name="lock" class="qi" />{{ t.aim }}</span>
  </div>
</template>

<style scoped>
.qgrade { grid-area: 1 / 6; justify-self: end; font-size: 1.15rem; font-weight: 700; line-height: 1; white-space: nowrap; font-variant-numeric: tabular-nums;
          color: var(--bs-primary-text-emphasis); cursor: default; }
.qgrade.none { font-weight: 400; color: var(--bs-secondary-color); }
.qminus { margin-left: .2rem; font-size: .72rem; font-weight: 600; color: var(--act-miss); }
.qgo { grid-area: 1 / 7; display: flex; gap: .25rem; }
.qinfo { grid-area: 2 / 4 / 3 / -1; display: flex; flex-wrap: wrap; align-items: baseline; gap: .1rem .9rem; font-size: .84rem; line-height: 1.35; }
.qinfo > * { min-width: 0; overflow-wrap: anywhere; }
.qi { margin-right: .25rem; color: var(--bs-secondary-color); }
.qlive { font-weight: 600; color: var(--bs-success-text-emphasis); }
.qinote { white-space: pre-line; }
.qigame { color: var(--bs-secondary-color); font-size: .78rem; text-decoration: none; white-space: nowrap; }
.qgname { display: inline-block; max-width: 11rem; overflow: hidden; text-overflow: ellipsis; vertical-align: bottom; }
.qigame:hover .qgname { text-decoration: underline; }
.qisoft { color: var(--bs-secondary-color); font-size: .78rem; white-space: nowrap; }
/* what they go for — the same tint as its field in the form; at the right, under the number */
.qiaim { margin-left: auto; padding: 0 .45rem; border-radius: .5rem; background: color-mix(in srgb, var(--bs-info-bg-subtle) 70%, var(--bs-body-bg));
         color: var(--bs-info-text-emphasis); white-space: pre-line; }
.qiaim .qi { color: inherit; }
@media (max-width: 575px) {
  .qgrade { grid-area: 1 / 4; }
  .qgo { grid-area: 3 / 4 / 4 / 6; align-self: start; justify-self: end; margin-top: .2rem; }
  .qinfo { grid-area: 3 / 1 / 4 / 4; margin-top: .2rem; }
}
</style>
