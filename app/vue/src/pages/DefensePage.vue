<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'

import { useAutosave } from '@core/autosave.js'
import Crumbs from '@core/components/Crumbs.vue'
import DelButton from '@core/components/DelButton.vue'
import GrowArea from '@core/components/GrowArea.vue'
import Icon from '@core/components/Icon.vue'
import { useTitle } from '@core/title.js'
import { lookAs } from '@core/user.js'
import { deleteDefense, getDefense, getDefenseBank } from '../api.js'
import { COINS } from '../catalog.js'
import DefenseAsks from '../components/DefenseAsks.vue'
import DefenseClock from '../components/DefenseClock.vue'
import DefenseGame from '../components/DefenseGame.vue'
import DefenseGrade from '../components/DefenseGrade.vue'
import DefenseHead from '../components/DefenseHead.vue'
import DefenseRates from '../components/DefenseRates.vue'
import DefenseResult from '../components/DefenseResult.vue'
import DefenseScheme from '../components/DefenseScheme.vue'
import DefenseTurn from '../components/DefenseTurn.vue'
import RemarkInput from '../components/RemarkInput.vue'
import RemarkRow from '../components/RemarkRow.vue'
import { inLine, loadVocab, putInLine, stuck, vocab, waiting } from '../defense.js'
import { merged, newer } from '../defenseSeen.js'
import '../defense.css'

// the teacher's desk for one defense (T327 §3), narrow enough to stand beside the game's tab: who and when · what is owed
// from the defenses before · the remarks, dictated at the bottom of their list as in a chat · the questions asked (T449) · impressions in clicks ·
// a note · the result and «send». Every click is saved at once
const route = useRoute()
const router = useRouter()
const d = ref(null)
const error = ref('')
const coinGrade = ref(null)  // what the coins give, from «Гра в числах» to the grade's row (T441)
useTitle(() => d.value?.student.name)
const bank = ref(null)  // own phrases and questions of every defense (T449): read once, the page does without them
const gradeBox = ref()
const asksBox = ref()
const shaped = (x) => ({ scale: 1, seen: {}, phrases: [], asks: [], ...x })
const load = async () => { d.value = shaped(await getDefense(route.params.id)) }
// a click shows at once and sends only what it changed, the saves one at a time (T449). An answer is taken only when no click
// went after it — the first of two quick clicks would take the second back — and never over what is typed: the note, the
// line to the student and the questions are newer here than in any answer
const TYPED = ['note', 'grade_note', 'asks']
const answered = (fresh) => ({ ...Object.fromEntries(Object.entries(fresh).filter(([k]) => !TYPED.includes(k))), seen: newer(d.value.seen, fresh.seen) })
let clicks = 0
async function set(patch) {
  Object.assign(d.value, merged(d.value, patch))
  const mine = ++clicks
  try {
    const fresh = await putInLine(d.value.id, patch)
    if (mine === clicks) Object.assign(d.value, answered(fresh))
    error.value = ''
  } catch (e) {
    error.value = e.message
    reread()
  }
}
// after a failed save and after «Надіслати»: the server's word, with what is typed here kept — a question it has not got too
async function reread() {
  const mine = clicks
  try {
    const fresh = shaped(await inLine(() => getDefense(d.value.id))), was = d.value, at = Object.fromEntries(was.asks.map((a) => [a.id, a]))
    if (mine !== clicks) return Object.assign(was, { remarks: fresh.remarks, debts: fresh.debts })  // the newer click's answer brings the rest
    const asks = fresh.asks.map((a) => (at[a.id] ? { ...a, q: at[a.id].q, note: at[a.id].note } : a))
    Object.assign(was, answered(fresh), { asks: [...asks, ...was.asks.filter((a) => !fresh.asks.some((x) => x.id === a.id))] })
  } catch (e) {
    error.value = e.message
  }
}
const hold = (e) => waiting.value && e.preventDefault()  // a click not on the server yet: closing the tab asks first
window.addEventListener('beforeunload', hold)
onBeforeUnmount(() => window.removeEventListener('beforeunload', hold))
const note = useAutosave(() => putInLine(d.value.id, { note: d.value.note }))
// «Надіслати» goes after what is typed and clicked: the student would get the line, the grade of a second ago
async function typedSaved() {
  const saves = [note, gradeBox.value?.note, asksBox.value?.save].filter((s) => s && s.state.value !== 'saved')
  await Promise.all(saves.map((s) => s.flush()))
  await inLine(() => {})
  return saves.every((s) => s.state.value !== 'failed')
}
function changed(r) {
  for (const list of [d.value.remarks, d.value.debts]) {
    const i = list.findIndex((x) => x.id === r.id)
    if (i >= 0) list[i] = r
  }
}
const removed = (id) => (d.value.remarks = d.value.remarks.filter((r) => r.id !== id))
// a model sorts the new lines a moment after they are added (remark_ai.py): the list is read again, the rest of the page stays
async function added(rows) {
  d.value.remarks.push(...rows)
  if (!vocab.value.ai) return
  for (const ms of [4000, 10000]) setTimeout(async () => { if (d.value) d.value.remarks = (await getDefense(d.value.id)).remarks }, ms)
}
const numberOf = (id) => d.value.remarks.findIndex((r) => r.id === id) + 1
const coins = computed(() => {  // {coin: n} the remarks promise for the rework
  const sum = {}
  for (const r of d.value.remarks) if (r.coin) sum[r.coin] = (sum[r.coin] || 0) + r.amount
  return Object.entries(sum).map(([c, n]) => `${COINS[c]}${n === 1 ? '' : `×${n}`}`).join(' ')
})
const drop = () => deleteDefense(d.value.id).then(() => router.push('/defenses'), (e) => (error.value = e.message))

onMounted(async () => {
  getDefenseBank().then((b) => (bank.value = b), () => (bank.value = { phrases: [], asks: [] }))
  try {
    await Promise.all([loadVocab(), load()])
  } catch (e) {
    error.value = e.message
  }
})
</script>

<template>
  <div class="desk">
    <Crumbs :items="[['/defenses', 'Захисти'], d?.student.name || '…']">
      <button v-if="d" type="button" class="btn btn-outline-secondary btn-sm ms-auto" title="Сторінка зауважень, як її бачить студент"
              @click="lookAs(d.student.nick, '/my/remarks')"><Icon name="eye" /> Очима студента</button>
      <DelButton v-if="d && !d.sent_at" what="захист із його зауваженнями" @yes="drop" />
    </Crumbs>
    <div v-if="error" class="alert alert-danger py-2 seen">{{ error }}</div>
    <div v-if="stuck" class="alert alert-warning py-2 seen">Сервер не відповідає. Зміни чекають тут і збережуться самі — не закривай сторінку</div>
    <template v-if="d && vocab">
      <DefenseHead :d @set="set" />
      <DefenseClock :d @set="set" />
      <DefenseTurn v-if="d.turn" :turn="d.turn" />
      <DefenseGame :nick="d.student.nick" :kind="d.kind" @grade="(g) => (coinGrade = g)" />

      <details v-if="d.debts.length" class="debts" open>
        <summary>З минулих захистів не закрито: {{ d.debts.length }}</summary>
        <RemarkRow v-for="(r, i) in d.debts" :key="r.id" :r :n="i + 1" can @changed="changed" />
      </details>

      <h2 class="h6 mt-4 mb-1">Зауваження <span class="dhint">{{ d.remarks.length || '' }}</span></h2>
      <RemarkRow v-for="(r, i) in d.remarks" :key="r.id" :r :n="i + 1" :start="d.started_at" :like="numberOf(r.hint?.like)" can @changed="changed" @removed="removed" />
      <p v-if="!d.remarks.length" class="dhint my-2">Поки жодного — перше зʼявиться тут, щойно додаси.</p>
      <RemarkInput :id="d.id" class="mt-2" @added="added" />
      <div v-if="coins" class="dhint mt-1">Монетки за доробку, якщо прийняти все: {{ coins }} — у гаманець поки не входять</div>

      <DefenseAsks ref="asksBox" :d :bank @set="set" />

      <h2 class="h6 mt-4 mb-1">Враження <span class="dhint">бачиш лише ти</span></h2>
      <DefenseScheme :d />
      <DefenseRates :d :bank @set="set" />
      <div class="dsub">Нотатка для себе
        <span class="saved">{{ { dirty: '…', saving: 'зберігаю', failed: 'не збереглось' }[note.state.value] }}</span></div>
      <GrowArea v-model="d.note" class="form-control" placeholder="своїми словами: що запамʼятати про цей захист" @input="note.touch()" />

      <h2 class="h6 mt-4 mb-1">Підсумок</h2>
      <DefenseResult :d :before="typedSaved" @set="set" @sent="reread"><DefenseGrade ref="gradeBox" :d :coins="coinGrade" @set="set" /></DefenseResult>
    </template>
  </div>
</template>

<style scoped>
.desk { max-width: 44rem; }
.seen { position: sticky; top: calc(var(--nav-h, 3.5rem) + .5rem); z-index: 5; }  /* the page is long: a save's trouble stays in sight */
.debts { margin-top: .8rem; padding: .3rem .6rem; border: 1px solid var(--bs-warning-border-subtle); border-radius: .45rem;
         background: color-mix(in srgb, var(--bs-warning-bg-subtle) 45%, var(--bs-body-bg)); }
.debts summary { font-size: .86rem; font-weight: 600; }
.saved { margin-left: .5rem; letter-spacing: 0; text-transform: none; }
</style>
