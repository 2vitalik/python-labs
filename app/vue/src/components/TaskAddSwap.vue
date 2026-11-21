<script setup>
import Icon from '@core/components/Icon.vue'

// a field's option whose property holds one value and holds another now (gameAdd.js fieldOpt): replace it? The plus on
// «Таски» and «＋ Додати» ask alike. Emits send · cancel
defineProps({ opt: Object, busy: Boolean })
const emit = defineEmits(['send', 'cancel'])
</script>

<template>
  <div class="small mb-2">Зараз: «{{ opt.now }}». Замінити на «{{ opt.name }}»?</div>
  <div class="d-flex gap-2">
    <button type="button" class="btn btn-sm btn-success" :disabled="busy" @click="emit('send')"><Icon name="check" /> Замінити</button>
    <button type="button" class="btn btn-sm btn-outline-secondary" @click="emit('cancel')">Скасувати</button>
  </div>
</template>
