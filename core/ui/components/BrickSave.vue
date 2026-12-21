<script setup>
import { computed, ref, watch } from 'vue'

import { partSize, partText } from '../brickWords.js'
import { plural } from '../plural.js'
import { useTable } from '../tableCtx.js'
import BrickSaveInto from './BrickSaveInto.vue'
import BrickSaveNew from './BrickSaveNew.vue'
import Icon from './Icon.vue'
import Pop from './Pop.vue'

// «＋ Зберегти як цеглинку» at the foot of a panel of the setup line (T474): what is set here becomes a brick — a new one
// (BrickSaveNew) or written into one there is (BrickSaveInto). A brick holds just this already: named here — nothing to
// save; not named — a click names it. Untied here and changed since: the form opens on writing the change back into that brick
const props = defineProps({ kind: { type: String, required: true } })
const t = useTable()
const open = ref(false)
const into = ref(false)  // «оновити наявну»
const part = computed(() => t.cut(props.kind))
const twin = computed(() => t.twin(props.kind))
// the brick untied here, while the part on screen is not just what it holds
const loose = computed(() => {
  const b = t.brick(t.ui.loose[props.kind] || '')
  return b && !b.archived_at && twin.value?.slug !== b.slug ? b : null
})
const why = computed(() => (part.value ? '' : props.kind === 'filter' && t.tied.filter.length
  ? 'Цей фільтр не записати однією цеглинкою: у ньому цеглинка, яку тут не розкласти' : 'Нема чого зберігати'))
const n = computed(() => partSize(props.kind, part.value))
const kept = computed(() => (props.kind === 'cols' ? `${n.value} ${plural(n.value, 'колонка', 'колонки', 'колонок')}: ` : '') + partText(props.kind, part.value, t.cols, t.state.lab))
const SIDES = [[false, 'нова', 'Нова цеглинка з того, що налаштовано тут'], [true, 'оновити наявну', 'Записати це в цеглинку, що вже є: зміниться кожен вид, що її називає']]
watch(open, (on) => on && (into.value = !!loose.value))
</script>

<template>
  <div v-if="!twin || !t.isTied(twin)" class="bsave">
    <span v-if="twin" class="bsave-note">Така цеглинка вже є: „{{ twin.title }}“
      <button type="button" class="bsave-link" title="Назвати цю частину вигляду цеглинкою: її зміни дійдуть і сюди" @click="t.tie(twin, true)">привʼязати</button></span>
    <template v-else>
      <Pop v-model="open" width="21rem">
        <template #trigger="{ toggle }">
          <span class="d-inline-block" :title="why || 'Те, що налаштовано тут, — цеглинкою: потім її можна обрати в будь-якому виді'">
            <button type="button" class="btn btn-sm btn-add py-0" :class="{ active: open }" :aria-expanded="open" :disabled="!!why" @click="toggle">
              <Icon name="plus" /> Зберегти як цеглинку</button></span>
        </template>
        <div class="bsave-kept" :title="kept">{{ kept }}</div>
        <div class="btn-group btn-group-sm mb-2" role="group">
          <button v-for="[old, label, hint] in SIDES" :key="label" type="button" class="btn btn-outline-secondary py-0" :class="{ active: into === old }" :aria-pressed="into === old"
                  :disabled="old && !t.ready(kind).length" :title="old && !t.ready(kind).length ? 'Готових цеглинок цього роду ще нема' : hint" @click="into = old">{{ label }}</button>
        </div>
        <BrickSaveInto v-if="into" :kind :first="loose?.slug || ''" @done="open = false" />
        <BrickSaveNew v-else :kind @done="open = false" />
      </Pop>
      <span v-if="loose" class="bsave-note">відвʼязано від „{{ loose.title }}“ — зміни можна записати в неї</span>
    </template>
  </div>
</template>

<style scoped>
.bsave { display: flex; flex-wrap: wrap; align-items: center; gap: .3rem .6rem; min-width: 0; }
.bsave-note { color: var(--bs-secondary-color); font-size: .76rem; }
.bsave-link { padding: 0 .15rem; border: 0; background: none; color: var(--bs-secondary-color); font-size: .76rem; text-decoration: underline dotted; text-underline-offset: .2em; }
.bsave-link:hover { color: var(--bs-body-color); }
.bsave-kept { display: -webkit-box; margin-bottom: .45rem; overflow: hidden; color: var(--bs-secondary-color); font-size: .76rem; line-height: 1.35;
              -webkit-box-orient: vertical; -webkit-line-clamp: 3; overflow-wrap: anywhere; }
</style>
