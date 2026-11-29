<script setup>
import { computed } from 'vue'

import Tip from '@core/components/Tip.vue'
import { fmtWhen } from '@core/labs.js'
import { bandOf, needFor, PLANS, wordOf } from '../defensePlan.js'
import { allOf, woodOf } from '../grade.js'

// the plan of defense over the wallet and the grade (T425, T427): a card per defense — its grade, a gap, the ☘️ it wants
// by each deadline ahead side by side (¾ and all of its band's floor, T423), each card saying what its numbers are. A
// deadline counts for the defenses its day's ☘️ reached, so a higher one later costs it −3. Red while the owner has not
// chosen; chosen and short — a red line under the cards (Vitalik, 2026-11-30). The teacher looks at another without
// saving (usePlan); a passed deadline — the number it had, no verdict (T423)
const props = defineProps({ coins: Object, plan: String, chosen: String, saving: Boolean, mine: Boolean, teacher: Boolean })
defineEmits(['pick'])
const fmt = (n) => String(+(+n).toFixed(1)).replace('.', ',')
const now = computed(() => woodOf(allOf(props.coins)))
const ahead = computed(() => (props.coins?.trail || []).filter((r) => !r.past))
const past = computed(() => (props.coins?.trail || []).filter((r) => r.past))
const next = computed(() => ahead.value[0])
const cols = computed(() => PLANS.map((p) => ({ ...p, band: bandOf(p.id).join('–'),
  needs: ahead.value.map((r) => ({ lab: r.lab, need: needFor(p.id, r.lab), ok: r === next.value && now.value >= needFor(p.id, r.lab) })) })))
const red = computed(() => props.mine && !props.chosen)
const mineLine = computed(() => {
  if (!props.mine || !props.chosen || !next.value) return null
  const need = needFor(props.plan, next.value.lab), lack = need - now.value, w = wordOf(props.plan), lab = next.value.lab
  return lack > 0 ? { short: true, text: `⚠️ Обрано «${w}», а на дедлайн ${lab} бракує ${fmt(lack)} ☘️: є ${fmt(now.value)} з ${need}` }
    : { short: false, text: `✓ Обрано «${w}»: на дедлайн ${lab} ☘️ вистачає — є ${fmt(now.value)} з ${need}` }
})
</script>

<template>
  <div class="plan-box" :class="{ red }" data-dock>
    <div class="title">🎯 На який захист ідеш?<span class="tip-dock" /></div>
    <p v-if="red" class="ask">Обери, на що орієнтуєшся, — змінити можна будь-коли</p>
    <div class="grid" role="radiogroup" aria-label="план захисту">
      <button v-for="c in cols" :key="c.id" type="button" role="radio" class="opt" :class="{ on: plan === c.id, theirs: teacher && chosen === c.id }"
              :aria-checked="plan === c.id" :title="c.tip" :disabled="saving" @click="$emit('pick', c.id)">
        <span class="head"><b>{{ c.icon }} {{ c.word }}</b><span class="band"><small>оцінка</small> {{ c.band }}</span></span>
        <span v-if="c.needs.length" class="needs">
          <span v-for="n in c.needs" :key="n.lab" class="need"><small>дедлайн {{ n.lab }}</small><span>{{ n.need }} ☘️<i v-if="n.ok" class="ok"> ✓</i></span></span>
        </span>
      </button>
    </div>
    <div class="rules">
      <p><span>⏰</span><span v-if="next">Дедлайн {{ next.lab }}<template v-if="next.due"> ({{ fmtWhen(next.due, true) }})</template> зараховується лише для захистів, на які вистачило ☘️</span>
        <span v-else>Дедлайн зараховано лише для захистів, на які тоді вистачило ☘️</span></p>
      <p><span>‼️</span><span>Підеш потім на вищий — дедлайн пропущено, мінус 3&nbsp;бали<template v-if="!next"> за кожен</template></span></p>
    </div>
    <p v-if="mineLine" class="status" :class="mineLine.short ? 'short' : 'enough'">{{ mineLine.text }}</p>
    <p v-if="teacher" class="status">{{ chosen ? `Студент обрав «${wordOf(chosen)}»` : 'Студент ще не обрав' }}<template v-if="plan && plan !== chosen"> · дивишся «{{ wordOf(plan) }}», не зберігається</template></p>
    <p v-for="r in past" :key="r.lab" class="status">Дедлайн {{ r.lab }} минув — тоді було {{ fmt(r.wood || 0) }} ☘️</p>
    <Tip id="plan-how" folded>
      <ul>
        <li>вибір — лише орієнтир: змінити можна будь-коли</li>
        <li>рахуються <b>☘️ на день дедлайну</b>, не вибір</li>
        <li>приклад: на дедлайн 3 — 50 ☘️ → демка ✓ асинхронний ✓, онлайн — мінус 3</li>
        <li>☘️ — заявлене, що підтвердиться перевіркою · <RouterLink to="/score#pace">Бали → Темп</RouterLink></li>
      </ul>
    </Tip>
  </div>
</template>

<style scoped>
.plan-box { padding: .55rem .75rem .6rem; border: 1px solid var(--bs-border-color); border-radius: .5rem; }
.plan-box.red { border: 2px solid var(--bs-danger); background: var(--bs-danger-bg-subtle); }
.title { display: flex; align-items: center; gap: .3rem; font-size: 1.1rem; font-weight: 700; }
.red .title, .red .rules { color: var(--bs-danger-text-emphasis); }
.ask { margin: .1rem 0 0; font-size: .85rem; }
/* a card per defense: name and grade, a gap, the ☘️ of each deadline side by side; a phone — a row each, ☘️ at the right */
.grid { display: grid; grid-template-columns: repeat(3, minmax(0, 11rem)); gap: .4rem; margin: .5rem 0 .45rem; }
.opt { display: flex; flex-direction: column; align-items: center; gap: .5rem; padding: .4rem .35rem .45rem; border: 1px solid var(--bs-border-color);
       border-radius: .45rem; background: var(--bs-body-bg); color: inherit; font-variant-numeric: tabular-nums; line-height: 1.2; text-align: center; }
.opt:hover:not(:disabled) { border-color: var(--bs-secondary-color); }
.opt.on { outline: 2px solid var(--bs-primary); outline-offset: -1px; background: var(--bs-primary-bg-subtle); }
.opt.theirs:not(.on) { outline: 1px dashed var(--bs-primary); outline-offset: -1px; }
.head { display: flex; flex-direction: column; align-items: center; gap: .1rem; }
.head b { font-size: .9rem; white-space: nowrap; }
.band { font-size: .85rem; }
small { font-size: .68rem; font-weight: 400; color: var(--bs-secondary-color); }
.needs { display: flex; justify-content: center; gap: .9rem; }
.need { display: flex; flex-direction: column; align-items: center; gap: .05rem; min-width: 4rem; font-size: .9rem; font-weight: 600; white-space: nowrap; }
.ok { font-style: normal; color: var(--bs-success-text-emphasis); }
.rules { font-size: .85rem; font-weight: 600; line-height: 1.3; }
.rules p { display: flex; gap: .4rem; margin: 0; }
.rules p + p { margin-top: .15rem; }
.status { margin: .3rem 0 0; font-size: .82rem; color: var(--bs-secondary-color); }
.status.short { font-weight: 600; color: var(--bs-danger-text-emphasis); }
.status.enough { color: var(--bs-success-text-emphasis); }
.plan-box :deep(.tipbox) { margin-top: .4rem; font-size: .8rem; }
@media (max-width: 575px) {
  .grid { grid-template-columns: minmax(0, 1fr); gap: .3rem; }
  .opt { flex-direction: row; justify-content: space-between; padding: .35rem .6rem; text-align: start; }
  .head { align-items: flex-start; }
  .needs { gap: .7rem; }
}
</style>
