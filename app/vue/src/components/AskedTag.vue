<script>
import { asked } from '../asked.js'

// a card «за запитом» chosen in a form, on the owner's own editor: not the teacher's hand, not a sample's sandbox
export const ownAsked = (ed, slug) => !!ed?.editable && !ed.teacher && !ed.sandbox && asked(ed.info(slug))
</script>

<script setup>
import { computed } from 'vue'

import { useEd } from '../ed.js'

// the quiet «за запитом» by a type, a parameter or a field's option the owner chose (T386): the form asked no sentence and
// the coin waits for the teacher — the same word as in «＋ Додати» (items.js). `slug` — the card chosen, `claim` — its
// auto-claim: accepted, nothing waits any more
const props = defineProps({ slug: String, claim: Object })
const ed = useEd()
const shown = computed(() => ownAsked(ed, props.slug) && props.claim?.status !== 'accepted')
</script>

<template>
  <span v-if="shown" class="asked-tag" title="Слово за запитом: обирається без пояснення, монетка зарахується, коли викладач відкриє картку">за запитом</span>
</template>

<style scoped>
.asked-tag { margin-left: .35rem; padding: 0 .25rem; border: 1px dashed var(--bs-border-color); border-radius: .25rem; color: var(--bs-secondary-color);
             font-size: .66rem; font-style: normal; font-weight: 400; line-height: 1.3; white-space: nowrap; cursor: help; }
</style>
