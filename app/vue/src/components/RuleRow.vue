<script setup>
import { computed, ref } from 'vue'

import DelButton from '@core/components/DelButton.vue'
import Icon from '@core/components/Icon.vue'
import { deleteRule } from '../api.js'
import { useEd } from '../ed.js'
import ClaimRow from './ClaimRow.vue'
import OwnCoin from './OwnCoin.vue'
import RuleForm from './RuleForm.vue'
import RuleText from './RuleText.vue'

// one rule of «Правила»: the sentence and the cards claimed on it; the pencil turns the sentence into the form in place.
// The rule's own coin (T417), the pencil and the trash hang in the corner and only the КОЛИ line makes room for them:
// the lines below run full width
const props = defineProps({ rule: Object })
const ed = useEd()
const edit = ref(false)
const claims = computed(() => ed.ruleClaims(props.rule.id))
const own = computed(() => ed.ruleOwn(props.rule.id))
const note = computed(() => {
  const n = claims.value.length
  return n > 1 ? 'разом із картками на ньому' : n ? 'разом із карткою на ньому' : ''
})
async function remove() {
  try {
    await deleteRule(props.rule.id)
    ed.changed()
  } catch (e) {
    ed.fail(e.message)
  }
}
</script>

<template>
  <div :id="`r-${rule.id}`" class="rule-row" :class="{ open: edit }">
    <div v-if="edit" class="editing form-box"><RuleForm :rule @saved="edit = false" @cancel="edit = false" /></div>
    <template v-else>
      <RuleText :rule :parts="ed.parts" :class="{ acted: ed.editable, paid: own }" :save="ed.editable ? (note) => ed.save.rule(rule.id, { note }) : null" />
      <div v-if="ed.editable || own" class="acts">
        <OwnCoin v-if="own" :claim="own" class="own" />
        <template v-if="ed.editable">
          <button type="button" class="iact" title="Редагувати правило" @click="edit = true"><Icon name="pencil" /></button>
          <DelButton what="правило" :note @yes="remove" />
        </template>
      </div>
    </template>
    <div v-if="claims.length" class="claims">
      <ClaimRow v-for="c in claims" :key="c.id" :claim="c" />
    </div>
  </div>
</template>

<style scoped>
.rule-row { position: relative; padding: .3rem .4rem .3rem .5rem; border: 1px solid var(--bs-border-color); border-radius: .375rem; background: var(--bs-body-bg); }
.rule-row.open { padding: .35rem; }
/* the frame is the form's alone (T294 §4): the cards claimed on the rule stay outside it */
.form-box { padding: .45rem; background: var(--bs-tertiary-bg); }
.acts { position: absolute; top: .2rem; right: .25rem; display: flex; align-items: center; gap: .1rem; }
.own { margin: 0 .25rem; }
.acted > :deep(.pieces:nth-child(2)) { padding-right: 3.3rem; }
.paid > :deep(.pieces:nth-child(2)) { padding-right: 2.8rem; }
.acted.paid > :deep(.pieces:nth-child(2)) { padding-right: 6rem; }
.claims { margin-top: .3rem; padding-top: .3rem; border-top: 1px dashed var(--bs-border-color); }
</style>
