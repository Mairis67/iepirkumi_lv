<script setup>
defineProps({
  errors: { type: Array, default: () => [] },
  result: { type: Object, default: null },
})
</script>

<template>
  <transition name="fade">
    <div v-if="errors.length" class="banner error">
      <div v-for="(e, i) in errors" :key="i">Kļūda: {{ e.message }}</div>
    </div>
  </transition>

  <transition name="fade">
    <div v-if="result" class="banner success">
      <div class="result-row">
        <span class="result-label">Kopsumma</span>
        <span class="result-value">{{ result.total.toFixed(2) }} €</span>
      </div>
      <div class="result-row">
        <span class="result-label">Vārdiem</span>
        <span class="result-words">{{ result.total_in_words }}</span>
      </div>
    </div>
  </transition>
</template>

<style scoped>
.banner {
  margin-top: 20px;
  padding: 16px 20px;
  border-radius: 12px;
  font-size: 14px;
  border: 1px solid transparent;
}
.banner.error {
  background: #fef2f2;
  border-color: #fecaca;
  color: #991b1b;
}
.banner.success {
  background: #f0fdf4;
  border-color: #bbf7d0;
  color: #14532d;
}
.result-row {
  display: flex;
  align-items: baseline;
  gap: 12px;
  padding: 4px 0;
}
.result-row + .result-row {
  border-top: 1px solid rgba(20, 83, 45, 0.12);
  margin-top: 4px;
  padding-top: 8px;
}
.result-label {
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: #15803d;
  min-width: 96px;
}
.result-value {
  font-size: 20px;
  font-weight: 700;
  color: #14532d;
}
.result-words {
  font-size: 14px;
  font-style: italic;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 160ms ease, transform 160ms ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
  transform: translateY(-4px);
}
</style>
