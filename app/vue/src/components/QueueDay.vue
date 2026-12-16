<script setup>
import { computed, onBeforeUnmount, reactive, ref, watch } from 'vue'

import DelButton from '@core/components/DelButton.vue'
import Icon from '@core/components/Icon.vue'
import { moved, useDragSort } from '@core/dragSort.js'
import { axisOf, dayTitle, hoursOf, near } from '../queue.js'
import QueueDayForm from './QueueDayForm.vue'
import QueueRow from './QueueRow.vue'
import QueueRuler from './QueueRuler.vue'

// a day of the queue (T448): its name, hours and state, the teacher's words for it, then its turns on one scale. The
// teacher drags the rows (the new order goes at once and stays on screen till the queue comes back with it), edits the
// day in place, removes an empty one. `save` hands over a `done` to call once the server took it — the form closes then
const props = defineProps({ day: Object, turns: Array, days: Array, teacher: Boolean, today: String, busy: Boolean,
                            text: { type: Boolean, default: true }, taken: Array, error: String })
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
</script>

<template>
  <section class="qday" :class="{ teacher, hard: day.state === 'hard', past: teacher && day.past }">
    <div class="qhead">
      <h3 class="qtitle">{{ dayTitle(day.date) }}<template v-if="teacher && day.past"> — минув, захисту не було: {{ turns.length }}</template></h3>
      <span v-if="near(day.date, today)" class="qnear">{{ near(day.date, today) }}</span>
      <span class="qmeta">{{ [hoursOf(day) && `орієнтовно ${hoursOf(day)}`, turns.length && `у черзі: ${turns.length}`].filter(Boolean).join(' · ') }}</span>
      <span v-if="day.state === 'hard'" class="qstate"><Icon name="warn" /> у крайньому разі</span>
      <span v-else-if="day.state === 'shut'" class="qstate"><Icon name="lock" /> набір закрито</span>
      <span v-else-if="day.state === 'hidden'" class="qstate"><Icon name="eyeoff" /> студенти не бачать</span>
      <span v-if="teacher" class="qtools">
        <button type="button" class="iact" title="Змінити день: дата, години, опис, стан" @click="editing = !editing"><Icon name="pencil" /></button>
        <DelButton v-if="!turns.length" what="цей день" @yes="emit('del')" />
      </span>
    </div>
    <QueueDayForm v-if="editing" :day :taken :today :busy :error class="mb-2" @save="save" @cancel="editing = false" />
    <p v-else-if="text && day.text" class="qtext">{{ day.text }}</p>
    <template v-if="shown.length">
      <div class="qrulerrow"><QueueRuler :axis class="qruler-cell" /></div>
      <QueueRow v-for="(t, i) in shown" :key="t.id" v-bind="teacher ? row(i) : {}" :t :n="i + 1" :axis :day :teacher :days :today :busy
                :last="i === shown.length - 1" @start="emit('start', t)" @at="(h) => emit('turn', t.id, { at: h })"
                @move="(id) => emit('turn', t.id, { day: id })" @up="shift(i, -1)" @down="shift(i, 1)" @remove="emit('remove', t.id)"
                @hold="(on) => hold(t.id, on)" />
    </template>
    <p v-else class="qempty">Поки нікого.</p>
  </section>
</template>

<style scoped>
.qday { --q-gap: .5rem; --q-pad: .6rem; --q-cols: 1.3rem 28px 10.5rem minmax(0, 1fr) 4.4rem; margin-bottom: 1.4rem; }
.qday.teacher { --q-cols: 2.3rem 28px 10.5rem minmax(0, 1fr) 4.4rem 1.6rem; }
.qhead { display: flex; flex-wrap: wrap; align-items: baseline; gap: .15rem .6rem; }
.qtitle { margin: 0; font-size: 1rem; font-weight: 600; }
.qtitle::first-letter { text-transform: uppercase; }
.qnear { padding: 0 .4rem; border-radius: .6rem; background: var(--bs-primary-bg-subtle); color: var(--bs-primary-text-emphasis); font-size: .72rem; font-weight: 600; }
.qmeta, .qstate { font-size: .8rem; color: var(--bs-secondary-color); white-space: nowrap; }
.qstate { font-weight: 600; }
.qtools { display: inline-flex; align-self: center; margin-left: auto; }
.hard .qtitle, .hard .qtext { color: var(--bs-secondary-color); }
.past .qtitle { color: color-mix(in srgb, var(--bs-orange) 80%, var(--bs-body-color)); }
.qtext { margin: .15rem 0 .2rem; font-size: .86rem; white-space: pre-line; }
.qrulerrow { display: grid; grid-template-columns: var(--q-cols); column-gap: var(--q-gap); padding: .2rem calc(var(--q-pad) + 1px) 0; }
.qruler-cell { grid-column: 4; }
.qempty { margin: .3rem 0 0; font-size: .86rem; color: var(--bs-secondary-color); }
@media (max-width: 575px) {
  .qday { --q-cols: 1.3rem 28px minmax(0, 1fr) auto; }
  .qday.teacher { --q-cols: 2.1rem 28px minmax(0, 1fr) auto auto; }
  .qruler-cell { grid-column: 1 / -1; }
}
</style>
