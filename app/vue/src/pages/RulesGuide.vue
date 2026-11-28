<script setup>
import { onMounted } from 'vue'

import { loadCatalog, vocab } from '../catalog.js'
import { SAMPLE } from '../guideRules.js'
import { insides } from '../insides.js'
import GuideDict from '../components/GuideDict.vue'
import GuideFind from '../components/GuideFind.vue'
import GuideOff from '../components/GuideOff.vue'
import GuideRule from '../components/GuideRule.vue'
import GuideScheme from '../components/GuideScheme.vue'
import GuideWays from '../components/GuideWays.vue'

// «Правила» (T419): how a rule is built, a simple game in six rules, how to find a word, the customs, the whole dictionary —
// all read from the vocab, so the page does not go stale. Behind the same lock as a game's insides (insides.js)
onMounted(loadCatalog)
</script>

<template>
  <div class="rules-guide">
    <h1 class="h3">Як влаштовані правила</h1>
    <p v-if="!insides" class="text-secondary">Ця сторінка відкриється разом із начинкою гри.</p>
    <template v-else-if="vocab.triggers.contact">
      <h2 class="h5">Правило — одне речення</h2>
      <GuideScheme />
      <h2 class="h5">Проста гра в шести правилах</h2>
      <div class="six"><GuideRule v-for="s in SAMPLE" :key="s.why" :rule="s.rule" :why="s.why" /></div>
      <h2 class="h5">Як знайти слово</h2>
      <GuideFind />
      <h2 class="h5">Звичаї</h2>
      <GuideWays />
      <h2 class="h5">Увесь словник</h2>
      <GuideDict />
      <GuideOff class="mt-4" />
    </template>
  </div>
</template>

<style scoped>
.rules-guide { max-width: 72rem; }
.rules-guide h2 { margin: 1.6rem 0 .6rem; }
/* the made-up game's entities have no cards here: no peek, no jump */
.rules-guide :deep(.pc.ent) { pointer-events: none; }
.six { display: grid; grid-template-columns: repeat(auto-fill, minmax(21rem, 1fr)); gap: .5rem; }
@media (max-width: 575px) { .six { grid-template-columns: 1fr; } }
</style>
