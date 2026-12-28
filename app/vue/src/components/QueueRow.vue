<script setup>
import { onBeforeUnmount, reactive, ref, watch } from 'vue'

import Avatar from '@core/components/Avatar.vue'
import Icon from '@core/components/Icon.vue'
import { studentTo } from '@core/students.js'
import { clock } from '../defense.js'
import { timeWords } from '../queue.js'
import QueueAt from './QueueAt.vue'
import QueueBrief from './QueueBrief.vue'
import QueueGame from './QueueGame.vue'
import QueueGo from './QueueGo.vue'
import QueueMenu from './QueueMenu.vue'
import QueueStrip from './QueueStrip.vue'

// a turn in the queue (T448): who, when they can — the strip on the day's scale and its words — the note, and the
// teacher's «≈». The teacher also gets the student in short, «Почати захист» and «⋯». The columns come from QueueDay
// (--q-cols), the ruler stands in the same grid. A row is taken by its grip or its empty ground: the text stays selectable.
// To the teacher the student is a link to the profile (the game has its own, by its title), and the eye shows this very page as that student has it.
// `short` (T451, the teacher's) — no grey block: the grade and the buttons join the first line, the rest — QueueBrief
const props = defineProps({ t: Object, n: Number, axis: Object, day: Object, teacher: Boolean, days: Array, today: String, busy: Boolean, last: Boolean,
                            short: Boolean })
const emit = defineEmits(['start', 'at', 'move', 'up', 'down', 'remove', 'hold'])
const BLANK = '.qrow, .qtop, .qlead, .qgrip, .qgrip *, .qstrip, .qstrip *, .qgame, .qblocks, .qinfo'
const profile = props.teacher ? { href: studentTo(props.t.student.nick), target: '_blank', title: 'Профіль студента в сусідній вкладці', draggable: false } : {}
const grab = ref(false)
const down = (e) => (grab.value = props.teacher && e.button === 0 && e.target.matches(BLANK))
const holds = reactive({ at: false, menu: false })
watch(() => holds.at || holds.menu, (v) => emit('hold', v))
onBeforeUnmount(() => (holds.at || holds.menu) && emit('hold', false))
</script>

<template>
  <div :id="`turn-${t.id}`" class="qrow" :class="{ mine: t.mine, live: t.live, other: !t.student.nick, short }" :draggable="grab"
       @pointerdown="down" @pointerup="grab = false" @dragend="grab = false">
    <div class="qtop">
      <span class="qlead"><Icon v-if="teacher" name="grip" class="qgrip" />{{ n }}</span>
      <component :is="teacher ? 'a' : 'span'" v-bind="profile" class="qav" :tabindex="teacher ? -1 : undefined"><Avatar :user="t.student" :size="28" draggable="false" /></component>
      <span class="qwho">
        <component :is="teacher ? 'a' : 'b'" v-bind="profile" class="qname">{{ t.student.name }}</component><span v-if="t.mine" class="qyou">ти</span>
        <span class="qgroup">{{ t.student.group }}</span>
      </span>
      <QueueStrip :t :axis class="qline" />
      <QueueAt :t :axis :teacher class="qtime" @at="(h) => emit('at', h)" @hold="(v) => (holds.at = v)" />
      <QueueMenu v-if="teacher" :day :days :today :first="n === 1" :last :name="t.student.name" class="qmore"
                 @up="emit('up')" @down="emit('down')" @move="(id) => emit('move', id)" @remove="emit('remove')" @hold="(v) => (holds.menu = v)" />
      <QueueBrief v-if="short" :t :busy @start="emit('start')" />
      <template v-else>
        <span class="qwords"><template v-for="(w, i) in timeWords(t)" :key="i">{{ i ? ' · ' : '' }}<span class="text-nowrap">{{ w }}</span></template></span>
        <span v-if="t.live" class="qlive"><Icon name="play" /> зараз захищається · з {{ clock(t.live) }}</span>
        <span v-if="t.note" class="qnote"><Icon name="note" class="qnote-i" /><span>{{ t.note }}</span></span>
      </template>
    </div>
    <QueueGame v-if="teacher && !short" :t><QueueGo :t :busy @start="emit('start')" /></QueueGame>
  </div>
</template>

<style scoped>
.qrow { margin-bottom: .4rem; padding: .45rem var(--q-pad); border: 1px solid var(--bs-border-color); border-radius: .45rem; background: var(--bs-body-bg); }
.qrow.mine { border-color: var(--bs-primary-border-subtle); background: color-mix(in srgb, var(--bs-primary-bg-subtle) 55%, var(--bs-body-bg)); }
.qrow.live { border-color: var(--bs-success-border-subtle); background: color-mix(in srgb, var(--bs-success-bg-subtle) 60%, var(--bs-body-bg)); }
.qrow.flash { --flash-bg: color-mix(in srgb, var(--bs-warning-bg-subtle) 60%, var(--bs-body-bg)); animation: card-flash 2.5s ease-out; }
.qrow[draggable=true] { cursor: grabbing; }
/* where it lands: a line in the gap — the teacher's zone would cover the shared inset one */
.qrow.drop-before { box-shadow: 0 -4px 0 -1px var(--bs-primary); }
.qrow.drop-after { box-shadow: 0 4px 0 -1px var(--bs-primary); }
.qtop { display: grid; grid-template-columns: var(--q-cols); column-gap: var(--q-gap); row-gap: .1rem; align-items: center; }
.qlead { grid-area: 1 / 1; display: flex; align-items: center; gap: .1rem; font-size: .85rem; font-weight: 600; color: var(--bs-secondary-color); font-variant-numeric: tabular-nums; }
.qgrip { cursor: grab; opacity: .55; }
.qgrip:hover { opacity: 1; }
.qav { grid-area: 1 / 2; display: flex; text-decoration: none; }
.qwho { grid-area: 1 / 3 / 3; min-width: 0; line-height: 1.2; overflow-wrap: anywhere; }
.qname { color: inherit; font-weight: 700; text-decoration: none; }
a.qname:hover, .qav:hover + .qwho a.qname { text-decoration: underline; }
.qyou { margin-left: .35rem; padding: 0 .35rem; border-radius: .6rem; background: var(--bs-primary); color: var(--bs-white); font-size: .68rem; font-weight: 600; vertical-align: .1em; }
.qgroup { display: block; font-size: .75rem; color: var(--bs-secondary-color); }
.other .qname { font-weight: 400; color: var(--bs-secondary-color); }
.other .qav { opacity: .5; }
.qline { grid-area: 1 / 4; }
.qtime { grid-area: 1 / 5; }
.qmore { grid-area: 1 / 6; justify-self: end; }
.qwords { grid-area: 2 / 4 / 3 / -1; font-size: .76rem; color: var(--bs-secondary-color); }
.qlive { grid-area: 3 / 3 / 4 / -1; margin-top: .2rem; font-size: .86rem; font-weight: 600; color: var(--bs-success-text-emphasis); }
.qnote { grid-area: 4 / 3 / 5 / -1; display: flex; gap: .3rem; margin-top: .2rem; font-size: .86rem; white-space: pre-line; overflow-wrap: anywhere; }
.qnote-i { margin-top: .2rem; color: var(--bs-secondary-color); }
.qrow.short { padding-block: .35rem; }
.short .qwho { align-self: start; padding-top: .15rem; }
.short .qmore { grid-column: 8; }
@media (max-width: 575px) {
  .qwho { grid-row: 1; }
  .qtime { grid-column: 4; }
  .qmore { grid-column: 5; }
  .qline { grid-area: 2 / 1 / 3 / -1; margin-top: .3rem; }
  .qwords { grid-area: 3 / 1 / 4 / -1; }
  .qlive { grid-area: 4 / 1 / 5 / -1; }
  .qnote { grid-area: 5 / 1 / 6 / -1; }
  /* the short row on a phone: who and the grade, then the strip with «≈», then the rest with the buttons */
  .short .qmore { grid-column: 5; }
  .short .qline { grid-area: 2 / 1 / 3 / 4; }
  .short .qtime { grid-area: 2 / 4 / 3 / 6; margin-top: .3rem; }
}
</style>
