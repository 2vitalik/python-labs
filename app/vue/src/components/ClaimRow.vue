<script setup>
import { computed, ref } from 'vue'

import DelButton from '@core/components/DelButton.vue'
import Icon from '@core/components/Icon.vue'
import Pop from '@core/components/Pop.vue'
import { vPeek } from '@core/peek.js'
import { deleteClaim } from '../api.js'
import { askMark, asked, needsWhy } from '../asked.js'
import { missingParams, paramsText } from '../catalog.js'
import { claimPlace } from '../claimPlace.js'
import { useEd } from '../ed.js'
import { jump } from '@core/jump.js'
import { factorsOf, repeatable } from '../tiers.js'
import CardSign from './CardSign.vue'
import ClaimPop from './ClaimPop.vue'
import CoinBadge from './CoinBadge.vue'

// one claim as one line (T270 §7, T296 §10): the card's sign · title · params · the student's note · link · status · the
// coin at the end, as on «Таски»; what does not fit ends in «…» — the card under the mouse has it all (T284 §2) and says
// what a click opens. The owner's trash stands at the very end of every row, as on a card's head (T301 §2): quieter until
// the mouse is over the row, never an empty gap. `where` — name the anchor too, a click on it jumps there.
// A claim of a card «за запитом» (T319) says «запит» by its coin, which waits — an own card (T443) «своя»; its sentence stands by it, cut to the room
// left — whole under the mouse and in the panel (T386). The teacher's word shows under the line whatever the status
const props = defineProps({ claim: Object, where: Boolean })
const ed = useEd()
const open = ref(false)
const info = computed(() => ed.info(props.claim.task))
// a fellow student reads the description, not its gaps or the teacher's queue (T423): the API hands every claim to them
// as plainly claimed, so «запит», «бракує пояснення», «параметри?» are the owner's and the teacher's alone
const own = computed(() => ed.editable || ed.judge)
const ask = computed(() => own.value && asked(info.value) && props.claim.status !== 'accepted')
const why = computed(() => asked(info.value) && props.claim.status !== 'accepted' && props.claim.why)
const noWhy = computed(() => ask.value && needsWhy(info.value) && !props.claim.why?.trim())
// only a card with repeats: a once-only one claimed on five entities would read «×0» on four
const factor = computed(() => (repeatable(info.value) ? factorsOf(props.claim.task, info.value, ed.claims)[props.claim.id] ?? 1 : 1))
const ptext = computed(() => paramsText(info.value, props.claim.params))
const missing = computed(() => own.value && missingParams(info.value, props.claim.params).length > 0)
const remove = () => deleteClaim(props.claim.id).then(() => ed.changed(), (e) => ed.fail(e.message))
const place = computed(() => claimPlace(props.claim, { parts: ed.parts, rules: ed.rules, info: ed.info }))
const hint = computed(() => (ed.editable ? 'Клік по рядку — твоя заявка: нотатка, посилання, скриншот, перенести'
  : own.value ? 'Клік по рядку — заявка: нотатка, посилання, доказ' : 'Клік по рядку — заявка й нотатка'))
</script>

<template>
  <div :id="`c-${claim.id}`" class="crow">
    <Pop v-model="open" block width="26rem" class="flex-grow-1">
      <template #trigger="{ toggle }">
        <div v-peek="open ? null : { kind: 'task', id: claim.task, hint }" class="claim" :class="claim.status" role="button" @click="toggle">
          <div class="line">
            <CardSign :task="info" class="sign" />
            <span class="title">{{ info?.title || claim.task }}</span>
            <span v-if="ptext" class="params">{{ ptext }}</span>
            <span v-if="missing" class="need" title="картка чекає обовʼязкових параметрів">параметри?</span>
            <span v-if="noWhy" class="miss" title="картка за запитом чекає речення: що саме у грі це робить — клік по рядку">бракує пояснення</span>
            <span v-if="claim.note" class="note">{{ claim.note }}</span>
            <span v-if="claim.auto" class="auto" title="тримається сама — з типу, параметра, властивості, правила, стану чи намальованого">авто</span>
            <span v-if="claim.shots?.length" class="text-secondary" :title="`є доказ: ${claim.shots.length}`"><Icon name="image" /></span>
            <a v-if="claim.link" :href="claim.link" target="_blank" rel="noopener" class="lnk" title="код" @click.stop><Icon name="link" /></a>
            <span v-if="why" class="why" :title="claim.why">{{ claim.why }}</span>
            <span class="end">
              <span v-if="where && place" class="where" role="button" :title="place.full ? `показати: ${place.full}` : 'показати'" @click.stop="jump(place.id)">{{ place.text }}</span>
              <span v-if="claim.status === 'accepted'" class="text-success" title="зараховано"><Icon name="done" /></span>
              <span v-else-if="claim.status === 'returned'" class="text-danger" title="повернуто — доробити"><Icon name="back" /></span>
              <span v-if="ask" class="ask" :title="askMark(info).title">{{ askMark(info).text }}</span>
              <CoinBadge :coin="info?.coin" :amount="info?.amount" :factor :class="{ waits: ask }" />
            </span>
          </div>
          <div v-if="claim.verdict" class="verdict" :class="claim.status">Викладач: {{ claim.verdict }}</div>
        </div>
      </template>
      <ClaimPop :claim @close="open = false" />
    </Pop>
    <span v-if="ed.editable" class="del-slot">
      <DelButton v-if="!claim.auto" :what="`заявку «${info?.title || claim.task}»`" title="Видалити заявку" @yes="remove" />
    </span>
  </div>
</template>

<style scoped>
.crow { display: flex; align-items: flex-start; gap: .15rem; }
.crow > :first-child { min-width: 0; }
/* the slot is there for every row of the owner (auto ones too), so the rows of a list end at one line */
.del-slot { display: inline-flex; flex-shrink: 0; width: 1.6rem; font-size: 1rem; }  /* the size of a card head's trash, whatever the list's type */
.del-slot :deep(.trash) { opacity: .5; }
.crow:hover .del-slot :deep(.trash), .del-slot:focus-within :deep(.trash) { opacity: 1; }
/* translucent grounds: the flash of a jump (on the wrapper) shows through */
.claim { padding: .2rem .45rem; border: 1px solid var(--bs-border-color); border-radius: .3rem; font-size: .82rem; }
.claim:hover { background-image: linear-gradient(rgb(127 127 127 / .07), rgb(127 127 127 / .07)); }
.claim.accepted { background-color: color-mix(in srgb, var(--bs-success) 9%, transparent); }
.claim.returned { background-color: color-mix(in srgb, var(--bs-danger) 9%, transparent); }
/* one line whatever the width: the words give way, each ending in «…»; the sign, the marks and the coin keep their size */
.line { display: flex; align-items: baseline; column-gap: .4rem; min-width: 0; white-space: nowrap; }
.line > * { flex-shrink: 0; }
.sign { align-self: center; }
.title, .params, .note { flex-shrink: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; }
.title { min-width: 2.5rem; }
.params { flex-shrink: 2; }  /* the name gives way last */
.note { flex-shrink: 4; }
.params, .lnk, .where { color: var(--bs-secondary-color); }
.need { padding: 0 .3rem; border-radius: .25rem; background: var(--bs-warning-bg-subtle); color: var(--bs-warning-text-emphasis); font-size: .72rem; }
.miss { color: var(--act-miss); font-size: .72rem; }
.ask { padding: 0 .25rem; border: 1px dashed var(--bs-border-color); border-radius: .25rem; color: var(--bs-secondary-color); font-size: .68rem; white-space: nowrap; }
.waits { opacity: .5; }  /* the coin of a request is not counted yet */
.note { min-width: 3rem; overflow: hidden; padding: 0 .25rem; border-radius: .25rem; background: color-mix(in srgb, var(--bs-warning) 16%, var(--bs-body-bg));
        font-style: italic; text-overflow: ellipsis; white-space: nowrap; }
.auto { padding: 0 .25rem; border: 1px solid var(--bs-border-color); border-radius: .25rem; color: var(--bs-secondary-color); font-size: .68rem; }
.lnk:hover, .where:hover { color: var(--bs-body-color); }
.end { display: inline-flex; align-items: baseline; gap: .4rem; margin-left: auto; }
.where { max-width: 14rem; overflow: hidden; font-size: .74rem; text-overflow: ellipsis; white-space: nowrap; }
/* on a phone the place gives way to the card's name: «Пра…» beside a whole «правило: …» names nothing */
@media (max-width: 575.98px) { .where { max-width: 6.5rem; } }
.where:hover { text-decoration: underline; }
.verdict { font-size: .75rem; color: var(--bs-secondary-color); }
.verdict.returned { color: var(--bs-danger-text-emphasis); }
/* the student's sentence of a request stands by «запит»: the free space goes before it, and it gives way first */
.why { flex-shrink: 5; min-width: 2.5rem; max-width: 18rem; margin-left: auto; overflow: hidden; font-style: italic; color: var(--bs-secondary-color);
       text-overflow: ellipsis; }
.why + .end { margin-left: 0; }
</style>
