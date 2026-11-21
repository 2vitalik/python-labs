<script setup>
import { computed } from 'vue'

import { infoOf } from '../aiFeatures.js'
import { asked } from '../asked.js'
import { useEd } from '../ed.js'
import AiCards from './AiCards.vue'

// a card about the game as a whole (the reference node's top `claims`): it lands in its category's section, a coin after
// the teacher's check — a card «за запитом» says its own line about the coin (AiItem). `data` — slug | {slug, params}
const props = defineProps({ data: [Object, String] })
const ed = useEd()
const waits = computed(() => asked(infoOf(ed)(typeof props.data === 'string' ? props.data : props.data?.slug)))
</script>

<template>
  <div class="vstack gap-1">
    <AiCards :list="[data]" />
    <div v-if="!waits" class="ai-sub">картка каталогу — монетка після перевірки викладачем</div>
  </div>
</template>
