<script setup>
import { computed } from 'vue'

import { vPeek } from '@core/peek.js'
import { COINS } from '../catalog.js'
import { useEd } from '../ed.js'
import { factorOf } from '../tiers.js'

// what the rules are worth by themselves (T417), said once over the list — and only once repeats have grown cheaper:
// until then every rule's coin on its row is the whole story
const ed = useEd()
const rows = computed(() => ['rule-own', 'rule-complex'].map((slug) => {
  const t = ed.info(slug)
  const n = ed.claims.filter((c) => c.auto && c.task === slug).length
  const sum = Array.from({ length: n }, (_, i) => factorOf(t, i + 1)).reduce((a, b) => a + b, 0) * (t?.amount ?? 1)
  return { slug, t, n, sum, full: t?.tiers?.[0]?.[0] || 0 }
}).filter((r) => r.t && r.n))
const cheaper = computed(() => rows.value.some((r) => r.full && r.n > r.full))
const num = (x) => String(+x.toFixed(2)).replace('.', ',')
</script>

<template>
  <div v-if="cheaper" class="worth">
    <span v-for="r in rows" :key="r.slug" v-peek="{ kind: 'task', id: r.slug }">{{ COINS[r.t.coin] }} {{ r.t.title.toLowerCase() }} — {{ r.n }}: разом
      {{ num(r.sum) }} {{ COINS[r.t.coin] }}<template v-if="r.n > r.full"> (повна ціна — першим {{ r.full }}, дальші дешевші)</template></span>
  </div>
</template>

<style scoped>
.worth { display: flex; flex-wrap: wrap; gap: .1rem 1rem; color: var(--bs-secondary-color); font-size: .78rem; }
</style>
