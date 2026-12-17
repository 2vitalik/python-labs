<script setup>
import { computed, onBeforeUnmount, reactive, ref, watch } from 'vue'

import DelButton from '@core/components/DelButton.vue'
import Icon from '@core/components/Icon.vue'
import { moved, useDragSort } from '@core/dragSort.js'
import { plural } from '@core/plural.js'
import { axisOf, dayTitle, hoursOf, near } from '../queue.js'
import QueueDayForm from './QueueDayForm.vue'
import QueueRow from './QueueRow.vue'
import QueueRuler from './QueueRuler.vue'

// a day of the queue (T448): its name, hours and state, the teacher's words for it, then its turns on one scale. The
// teacher drags the rows (the new order goes at once and stays on screen till the queue comes back with it), edits the
// day in place, removes an empty one. `save` hands over a `done` to call once the server took it — the form closes then.
// A day is a panel of its own and its head counts the turns big (T451): where one day ends and how many come is seen from
// afar; `short` — the teacher's short rows, without the day's words to students
const props = defineProps({ day: Object, turns: Array, days: Array, teacher: Boolean, today: String, busy: Boolean,
                            text: { type: Boolean, default: true }, taken: Array, error: String, short: Boolean })
const emit = defineEmits(['start', 'turn', 'remove', 'order', 'save', 'del', 'hold'])
const editing = ref(false)
const local = ref(null)  // ids in the order just dropped, till the queue answers — or fails and the old order comes back
watch(() => props.busy, (b) => !b && (local.value = null))
const shown = computed(() => (local.value ? local.value.map((id) => props.turns.find((t) => t.id === id)).filter(Boolean) : props.turns))
const axis = computed(() => axisOf(props.day, props.turns))
function order(ids) {
  local.value = ids
  emit('order', ids)
}
const drag = useDragSort(({ i: from }, { i: to }) => order(moved(shown.value.map((t) => t.id), from, to)))
const row = (i) => { const { draggable, ...rest } = drag.item(i); return rest }  // eslint-disable-line no-unused-vars -- the row says when it may be taken
const shift = (i, by) => order(moved(shown.value.map((t) => t.id), i, i + by + (by > 0 ? 1 : 0)))
const holds = reactive(new Set())
const hold = (id, on) => (on ? holds.add(id) : holds.delete(id))
const held = computed(() => editing.value || !!drag.state.from || holds.size > 0)
watch(held, (v) => emit('hold', v))
onBeforeUnmount(() => held.value && emit('hold', false))
const save = (patch) => emit('save', patch, () => (editing.value = false))
const count = computed(() => plural(props.turns.length, 'студент', 'студенти', 'студентів'))
</script>

<template>
  <section class="qday" :class="{ teacher, short, hard: day.state === 'hard', past: teacher && day.past, now: day.date === today }">
    <div class="qhead">
      <h3 class="qtitle">{{ dayTitle(day.date) }}<template v-if="teacher && day.past"> — минув, захисту не було</template></h3>
      <span v-if="turns.length" class="qcount"><b>{{ turns.length }}</b>&nbsp;{{ count }}</span>
      <span v-else class="qcount zero">нікого</span>
      <span v-if="near(day.date, today)" class="qnear">{{ near(day.date, today) }}</span>
      <span v-if="hoursOf(day)" class="qmeta">орієнтовно {{ hoursOf(day) }}</span>
      <span v-if="day.state === 'hard'" class="qstate"><Icon name="warn" /> у крайньому разі</span>
      <span v-else-if="day.state === 'shut'" class="qstate"><Icon name="lock" /> набір закрито</span>
      <span v-else-if="day.state === 'hidden'" class="qstate"><Icon name="eyeoff" /> студенти не бачать</span>
      <span v-if="teacher" class="qtools">
        <button type="button" class="iact" title="Змінити день: дата, години, опис, стан" @click="editing = !editing"><Icon name="pencil" /></button>
        <DelButton v-if="!turns.length" what="цей день" @yes="emit('del')" />
      </span>
    </div>
    <QueueDayForm v-if="editing" :day :taken :today :busy :error class="mb-2" @save="save" @cancel="editing = false" />
    <p v-else-if="text && !short && day.text" class="qtext">{{ day.text }}</p>
    <template v-if="shown.length">
      <div class="qrulerrow"><QueueRuler :axis class="qruler-cell" /></div>
      <QueueRow v-for="(t, i) in shown" :key="t.id" v-bind="teacher ? row(i) : {}" :t :n="i + 1" :axis :day :teacher :days :today :busy :short
                :last="i === shown.length - 1" @start="emit('start', t)" @at="(h) => emit('turn', t.id, { at: h })"
                @move="(id) => emit('turn', t.id, { day: id })" @up="shift(i, -1)" @down="shift(i, 1)" @remove="emit('remove', t.id)"
                @hold="(on) => hold(t.id, on)" />
    </template>
  </section>
</template>

<style scoped>
.qday { --q-gap: .5rem; --q-pad: .6rem; --q-cols: 1.3rem 28px 10.5rem minmax(0, 1fr) 4.4rem; margin-bottom: 1.1rem; padding: .55rem .6rem .2rem;
        border: 1px solid var(--bs-border-color); border-radius: .6rem; background: var(--bs-tertiary-bg); }
.qday.teacher { --q-cols: 2.3rem 28px 10.5rem minmax(0, 1fr) 4.4rem 1.6rem; }
.qday.teacher.short { --q-cols: 2.3rem 28px 10.5rem minmax(0, 1fr) 4.4rem 4.2rem 4.6rem 1.6rem; }
.qday.now { border-color: var(--bs-primary-border-subtle); box-shadow: inset 4px 0 0 var(--bs-primary); }
.qhead { display: flex; flex-wrap: wrap; align-items: center; gap: .2rem .6rem; margin-bottom: .35rem; }
.qtitle { margin: 0; font-size: 1.2rem; font-weight: 700; }
/* how many come that day — seen from afar */
.qcount { padding: .05rem .6rem; border-radius: 99px; background: var(--bs-primary); color: var(--bs-white); font-size: .82rem; font-weight: 600; white-space: nowrap; }
.qcount b { font-size: 1.05rem; font-variant-numeric: tabular-nums; }
.qcount.zero { background: none; box-shadow: inset 0 0 0 1px var(--bs-border-color); color: var(--bs-secondary-color); }
.qtitle::first-letter { text-transform: uppercase; }
.qnear { padding: 0 .4rem; border-radius: .6rem; background: var(--bs-primary-bg-subtle); color: var(--bs-primary-text-emphasis); font-size: .72rem; font-weight: 600; }
.qmeta, .qstate { font-size: .8rem; color: var(--bs-secondary-color); white-space: nowrap; }
.qstate { font-weight: 600; }
.qtools { display: inline-flex; align-self: center; margin-left: auto; }
.hard .qtitle, .hard .qtext { color: var(--bs-secondary-color); }
.past .qtitle { color: color-mix(in srgb, var(--bs-orange) 80%, var(--bs-body-color)); }
.past .qcount { background: color-mix(in srgb, var(--bs-orange) 85%, var(--bs-body-color)); }
.qtext { margin: .15rem 0 .2rem; font-size: .86rem; white-space: pre-line; }
.qrulerrow { display: grid; grid-template-columns: var(--q-cols); column-gap: var(--q-gap); padding: .2rem calc(var(--q-pad) + 1px) 0; }
.qruler-cell { grid-column: 4; }
@media (max-width: 575px) {
  .qday { --q-cols: 1.3rem 28px minmax(0, 1fr) auto; }
  .qday.teacher { --q-cols: 2.1rem 28px minmax(0, 1fr) auto auto; }
  .qday.teacher.short { --q-cols: 2.1rem 28px minmax(0, 1fr) auto 1.6rem; }
  .qruler-cell { grid-column: 1 / -1; }
}
</style>
