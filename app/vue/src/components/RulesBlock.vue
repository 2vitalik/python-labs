<script setup>
import { computed, nextTick, ref, watch } from 'vue'

import Reveal from '@core/components/Reveal.vue'
import Tip from '@core/components/Tip.vue'
import { vocab } from '../catalog.js'
import { useEd } from '../ed.js'
import { jump, target } from '@core/jump.js'
import { groups, rulesView } from '../looks.js'
import { RULE_GROUP_ORDER, ruleGroup } from '../rules.js'
import { isContact } from '../ruleViews.js'
import PhasesStrip from './PhasesStrip.vue'
import RuleForm from './RuleForm.vue'
import RuleGroup from './RuleGroup.vue'
import RulesControls from './RulesControls.vue'
import RulesLegend from './RulesLegend.vue'
import RulesMatrix from './RulesMatrix.vue'
import RulesSwitch from './RulesSwitch.vue'
import RulesTime from './RulesTime.vue'
import RulesWorth from './RulesWorth.vue'

// the body of «Правила» (T270 §4.2, T274 §6): the tick's order, then the rules grouped by what starts them — or one of the
// tables: contacts, controls, time. add(prefill?) opens the new rule's form: prefill = { when?, cond?, then?, card? }.
// The tick's order and the tables are features of the page (T319): without the tables — the list alone
const ed = useEd()
const view = rulesView  // the heading's GroupsFold reads it too
watch(() => ed.has('tables'), (on) => on || (view.value = 'list'), { immediate: true })
const adding = ref(null)  // the new rule's prefill while its form is open
const opened = ref(0)  // every add() starts a fresh form
const contacts = computed(() => ed.rules.filter(isContact))
const grouped = computed(() => {
  const m = {}
  for (const r of ed.rules) (m[ruleGroup(r)] ??= []).push(r)
  return [...new Set([...RULE_GROUP_ORDER, ...Object.keys(m)])].filter((g) => m[g]).map((g) => ({ g, list: m[g] }))
})
const firstWord = (g) => Object.keys(vocab.value.triggers).find((k) => vocab.value.triggers[k].group === g)

async function add(prefill) {
  adding.value = prefill || {}
  opened.value++
  await nextTick()
  document.getElementById('rule-new')?.scrollIntoView({ block: 'center', behavior: 'smooth' })
}
defineExpose({ add })
function show(id) {
  view.value = 'list'
  jump(`r-${id}`)
}
// «show me where» lands on a rule here or on a card claimed on one: back to the list, the rule's group open
watch(target, (id) => {
  const claim = ed.claims.find((c) => `c-${c.id}` === id)
  const rule = ed.rules.find((r) => `r-${r.id}` === id || r.id === claim?.rule)
  if (!rule) return
  view.value = 'list'
  if (groups.of(ruleGroup(rule)) === 'shut') groups.set('open', ruleGroup(rule))
})
</script>

<template>
  <div>
    <!-- the page's contents point here («Порядок ходу»): the anchor stays even when the strip has nothing to show -->
    <div id="rules-phases"><Reveal :show="ed.has('phases')"><PhasesStrip class="mb-3" /></Reveal></div>
    <Reveal :show="ed.has('tables')"><RulesSwitch v-model="view" class="mb-2" /></Reveal>
    <RulesMatrix v-if="view === 'contacts'" :rules="contacts" @show="show" @add="add" />
    <RulesControls v-else-if="view === 'controls'" @show="show" @add="add" />
    <RulesTime v-else-if="view === 'time'" @show="show" @add="add" />
    <div v-else class="vstack gap-2">
      <RulesWorth />
      <RuleGroup v-for="{ g, list } in grouped" :key="g" :name="g" :rules="list"
                 @add="add({ when: { kind: firstWord(g) } })" />
    </div>
    <div v-if="adding" id="rule-new" class="editing new mt-2">
      <RuleForm :key="opened" :rule="null" :prefill="adding" @saved="adding = null" @cancel="adding = null" />
    </div>
    <template v-else>
      <Tip v-if="!ed.rules.length && ed.editable">
        Правило — речення з трьох частин
        <ul>
          <li><b class="kw-when">КОЛИ</b> щось сталося</li>
          <li><b class="kw-if">ЯКЩО</b> виконано умову — можна без неї</li>
          <li><b class="kw-then">ТО</b> ось що відбувається</li>
        </ul>
        <div class="mt-1">Наприклад</div>
        <ul>
          <li>«<b class="kw-when">КОЛИ</b> куля × танк <b class="kw-then">ТО</b> танк отримує шкоду 1»</li>
          <li>«<b class="kw-when">КОЛИ</b> кожні 20 тіків <b class="kw-if">ЯКЩО</b> ворогів на полі &lt; 4 <b class="kw-then">ТО</b> зʼявляється ворог»</li>
        </ul>
      </Tip>
      <p v-else-if="!ed.rules.length" class="small text-secondary mb-0">Правил поки нема.</p>
    </template>
    <RulesLegend v-if="ed.rules.length" />
  </div>
</template>

<style scoped>
.new { padding: .5rem; background: var(--bs-tertiary-bg); scroll-margin-top: 1rem; }  /* the frame is `editing new` */
.kw-when { color: var(--kw-when); }
.kw-if { color: var(--kw-if); }
.kw-then { color: var(--kw-then); }
</style>
