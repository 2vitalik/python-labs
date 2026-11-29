<script setup>
import { computed } from 'vue'

import Tip from '@core/components/Tip.vue'
import { fmtWhen } from '@core/labs.js'
import { bandOf, needFor, PLANS, wordOf } from '../defensePlan.js'
import { allOf, woodOf } from '../grade.js'

// the plan of defense over the wallet and the grade (T425, Vitalik's words 2026-11-29): each defense wants its ☘️ by the
// deadlines 3 and 4 (¾ and all of its band's floor, T423); a deadline counts for the defenses its day's ☘️ reached, so a
// higher one later costs it −3. Red while the owner has not chosen. The teacher looks at another without saving (usePlan);
// a passed deadline — the number it had, no verdict (T423)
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
const status = computed(() => {
  if (props.teacher) return props.chosen ? `Студент обрав «${wordOf(props.chosen)}»` : 'Студент ще не обрав'
  if (!props.mine || !props.chosen || !next.value) return ''
  const need = needFor(props.plan, next.value.lab), lack = need - now.value
  return `Для «${wordOf(props.plan)}» до дедлайну ${next.value.lab} треба ${need} ☘️: зараз ${fmt(now.value)}` + (lack > 0 ? `, ще ${fmt(lack)}` : ' ✓')
})
</script>

<template>
  <div class="plan-box" :class="{ red }" data-dock>
    <div class="title">🎯 На який захист ідеш?<span class="tip-dock" /></div>
    <p v-if="red" class="ask">Обери, на що орієнтуєшся, — змінити можна будь-коли.</p>
    <div class="grid" :style="{ '--rows': 2 + ahead.length, '--n': 1 + ahead.length }" role="radiogroup" aria-label="план захисту">
      <div class="col lbls" aria-hidden="true">
        <span /><span>оцінка</span>
        <span v-for="r in ahead" :key="r.lab">дедлайн {{ r.lab }}<small v-if="r.due">{{ fmtWhen(r.due, true) }}</small></span>
      </div>
      <button v-for="c in cols" :key="c.id" type="button" role="radio" class="col opt" :class="{ on: plan === c.id, theirs: teacher && chosen === c.id }"
              :aria-checked="plan === c.id" :title="c.tip" :disabled="saving" @click="$emit('pick', c.id)">
        <b>{{ c.icon }} {{ c.word }}</b>
        <span class="band">{{ c.band }}</span>
        <span v-for="n in c.needs" :key="n.lab" class="need">{{ n.need }} ☘️<i v-if="n.ok" class="ok"> ✓</i></span>
      </button>
    </div>
    <p class="rule">‼️ <template v-if="next">Дедлайн {{ next.lab }} зараховується лише для захистів, на які вистачило ☘️. Підеш потім на вищий — дедлайн пропущено, мінус 3&nbsp;бали.</template>
      <template v-else>Захист, вищий за той, на який вистачило ☘️ на дедлайні, — пропущений дедлайн, мінус 3&nbsp;бали за кожен.</template></p>
    <p v-if="status" class="status">{{ status }}<template v-if="teacher && plan && plan !== chosen"> · дивишся «{{ wordOf(plan) }}», не зберігається</template></p>
    <p v-for="r in past" :key="r.lab" class="status">Дедлайн {{ r.lab }} минув — тоді було {{ fmt(r.wood || 0) }} ☘️</p>
    <Tip id="plan-how" folded>
      <ul>
        <li>вибір — лише орієнтир: змінити можна будь-коли</li>
        <li>рахуються <b>☘️ на день дедлайну</b>, не вибір: обрав демку, а ☘️ вистачило на асинхронний — дедлайн є й для нього</li>
        <li>приклад: на дедлайн 3 — 50 ☘️ → демка ✓ асинхронний ✓, онлайн — дедлайн 3 пропущено, мінус 3</li>
        <li>☘️ — заявлене, що підтвердиться перевіркою</li>
        <li>дедлайн 4 — так само, числа в рядку «дедлайн 4» · <RouterLink to="/score#pace">Бали → Темп</RouterLink></li>
      </ul>
    </Tip>
  </div>
</template>

<style scoped>
.plan-box { padding: .55rem .75rem .6rem; border: 1px solid var(--bs-border-color); border-radius: .5rem; }
.plan-box.red { border: 2px solid var(--bs-danger); background: var(--bs-danger-bg-subtle); }
.title { display: flex; align-items: center; gap: .3rem; font-size: 1.1rem; font-weight: 700; }
.red .title, .red .rule { color: var(--bs-danger-text-emphasis); }
.ask { margin: .1rem 0 0; }
/* a card per defense, its lines in the rows of the labels on the left; a phone's width turns it round — a row per defense
   under a line of the labels (subgrid both ways: the same markup) */
.grid { display: grid; grid-template-columns: max-content repeat(3, minmax(0, 11rem)); grid-template-rows: repeat(var(--rows), auto); gap: .1rem .4rem; margin: .5rem 0 .45rem; }
.col { display: grid; grid-row: 1 / span var(--rows); grid-template-rows: subgrid; align-items: center; }
.lbls { font-size: .78rem; color: var(--bs-secondary-color); line-height: 1.15; }
@media (max-width: 575px) {
  .grid { grid-template-columns: minmax(0, 1fr) repeat(var(--n), auto); grid-template-rows: none; gap: .3rem .6rem; }
  .col { grid-row: auto; grid-column: 1 / -1; grid-template-rows: none; grid-template-columns: subgrid; }
  .lbls { text-align: center; }
  .opt { padding: .35rem .5rem; }
  .opt b { justify-self: start; }
}
.lbls small { display: block; font-size: .74rem; font-weight: 600; color: var(--bs-body-color); }
.opt { justify-items: center; padding: .35rem .3rem; border: 1px solid var(--bs-border-color); border-radius: .45rem; background: var(--bs-body-bg);
       color: inherit; font-variant-numeric: tabular-nums; line-height: 1.2; text-align: center; }
.opt:hover:not(:disabled) { border-color: var(--bs-secondary-color); }
.opt.on { outline: 2px solid var(--bs-primary); outline-offset: -1px; background: var(--bs-primary-bg-subtle); }
.opt.theirs:not(.on) { outline: 1px dashed var(--bs-primary); outline-offset: -1px; }
.opt b { font-size: .9rem; white-space: nowrap; }
.band { font-size: .8rem; color: var(--bs-secondary-color); }
.need { font-size: .9rem; font-weight: 600; }
.ok { font-style: normal; color: var(--bs-success-text-emphasis); }
.rule { margin: 0; font-weight: 600; }
.status { margin: .2rem 0 0; font-size: .85rem; color: var(--bs-secondary-color); }
.plan-box :deep(.tipbox) { margin-top: .4rem; font-size: .8rem; }
/* a 360 px phone: the names would run into the grades */
@media (max-width: 575px) { .grid { column-gap: .35rem; } .opt b { font-size: .8rem; } }
</style>
