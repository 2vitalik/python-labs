<script setup>
import { ref } from 'vue'

import { useTable } from '../tableCtx.js'
import { flipSee, see } from '../tableSee.js'
import { NAME } from '../tableViews.js'
import Icon from './Icon.vue'

// how a column stands, the last part of its menu (T460 §2, §4): «другорядна», hide, an own column — its field; «Студент» —
// whether it sticks at the left, names said short (T510 §2), and hide with where to bring it back from. The menu's own styles dress it
const props = defineProps({ c: { type: Object, required: true } })
const emit = defineEmits(['close'])
const t = useTable()
const error = ref('')
const quiet = () => t.toggleQuiet(props.c).then(() => (error.value = ''), (e) => (error.value = e.message))
function hide() {
  t.hide(props.c.id)
  emit('close')
}
function field() {  // the setup line opens its catalog of columns on this field
  t.ui.field = props.c.field
  t.ui.panel = 'cols'
  emit('close')
}
</script>

<template>
  <div v-if="c.key === NAME">
    <label class="it" title="«Студент» лишається на місці, коли таблицю гортають убік"><Icon name="pin" /> Прилипає зліва
      <span class="form-check form-switch ms-auto mb-0 p-0"><input class="form-check-input m-0" type="checkbox" role="switch" :checked="t.state.stick"
                                                                      @change="t.setStick($event.target.checked)"></span></label>
    <label class="it" title="«Прізвище І.» замість «Прізвище Імʼя» — колонка вужча; у всіх видах, памʼятає браузер"><Icon name="short" /> Коротко: прізвище й ініціал
      <span class="form-check form-switch ms-auto mb-0 p-0"><input class="form-check-input m-0" type="checkbox" role="switch" :checked="see.short"
                                                                      @change="flipSee('short')"></span></label>
    <button type="button" class="it" @click="hide"><Icon name="eyeoff" /> Сховати</button>
    <div class="back">повернути: Колонки → Профіль</div>
  </div>
  <div v-else>
    <button type="button" class="it" :class="{ on: t.quiet(c) }" title="Блідіша в таблиці й нижче в каталозі — в усіх видах" @click="quiet">
      <Icon name="short" /> Другорядна<Icon v-if="t.quiet(c)" name="check" class="ms-auto" /></button>
    <button type="button" class="it" @click="hide"><Icon name="eyeoff" /> Сховати</button>
    <button v-if="c.own" type="button" class="it" @click="field"><Icon name="pencil" /> Налаштувати поле</button>
    <div v-if="error" class="text-danger px-2 small">{{ error }}</div>
  </div>
</template>

<style scoped>
.form-switch { min-height: 0; }
.back { padding: 0 .5rem 0 1.85rem; color: var(--bs-secondary-color); font-size: .72rem; }
</style>
