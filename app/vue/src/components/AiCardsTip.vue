<script setup>
import Icon from '@core/components/Icon.vue'
import Tip from '@core/components/Tip.vue'

// what step 2 of «Описати словами» is (T400 G): a lead line and short rows — what each act does and what to do next
</script>

<template>
  <Tip id="ai-step2">
    Крок 2 із 2 — пропозиції. У грі поки нічого не змінилось: кожну вирішуєш ти
    <ul>
      <li><Icon name="plus" />«Додати» ставить пропозицію в гру, «показати» веде до неї</li>
      <li><Icon name="x" />«відхилити» згортає рядок, але лишає тут — його можна повернути</li>
      <li><Icon name="pencil" />зміни й видалення наявного підтверджуєш по одному — у «Додати все» вони не входять</li>
      <li><Icon name="trash" />видалене назад не повернути — перед «так» перевір, що зникне</li>
      <li><Icon name="spark" />чогось бракує — опиши ще раз: помічник бачить, що вже є в грі</li>
    </ul>
  </Tip>
</template>
