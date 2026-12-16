<script setup>
import { vocab } from '../defense.js'
import { chip, label, look } from '../defenseSeen.js'
import DefensePhrases from './DefensePhrases.vue'
import RateSteps from './RateSteps.vue'
import '../defense.css'

// the teacher's impressions (T327 §4 → T449), a click each, saved at once — only the key clicked: facts — what happened, not
// how good it was, scales — steps in words with «~» between two, own phrases, marks — for memory. A second click takes back.
// What the defense was filled without is dim; «лишаю» — looked and left as it is. No student and no agent ever gets these
const props = defineProps({ d: Object, bank: Object })
const emit = defineEmits(['set'])
const set = (field, key, v) => emit('set', { [field]: { [key]: v } })
const keep = (...fields) => emit('set', { seen: fields })
const lateMarks = () => vocab.value.marks.filter((m) => look(props.d, `marks.${m.key}`, m.since, props.d.marks.includes(m.key)) === 'late').map((m) => `marks.${m.key}`)
</script>

<template>
  <div>
    <!-- facts first, «Загалом» last: what was seen is marked before what was felt, so the feeling colours it less -->
    <div class="dsub mt-0">Що було на захисті</div>
    <div v-for="f in vocab.facts" :key="f.key" class="fact">
      <span v-bind="label(d, `facts.${f.key}`, f.since)">{{ f.text }}</span>
      <RateSteps :steps="vocab.answers" :value="d.facts[f.key]" :field="`facts.${f.key}`" :since="f.since" :d tone
                 @set="(v) => set('facts', f.key, v)" @keep="keep(`facts.${f.key}`)" />
    </div>
    <div class="dsub">На якому рівні</div>
    <div v-for="r in vocab.rates" :key="r.key" class="drow">
      <span class="dlbl" v-bind="label(d, `rates.${r.key}`, r.since)">{{ r.text }}</span>
      <RateSteps :steps="r.steps" :value="d.rates[r.key]" :field="`rates.${r.key}`" :since="r.since" :d
                 @set="(v) => set('rates', r.key, v)" @keep="keep(`rates.${r.key}`)" />
    </div>
    <DefensePhrases :d :bank @set="(p) => emit('set', p)" />
    <div class="dsub">Позначки для памʼяті</div>
    <div class="d-flex flex-wrap align-items-center gap-1">
      <button v-for="m in vocab.marks" :key="m.key" type="button" class="dchip" :class="{ on: d.marks.includes(m.key) }"
              v-bind="chip(d, `marks.${m.key}`, m.since, d.marks.includes(m.key), m.hint)" @click="set('marks', m.key, !d.marks.includes(m.key))">{{ m.icon }} {{ m.text }}</button>
      <button v-if="lateMarks().length" type="button" class="dkeep" title="Передивився з новими позначками — лишаю як є" @click="keep(...lateMarks())">лишаю</button>
    </div>
  </div>
</template>

<style scoped>
.fact { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: .2rem .8rem; padding: .2rem 0;
        border-bottom: 1px solid var(--bs-border-color-translucent); font-size: .88rem; }
</style>
