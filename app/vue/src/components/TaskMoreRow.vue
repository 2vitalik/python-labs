<script setup>
import { isMore, toggleMore } from '../coreMode.js'
import { useCardsMode } from '../taskFilter.js'

// under «Основа» (T319): how many cards «за запитом» wait here; a click shows them in place, among the others, and the word
// turns to hide them back. A quiet row at the end of a family; `chip` — a word in a subcategory's heading (T407).
// `scope` — `zone/sub` or a family's slug
defineProps({ scope: String, n: Number, chip: Boolean })
const { s } = useCardsMode()
</script>

<template>
  <button v-if="n" type="button" class="more-asked" :class="{ chip }" @click.stop="toggleMore(s, scope)"
          title="Картки за запитом: додати можна з одним реченням — що саме у твоїй грі це робить; монетка одразу в орієнтирі — зарахує викладач">
    {{ isMore(s, scope) ? `сховати ${n} за запитом` : chip ? `＋${n} за запитом` : `＋ ще ${n} за запитом` }}
  </button>
</template>

<style scoped>
.more-asked { display: block; width: 100%; padding: .15rem .5rem; border: 1px dashed var(--bs-border-color); border-radius: .3rem;
              background: none; color: var(--bs-secondary-color); font-size: .78rem; text-align: start; }
.more-asked:hover { border-color: var(--bs-secondary-color); color: var(--bs-body-color); }
.chip { display: inline-block; width: auto; padding: 0 .4rem; font-size: .72rem; font-weight: 400; white-space: nowrap; }
</style>
