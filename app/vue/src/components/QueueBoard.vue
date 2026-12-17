<script setup>
import { computed, nextTick, reactive, ref, watch } from 'vue'
import { useRouter } from 'vue-router'

import { light } from '@core/anchors.js'
import { load, save } from '@core/local.js'
import Icon from '@core/components/Icon.vue'
import Tip from '@core/components/Tip.vue'
import { deleteMyTurn, deleteQueueDay, deleteTurn, postQueueDay, putMyTurn, putQueueDay, putQueueOrder, putTurn, startTurn } from '../api.js'
import { loadCatalog } from '../catalog.js'
import { useQueue } from '../queue.js'
import QueueDay from './QueueDay.vue'
import QueueDayForm from './QueueDayForm.vue'
import QueueForm from './QueueForm.vue'
import QueueMine from './QueueMine.vue'

// the queue to a defense (T448): a student's own turn on top (or the form to sign up), then the days with their turns;
// the teacher adds and edits days, orders the rows, starts a defense from a row. Days gone by with someone still waiting
// come first to the teacher; such a day with nobody — not at all
const props = defineProps({ teacher: Boolean })
const router = useRouter()
const { q, error, busy, hold, run } = useQueue()
if (props.teacher) loadCatalog().catch(() => {})  // the grade's scale for «за заявленим»
const turnsOf = (id) => q.value.turns.filter((t) => t.day === id)
const days = computed(() => (!props.teacher ? q.value.days
  : [...q.value.days.filter((d) => d.past && turnsOf(d.id).length), ...q.value.days.filter((d) => !d.past)]))
const ahead = computed(() => q.value.days.filter((d) => !d.past))
const taken = computed(() => q.value.days.map((d) => d.date))
const mine = computed(() => q.value?.turns.find((t) => t.id === q.value.mine) || null)
const myDay = computed(() => mine.value && q.value.days.find((d) => d.id === mine.value.day))
const place = computed(() => (mine.value ? turnsOf(mine.value.day).indexOf(mine.value) + 1 : 0))
const choosable = computed(() => ahead.value.some((d) => d.state === 'open' || d.state === 'hard'))
const signing = ref(false)  // the student's form; open at once to the one who has neither signed up nor defended yet
const adding = ref(false)  // the teacher's new day
watch(() => !!q.value, () => (signing.value = !props.teacher && !mine.value && !q.value.been && choosable.value), { once: true })
const holds = reactive(new Set())
// the teacher's rows in full or short (T451), remembered in this browser
const short = ref(props.teacher && load('queue-short') === '1')
watch(short, (v) => save('queue-short', v ? '1' : ''))
watch(() => holds.size > 0 || signing.value || adding.value, (v) => (hold.value = v))

// the row lights up where it stands — only when it is in sight: the page does not move
async function signed(payload) {
  if (!(await run(putMyTurn(payload)))) return
  signing.value = false
  await nextTick()
  const el = document.getElementById(`turn-${q.value.mine}`), r = el?.getBoundingClientRect()
  if (r && r.bottom > 0 && r.top < innerHeight) light([el])
}
async function added(patch) { if (await run(postQueueDay(patch))) adding.value = false }
async function saved(day, patch, done) { if (await run(putQueueDay(day.id, patch))) done() }
async function start(t) {
  busy.value = true
  try {
    router.push(`/defenses/${(await startTurn(t.id)).defense}`)
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <div v-if="q">
    <template v-if="!teacher">
      <QueueForm v-if="signing" :days="q.days" :turns="q.turns" :today="q.today" :turn="mine" :busy :error class="mb-3"
                 @save="signed" @cancel="signing = false" />
      <QueueMine v-else-if="mine" :turn="mine" :day="myDay" :place :today="q.today" class="mb-3"
                 @edit="signing = true" @cancel="run(deleteMyTurn())" />
      <button v-else-if="choosable" type="button" class="btn btn-add mb-3" @click="signing = true"><Icon name="plus" /> Записатись на захист</button>
    </template>
    <section data-dock>
      <div class="qbar">
        <h2 class="h5 mb-0">Черга<span class="tip-dock ms-1" /></h2>
        <span class="qlegend"><i class="ok" />зручно <i class="meh" />ще можу <i class="at" />орієнтовний час</span>
        <span v-if="teacher" class="btn-group btn-group-sm ms-auto" role="group" aria-label="вигляд черги">
          <button type="button" class="btn" :class="short ? 'btn-outline-secondary' : 'btn-secondary'" title="Під кожним рядком — гра, монетки, оцінка, на що йде"
                  @click="short = false"><Icon name="cardsopen" /> Повністю</button>
          <button type="button" class="btn" :class="short ? 'btn-secondary' : 'btn-outline-secondary'" title="Рядок на студента: час, нотатка, оцінка, на що йде; решта — під мишкою на оцінці"
                  @click="short = true"><Icon name="cardsshut" /> Коротко</button>
        </span>
        <button v-if="teacher" type="button" class="btn btn-sm btn-add" :disabled="adding" @click="adding = true"><Icon name="plus" /> День</button>
      </div>
      <Tip id="queue-order" folded class="mb-2">Порядок — як записались; викладач може переставити: хто коли може й хто довше чекатиме. Час «≈» — орієнтовний.</Tip>
      <div v-if="error && !signing && !adding" class="alert alert-danger py-2">{{ error }}</div>
      <QueueDayForm v-if="adding" :taken :today="q.today" :busy :error class="mb-3" @save="added" @cancel="adding = false" />
      <QueueDay v-for="d in days" :key="d.id" :day="d" :turns="turnsOf(d.id)" :days="ahead" :teacher :today="q.today" :busy :taken :error
                :text="teacher || !signing" :short @start="start" @turn="(id, patch) => run(putTurn(id, patch))" @remove="(id) => run(deleteTurn(id))"
                @order="(ids) => run(putQueueOrder(d.id, ids))" @save="(patch, done) => saved(d, patch, done)" @del="run(deleteQueueDay(d.id))"
                @hold="(on) => (on ? holds.add(d.id) : holds.delete(d.id))" />
      <p v-if="!days.length && !adding" class="qnone">{{ teacher ? 'Додай перший день — студенти побачать його на цій самій сторінці й зможуть записатись.'
        : 'Днів для захисту поки нема — зʼявляться тут.' }}</p>
    </section>
  </div>
</template>

<style scoped>
.qbar { display: flex; flex-wrap: wrap; align-items: center; gap: .3rem 1rem; margin-bottom: .7rem; }
.qlegend { display: inline-flex; align-items: center; gap: .3rem; font-size: .74rem; color: var(--bs-secondary-color); white-space: nowrap; }
.qlegend i { display: inline-block; width: 1.1rem; height: .55rem; border-radius: 99px; }
.qlegend i:not(:first-child) { margin-left: .5rem; }
.qlegend .ok { background: var(--strip-ok); }
.qlegend .meh { background: var(--strip-meh); }
.qlegend .at { width: 2px; height: .9rem; border-radius: 1px; background: var(--bs-primary); }
.qnone { margin: 1rem 0; color: var(--bs-secondary-color); text-align: center; }
</style>
