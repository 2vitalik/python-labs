<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import Tip from '@core/components/Tip.vue'
import { bandOf, needFor, PLANS, wordOf } from '../defensePlan.js'
import { allOf, woodOf } from '../grade.js'
import PlanRules from './PlanRules.vue'

// the plan of defense over the wallet and the grade (T425, T427, T428): a card per defense — its grade, a gap, the ☘️ it
// wants by each deadline ahead (¾ and all of its band's floor, T423). The next deadline's ☘️ wear a green tick wherever the
// game has enough and, on the picked card alone, a red cross when it has not; the same verdict in words is the first line
// under the cards, the rule in a frame under it. Red all over while the owner has not chosen. The teacher looks at another
// plan without saving (usePlan); a passed deadline — the number it had, no verdict (T423)
const props = defineProps({ coins: Object, plan: String, chosen: String, saving: Boolean, mine: Boolean, teacher: Boolean, defended: Boolean,
  counted: Boolean })  // the grade for the labs is out (T545): its own rows tell of the deadlines, the rule steps aside
defineEmits(['pick'])
const fmt = (n) => String(+(+n).toFixed(1)).replace('.', ',')
const now = computed(() => +woodOf(allOf(props.coins)).toFixed(1))  // as it is written: never «бракує 0»
const ahead = computed(() => (props.coins?.trail || []).filter((r) => !r.past))
const past = computed(() => (props.coins?.trail || []).filter((r) => r.past))
const next = computed(() => ahead.value[0])
const lackOf = (id) => (next.value ? needFor(id, next.value.lab) - now.value : 0)
const mark = (id, r) => (r !== next.value ? '' : lackOf(id) <= 0 ? 'good' : id === props.plan ? 'bad' : '')
const cols = computed(() => PLANS.map((p) => ({ ...p, band: bandOf(p.id).join('–'), short: p.id === props.plan && lackOf(p.id) > 0,
  needs: ahead.value.map((r) => ({ lab: r.lab, need: needFor(p.id, r.lab), mark: mark(p.id, r) })) })))
const red = computed(() => props.mine && !props.chosen && !props.defended)  // after a defense with a grade the question is answered (T441)
const verdict = computed(() => {
  if (!props.mine || !props.chosen || !next.value) return null
  const need = needFor(props.plan, next.value.lab), lack = lackOf(props.plan), lab = next.value.lab, w = wordOf(props.plan)
  return lack > 0 ? { mark: 'bad', text: `Обрано «${w}», а на дедлайн ${lab} бракує ${fmt(lack)}\u00a0☘️ — є лише ${fmt(now.value)} з ${need}` }
    : { mark: 'good', text: `Обрано «${w}»: ☘️ на дедлайн ${lab} вистачає — є ${fmt(now.value)}, треба ${need}` }
})
</script>

<template>
  <div class="plan-box" :class="{ red }" data-dock>
    <div class="title">🎯 На який захист ідеш?<span class="tip-dock" /></div>
    <p v-if="red" class="ask">Обери, на що орієнтуєшся, — змінити можна будь-коли</p>
    <div class="grid" role="radiogroup" aria-label="план захисту">
      <button v-for="c in cols" :key="c.id" type="button" role="radio" class="opt" :class="{ on: plan === c.id, short: c.short, theirs: teacher && chosen === c.id }"
              :aria-checked="plan === c.id" :title="c.tip" :disabled="saving" @click="$emit('pick', c.id)">
        <span class="head"><b>{{ c.icon }} {{ c.word }}</b><span class="band"><small>оцінка</small> {{ c.band }}</span></span>
        <span v-if="c.needs.length" class="needs">
          <span v-for="n in c.needs" :key="n.lab" class="need" :class="n.mark"><small>дедлайн {{ n.lab }}</small><span class="num">{{ n.need }} ☘️<Icon v-if="n.mark" :name="n.mark" class="sign" /></span></span>
        </span>
      </button>
    </div>
    <p v-if="verdict" class="verdict" :class="verdict.mark"><Icon :name="verdict.mark" class="sign" /><span>{{ verdict.text }}</span></p>
    <RouterLink v-if="mine && chosen === 'online'" to="/defenses" class="signup"><Icon name="calendar" /> Запис на захист: день і черга →</RouterLink>
    <p v-if="teacher" class="status">{{ chosen ? `Студент обрав «${wordOf(chosen)}»` : 'Студент ще не обрав' }}<template v-if="plan && plan !== chosen"> · дивишся «{{ wordOf(plan) }}», не зберігається</template></p>
    <PlanRules v-if="!counted" :next />
    <p v-for="r in past" :key="r.lab" class="status">Дедлайн {{ r.lab }} минув — тоді було {{ fmt(r.wood || 0) }} ☘️</p>
    <Tip id="plan-how" folded>
      <ul>
        <li>вибір — лише орієнтир: змінити можна будь-коли</li>
        <li>рахуються <b>☘️ на день дедлайну</b>, не вибір</li>
        <li>приклад: на дедлайн 3 — 50 ☘️ → демка ✓ асинхронний ✓, онлайн — пропущено</li>
        <li>☘️ — заявлене, що підтвердиться перевіркою · <RouterLink to="/score#pace">Бали → Темп</RouterLink></li>
      </ul>
    </Tip>
  </div>
</template>

<style scoped>
.plan-box { padding: .55rem .75rem .65rem; border: 1px solid var(--bs-border-color); border-radius: .5rem; }
.plan-box.red { border: 2px solid var(--bs-danger); background: var(--bs-danger-bg-subtle); }
.plan-box.red :deep(.rules) { background: var(--bs-body-bg); }
.title { display: flex; align-items: center; gap: .3rem; font-size: 1.1rem; font-weight: 700; }
.red .title { color: var(--bs-danger-text-emphasis); }
.ask { margin: .1rem 0 0; font-size: .85rem; }
/* a card per defense across the block: name and grade, a gap, the ☘️ of each deadline side by side; a phone — a row each, ☘️ at the right */
.grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .5rem; margin: .5rem 0; }
.opt { display: flex; flex-direction: column; align-items: center; gap: .5rem; padding: .45rem .35rem .5rem; border: 1px solid var(--bs-border-color);
       border-radius: .45rem; background: var(--bs-body-bg); color: inherit; font-variant-numeric: tabular-nums; line-height: 1.2; text-align: center; }
.opt:hover:not(:disabled) { border-color: var(--bs-secondary-color); }
.opt.on { outline: 2px solid var(--bs-primary); outline-offset: -1px; background: var(--bs-primary-bg-subtle); }
.opt.on.short { outline-color: var(--bs-danger); background: color-mix(in srgb, var(--bs-danger-bg-subtle) 70%, var(--bs-body-bg)); }
.opt.theirs:not(.on) { outline: 1px dashed var(--bs-primary); outline-offset: -1px; }
.head { display: flex; flex-direction: column; align-items: center; gap: .1rem; }
.head b { font-size: .9rem; white-space: nowrap; }
.band { font-size: .85rem; }
small { font-size: .68rem; font-weight: 400; color: var(--bs-secondary-color); }
.needs { display: flex; justify-content: center; gap: 1.6rem; }
.need { display: flex; flex-direction: column; align-items: center; gap: .05rem; min-width: 3.6rem; font-size: .9rem; font-weight: 600; white-space: nowrap; }
.num { position: relative; }
.num .sign { position: absolute; top: .12em; left: calc(100% + .25rem); }  /* beside the number: the columns of ☘️ stay in line */
.sign { font-size: 1.05em; }
.good .sign { color: var(--bs-success); }
.bad .sign { color: var(--bs-danger); }
.need.bad .num { color: color-mix(in srgb, var(--act-miss) 82%, var(--bs-body-color)); }  /* on the card's pink */
.verdict { display: flex; gap: .4rem; margin: 0; font-size: .9rem; font-weight: 600; line-height: 1.35; }
.verdict .sign { margin-top: .14em; }
.verdict.bad { color: var(--act-miss); }
.verdict.good { color: var(--act-met); }
.signup { display: inline-flex; align-items: center; gap: .35rem; margin-top: .3rem; font-size: .9rem; }
.status { margin: .3rem 0 0; font-size: .82rem; color: var(--bs-secondary-color); }
.plan-box :deep(.tipbox) { margin-top: .4rem; font-size: .8rem; }
@media (max-width: 575px) {
  .grid { grid-template-columns: minmax(0, 1fr); gap: .3rem; }
  .opt { flex-direction: row; justify-content: space-between; padding: .35rem 1.1rem .35rem .6rem; text-align: start; }
  .head { align-items: flex-start; }
  .needs { gap: .8rem; }
}
</style>
