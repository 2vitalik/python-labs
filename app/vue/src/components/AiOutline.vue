<script setup>
import { computed, reactive, ref, watch } from 'vue'

import Icon from '@core/components/Icon.vue'
import Tip from '@core/components/Tip.vue'
import { ai, wait } from '../ai.js'
import { keep, kept, sizeOf } from '../aiOutline.js'
import AiOutlineActs from './AiOutlineActs.vue'
import AiOutlineEdit from './AiOutlineEdit.vue'
import AiQuestion from './AiQuestion.vue'
import AiQuestionSkip from './AiQuestionSkip.vue'

// step 1 of «Описати словами» (T392, T400): the outline waits for the student — what this step is, in a tip that can be put
// away; «Уточни» above the outline, numbered like the lines they are about, each answer optional — a ready one by a click,
// words of one's own, or the question put away with a reason; the outline as it reads, edited in place (AiOutlineEdit).
// Sent: the outline as it is now, the answers of the questions not put away, the reasons of the ones that are. All of it
// waits in this browser (aiOutline.js kept) till the proposals are made or the outline is closed
const props = defineProps({ draft: Object })
const was = kept(props.draft.id)
const answers = reactive({ ...was.answers })
const skips = reactive({ ...was.skips })
const edited = ref(was.outline ?? null)  // the student's version
const mine = ref(was.mine ?? null)  // the student's version put aside by «повернути»
const sending = ref(false)  // AiOutlineActs: the proposals are on the way
const lit = ref('')  // the question under the mouse, or the one whose line is
const qs = computed(() => props.draft.questions || [])
const outline = computed(() => edited.value ?? props.draft.outline)
const put = computed(() => Object.fromEntries(Object.entries(skips).filter(([, v]) => v)))
const said = computed(() => Object.fromEntries(Object.entries(answers).map(([k, v]) => [k, (v || '').trim()]).filter(([k, v]) => v && !put.value[k])))
const marks = computed(() => qs.value.map((q, i) => ({ key: q.key, n: i + 1, line: q.line, answer: said.value[q.key] || '' })))
const size = computed(() => sizeOf(outline.value, said.value))
const busy = computed(() => sending.value || (wait.on && wait.what === `cards:${props.draft.id}`))
const why = computed(() => (size.value > ai.outline_chars ? `Конспект із відповідями довший за ${ai.outline_chars} знаків — скороти`
  : outline.value.trim() ? '' : 'Конспект порожній'))
watch([answers, skips, edited, mine], () => keep(props.draft.id, { answers, skips, outline: edited.value, mine: mine.value }), { deep: true })
const light = (k) => (lit.value = k)
</script>

<template>
  <div class="vstack gap-3">
    <Tip id="ai-step1">Крок 1 із 2 — конспект; у гру ще нічого не додано
      <ul>
        <li><Icon name="eye" /> Перечитай: чи правильно помічник тебе зрозумів</li>
        <li>Не так — клікни на конспект і виправ просто в ньому</li>
        <li>Жовте — де помічник не певен; питання вгорі — саме про ці місця</li>
        <li><Icon name="spark" /> Далі — «Розкласти на картки»: на кроці 2 помічник запропонує картки, і кожну додаси сам</li>
      </ul>
    </Tip>
    <div v-if="qs.length" class="vstack gap-2">
      <div class="how">
        <div class="group-cap">Уточни</div>
        <div>Відповіді підуть на крок 2 разом із конспектом — дописувати їх у конспект не треба.</div>
        <div>Пропущене чи порожнє помічник не вгадуватиме. Відповідь і конспект кажуть різне — важить відповідь.</div>
      </div>
      <template v-for="(q, i) in qs" :key="q.key">
        <AiQuestionSkip v-if="skips[q.key]" v-model="skips[q.key]" :q :n="i + 1" :lit="lit === q.key" :readonly="busy" @lit="light" />
        <AiQuestion v-else v-model="answers[q.key]" v-model:skip="skips[q.key]" :q :n="i + 1" :lit="lit === q.key" :readonly="busy" @lit="light" />
      </template>
    </div>
    <div class="vstack gap-1">
      <div class="group-cap">Конспект</div>
      <AiOutlineEdit v-model="edited" v-model:mine="mine" :base="draft.outline" :marks :lit :size :busy @lit="light" />
    </div>
    <div v-if="draft.skipped?.length" class="small text-secondary">Не про гру, пропущено: {{ draft.skipped.map((s) => `«${s}»`).join(' · ') }}</div>
    <AiOutlineActs v-model:busy="sending" :draft :outline :answers="said" :skips="put" :why :waiting="busy" />
  </div>
</template>

<style scoped>
.how { color: var(--bs-secondary-color); font-size: .78rem; line-height: 1.4; }
</style>
