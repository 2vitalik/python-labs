<script setup>
import { computed, ref, watch } from 'vue'

import { useTable } from '../tableCtx.js'
import { diff } from '../tableDiff.js'
import { toSaved } from '../tableViews.js'
import Icon from './Icon.vue'
import Pop from './Pop.vue'
import ViewFork from './ViewFork.vue'
import ViewSaved from './ViewSaved.vue'

// the right end of the row of steps (T315 §7, T460 §5): the view changed and not saved — what changed in a few words and
// the ways on: save it (a version), make a view of its own of it, put back the saved. A site's view is seen by everyone:
// there the green way is a view of one's own, changing the site's one is quiet and asks first. A past version looked at
// has its own bar (ViewPeekBar), not this. `v-model:forking` — the form «як новий вид» open (a step's card opens it too)
const t = useTable()
const forking = defineModel('forking', { type: Boolean, default: false })
const changed = computed(() => t.dirty && !t.peek)
const brief = computed(() => (changed.value ? diff(t.view.query, toSaved(t.told), t.cols, t.state.lab).brief.join(' · ') || 'є зміни' : ''))
const site = computed(() => !t.view.by)
const busy = ref(false)
const error = ref('')
const asking = ref(false)  // «Змінити вид сайту?» — the answer waits
const done = ref(0)  // the version just saved
watch(changed, (on) => on && (done.value = 0))  // changed again: the saved line gives way
// another view: nothing of this one stays open — the form that made it is unmounted before its own «closed» could come
watch(() => t.slug, () => { done.value = 0; forking.value = asking.value = false })

async function save() {
  busy.value = true
  error.value = ''
  try {
    await t.save()
    asking.value = false
    done.value = t.view.version
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <div class="vsave">
    <template v-if="changed">
      <span class="what shrink text-truncate" :title="brief">змінено: {{ brief }}</span>
      <template v-if="site">
        <ViewFork v-model="forking" main label="Зберегти як свій вид" tip="Цей вид бачать усі: те, що на екрані, — твоїм окремим видом" />
        <Pop v-model="asking" width="17rem">
          <template #trigger="{ toggle }">
            <button type="button" class="quiet" :disabled="busy" title="Записати зміни просто у вид сайту — нова версія для всіх" @click="toggle">змінити вид сайту</button>
          </template>
          <p class="mb-2">Цей вид бачать усі. Змінити його?</p>
          <button type="button" class="btn btn-sm btn-success me-2" :disabled="busy" @click="save">Так, змінити</button>
          <button type="button" class="btn btn-sm btn-outline-secondary" @click="asking = false">Скасувати</button>
        </Pop>
      </template>
      <template v-else>
        <button type="button" class="btn btn-sm btn-success" :disabled="busy" title="Записати зміни у вид — нова версія" @click="save"><Icon name="check" /> <span class="lbl">Зберегти</span></button>
        <ViewFork v-model="forking" />
      </template>
      <button type="button" class="btn btn-sm btn-outline-secondary" :disabled="busy" title="Повернути вид, як він збережений; змінені вигляди лишаться серед кроків" @click="t.reset()">Скинути</button>
    </template>
    <ViewFork v-else-if="forking" v-model="forking" />
    <ViewSaved v-else-if="done" :key="done" class="shrink" :n="done" />
    <span v-if="error" class="shrink text-danger text-truncate" :title="error">{{ error }}</span>
  </div>
</template>

<style scoped>
.vsave { display: flex; align-items: center; gap: .4rem; min-width: 0; white-space: nowrap; font-size: .875rem; }
.vsave > * { flex-shrink: 0; }
.vsave > .shrink { flex-shrink: 1; min-width: 0; }
.what { max-width: 18rem; color: var(--bs-secondary-color); }
.quiet { padding: 0 .2rem; border: 0; background: none; color: var(--bs-secondary-color); font-size: .8rem;
         text-decoration: underline dotted; text-underline-offset: .2em; }
.quiet:hover { color: var(--bs-body-color); }
@media (max-width: 1099px) { .what { display: none; } }  /* the step's chip beside it says the same: it gets the room */
@media (max-width: 575px) { .vsave { flex-wrap: wrap; } }
</style>
