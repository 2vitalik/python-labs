<script setup>
import { computed, onMounted, ref } from 'vue'

import GrowArea from '@core/components/GrowArea.vue'
import SaveCancel from '@core/components/SaveCancel.vue'
import { plural } from '@core/plural.js'
import { WHY_MIN } from '../asked.js'

// the student's own line to a card found in code, when one click is not theirs yet (T401, `quick: false`): what it does
// in their game — the same twenty characters a card «за запитом» asks for
defineProps({ busy: Boolean })
const emit = defineEmits(['save', 'cancel'])
const text = ref('')
const left = computed(() => WHY_MIN - text.value.trim().length)
const root = ref()
onMounted(() => root.value.querySelector('textarea')?.focus())
</script>

<template>
  <div ref="root" class="snote editing new vstack gap-1" @keydown.esc.stop="emit('cancel')">
    <label class="vstack gap-1">
      <span class="lbl">Що це робить у твоїй грі?</span>
      <GrowArea v-model="text" class="form-control form-control-sm" placeholder="своїми словами: де в грі це видно і навіщо воно там" />
    </label>
    <SaveCancel :disabled="left > 0 || busy" @save="emit('save', text.trim())" @cancel="emit('cancel')">
      <span v-if="left > 0" class="left">ще {{ left }} {{ plural(left, 'знак', 'знаки', 'знаків') }}</span>
    </SaveCancel>
  </div>
</template>

<style scoped>
.snote { margin: .3rem 0 .4rem 2.9rem; padding: .4rem .5rem; }
.lbl { font-size: .78rem; font-weight: 600; }
.left { font-size: .72rem; color: var(--bs-secondary-color); }
@media (max-width: 575px) { .snote { margin-left: 0; } }
</style>
