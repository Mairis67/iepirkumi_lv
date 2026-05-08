<script setup>
defineProps({
  row: { type: Object, required: true },
  index: { type: Number, required: true },
  disableRemove: { type: Boolean, default: false },
  errorFor: { type: Function, required: true },
})

defineEmits(['remove'])
</script>

<template>
  <div class="row-block">
    <div class="row errors">
      <div class="err-msg">{{ errorFor(index, 'article') }}</div>
      <div class="err-msg">{{ errorFor(index, 'quantity') }}</div>
      <div class="err-msg">{{ errorFor(index, 'price') }}</div>
      <div></div>
    </div>
    <div class="row">
      <div class="field">
        <input
          v-model="row.article"
          placeholder="Piem. 12345"
          inputmode="numeric"
          :class="{ 'has-error': errorFor(index, 'article') }"
        />
      </div>
      <div class="field">
        <input
          v-model.number="row.quantity"
          type="number" step="1" min="0" inputmode="numeric"
          :class="{ 'has-error': errorFor(index, 'quantity') }"
        />
      </div>
      <div class="field">
        <input
          v-model.number="row.price"
          type="number" step="0.01" min="0" inputmode="decimal"
          :class="{ 'has-error': errorFor(index, 'price') }"
        />
      </div>
      <button
        class="icon-btn"
        @click="$emit('remove')"
        :disabled="disableRemove"
        title="Noņemt rindu"
        aria-label="Noņemt rindu"
      >×</button>
    </div>
  </div>
</template>

<style scoped>
.row {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 40px;
  gap: 12px;
  align-items: center;
}
.row-block {
  margin-bottom: 4px;
}

.field input {
  width: 100%;
  box-sizing: border-box;
  padding: 10px 12px;
  font-size: 14px;
  font-family: inherit;
  color: #1f2937;
  background: #ffffff;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  transition: border-color 120ms ease, box-shadow 120ms ease, background 120ms ease;
}
.field input::placeholder {
  color: #9ca3af;
}
.field input:hover {
  border-color: #9ca3af;
}
.field input:focus {
  outline: none;
  border-color: #2563eb;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.18);
}
.field input.has-error {
  border-color: #dc2626;
  background: #fff5f5;
}
.field input.has-error:focus {
  box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.18);
}

.row.errors .err-msg {
  font-size: 12px;
  color: #dc2626;
  min-height: 16px;
  padding: 0 2px;
}

.icon-btn {
  width: 36px;
  height: 36px;
  font-size: 18px;
  line-height: 1;
  color: #6b7280;
  background: transparent;
  border: 1px solid transparent;
  border-radius: 8px;
  cursor: pointer;
  transition: background 120ms ease, color 120ms ease, border-color 120ms ease;
}
.icon-btn:hover:not(:disabled) {
  color: #dc2626;
  background: #fef2f2;
  border-color: #fecaca;
}
.icon-btn:disabled {
  opacity: 0.3;
  cursor: not-allowed;
}
</style>
