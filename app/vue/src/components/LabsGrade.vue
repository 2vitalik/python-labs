<script setup>
import { computed, onMounted, ref } from 'vue'

import { fmtWhen } from '@core/labs.js'
import { getLabsGrade } from '../api.js'
import { formatOf, liveOf, stuckOf, toneOf } from '../labsGrade.js'
import LabsGradeChain from './LabsGradeChain.vue'
import LabsGradeWays from './LabsGradeWays.vue'

// the grade for the labs, preliminary (T545): the number of the teacher's table on a plate, the chain it is counted by, what
// the student may still do. `coins` — the grade the coins give now: other than at the count, and the page says what they would
// change. `shown` — there is a grade: the coins' own guide steps aside. Its owner's and the teacher's
const props = defineProps({ nick: String, coins: { type: Number, default: null } })
const emit = defineEmits(['shown'])
const g = ref(null)
const known = ref(false)
const live = computed(() => liveOf(g.value, props.coins))
const ways = computed(() => (live.value || g.value).ways)
const format = computed(() => formatOf(g.value))
onMounted(async () => {
  try {
    g.value = await getLabsGrade(props.nick)
  } catch { /* the page keeps the coins' guide */ }
  known.value = true
  emit('shown', !!g.value)
})
</script>

<template>
  <div v-if="!known" class="labs-grade wait" />
  <div v-else-if="g" class="labs-grade" :class="toneOf(g.grade)">
    <div class="hero">
      <span class="plate">{{ g.grade }}</span>
      <div>
        <div class="title">Оцінка за лаби <span class="early">попередня</span></div>
        <div v-if="format" class="format">{{ format }}</div>
        <small>пораховано {{ fmtWhen(g.at) }}</small>
      </div>
    </div>
    <p v-if="live" class="live">🔄 Із заявленим зараз:<b :class="toneOf(live.grade)">≈ {{ live.grade }}</b><template v-if="live.grade === g.grade">{{ live.nodemo ? ', доки нема відеодемки' : ', поки те саме' }}</template> · монеток зараз
      <b>{{ live.coins }}</b>, було {{ g.coins }}. <span>Остаточне число фіксує викладач після перевірки</span></p>
    <LabsGradeChain v-if="g.base !== undefined" :g />
    <LabsGradeWays v-if="ways.length" :ways :held="g.held" />
    <p v-if="stuckOf(g, ways)">Асинхронний захист цього числа не підніме: його тримають монетки, а не стеля.</p>
    <blockquote v-if="g.say"><b>Від викладача:</b> {{ g.say }}</blockquote>
    <p>У заліковку лектор ставить середнє між оцінкою за лаби й тестами. Тести й підсумок називає лектор — тут лише лаби.<br>
      Оцінка попередня. Бачиш помилку — напиши викладачеві в Telegram.</p>
  </div>
</template>

<style>
/* a grade's colour as in the teacher's table (core/ui/tablePaint.css): --lg — the hue, --lg-ink — the number on it */
.lg-top { --lg: var(--bs-success); --lg-ink: var(--bs-success); }
.lg-good { --lg: var(--bs-primary); --lg-ink: var(--bs-primary); }
.lg-pass { --lg: var(--bs-purple); --lg-ink: var(--bs-purple); }
.lg-low { --lg: var(--bs-danger); --lg-ink: var(--bs-danger); }
[data-bs-theme=dark] :is(.lg-top, .lg-good, .lg-pass, .lg-low) { --lg-ink: color-mix(in srgb, var(--lg) 50%, white); }
</style>

<style scoped>
.labs-grade { padding: .7rem .75rem .65rem; border: 2px solid color-mix(in srgb, var(--lg, transparent) 45%, var(--bs-body-bg)); border-radius: .5rem; }
.wait { min-height: 17rem; border-color: var(--bs-border-color); }  /* the room of the block: the page under it does not jump */
.hero { display: flex; align-items: center; gap: 1rem; }
.plate { flex: none; min-width: 7.2rem; padding: .35rem .8rem; border-radius: .45rem; outline: 2px solid var(--lg); outline-offset: -1px; background: color-mix(in srgb, var(--lg) 15%, var(--bs-body-bg));
         color: var(--lg-ink); font-size: 3.6rem; font-weight: 700; line-height: 1.1; font-variant-numeric: tabular-nums; text-align: center; }
.title { font-size: 1.25rem; font-weight: 700; line-height: 1.25; }
.early { display: inline-block; padding: .1rem .45rem; border-radius: 1rem; background: var(--bs-secondary-bg); color: var(--bs-secondary-color); font-size: .72rem; font-weight: 600; vertical-align: .15em; }
.format { font-size: 1rem; }
.labs-grade small, .labs-grade p { color: var(--bs-secondary-color); }
.labs-grade p { margin: .6rem 0 0; font-size: .8rem; }
.labs-grade .live { padding: .4rem .6rem; border: 1px dashed var(--bs-border-color); border-radius: .45rem; color: inherit; font-size: .9rem; }
.live b { color: var(--lg-ink, inherit); font-variant-numeric: tabular-nums; }
.live span { color: var(--bs-secondary-color); }
blockquote { margin: .6rem 0 0; padding: .4rem .7rem; border-left: 3px solid var(--bs-primary); border-radius: 0 .45rem .45rem 0; background: var(--bs-tertiary-bg); font-size: .92rem; white-space: pre-line; }
</style>
