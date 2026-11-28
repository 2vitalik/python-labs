<script setup>
import { SCHEME } from '../guideRules.js'
import GuideRule from './GuideRule.vue'

// the sentence of a rule as three blocks in the keywords' colours, a live rule under them (T419)
const BLOCKS = [
  { kw: 'КОЛИ', cls: 'when', what: 'одна подія', more: 'що сталося: зіткнення, натиснута клавіша, минув час' },
  { kw: 'ЯКЩО', cls: 'if', what: 'нуль чи кілька умов', more: 'що має бути правдою; кожну можна заперечити — «не»' },
  { kw: 'ТО', cls: 'then', what: 'один чи кілька ефектів', more: 'що робить гра: рух, зникнення, очки, перемога' },
]
</script>

<template>
  <div class="scheme">
    <template v-for="(b, i) in BLOCKS" :key="b.kw">
      <span v-if="i" class="arrow">→</span>
      <div class="blk" :class="b.cls"><b class="kw-big">{{ b.kw }}</b><span class="what">{{ b.what }}</span><span class="more">{{ b.more }}</span></div>
    </template>
  </div>
  <GuideRule :rule="SCHEME" why="приклад" />
</template>

<style scoped>
.scheme { display: flex; align-items: stretch; gap: .5rem; margin-bottom: .75rem; }
.blk { display: flex; flex: 1 1 0; flex-direction: column; gap: .15rem; padding: .5rem .7rem; border: 2px solid var(--c); border-radius: .5rem; }
.blk.when { --c: var(--kw-when); } .blk.if { --c: var(--kw-if); } .blk.then { --c: var(--kw-then); }
.kw-big { color: var(--c); letter-spacing: .05em; }
.what { font-weight: 600; }
.more { font-size: .8rem; color: var(--bs-secondary-color); }
.arrow { align-self: center; color: var(--bs-secondary-color); }
@media (max-width: 575px) { .scheme { flex-direction: column; } .arrow { transform: rotate(90deg); } }
</style>
