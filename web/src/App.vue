<script setup>
import { reactive, computed } from 'vue'
import { useProducts } from './composables/useProducts'
import ProductRow from './components/ProductRow.vue'
import ResultBanner from './components/ResultBanner.vue'

const { result, errors, loading, checkRows, errorFor } = useProducts()

const state = reactive({
  rows: [{ article: '', quantity: 1, price: 0 }],
})

const generalErrors = computed(() =>
  errors.value.filter(e => e.row === null)
)

function addRow() {
  state.rows.push({ article: '', quantity: 1, price: 0 })
}

function removeRow(index) {
  state.rows.splice(index, 1)
  if (state.rows.length === 0) addRow()
}

async function handleCheck() {
  await checkRows(state.rows)
}
</script>

<template>
  <div class="page">
    <header class="page-header">
      <h1>Iepirkumi.lv mājas darbs</h1>
      <p class="subtitle">Ievadi artikulus un saņem kopsummu vārdiem</p>
    </header>

    <section class="card">
      <div class="row-header">
        <div>Artikuls</div>
        <div>Daudzums</div>
        <div>Cena, €</div>
        <div></div>
      </div>

      <ProductRow
        v-for="(row, index) in state.rows"
        :key="index"
        :row="row"
        :index="index"
        :disable-remove="state.rows.length === 1"
        :error-for="errorFor"
        @remove="removeRow(index)"
      />

      <div class="actions">
        <button class="btn btn-secondary" @click="addRow">
          <span class="plus">+</span> Pievienot rindu
        </button>
        <button class="btn btn-primary" @click="handleCheck" :disabled="loading">
          {{ loading ? 'Pārbauda...' : 'Pārbaudīt' }}
        </button>
      </div>
    </section>

    <ResultBanner :errors="generalErrors" :result="result" />
  </div>
</template>

<style scoped>
.page {
  max-width: 760px;
  margin: 48px auto;
  padding: 0 16px;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  color: #1f2937;
}

.page-header {
  margin-bottom: 24px;
}
.page-header h1 {
  margin: 0;
  font-size: 28px;
  font-weight: 700;
  letter-spacing: -0.02em;
}
.subtitle {
  margin: 4px 0 0;
  color: #6b7280;
  font-size: 14px;
}

.card {
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 12px rgba(15, 23, 42, 0.04);
}

.row-header {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 40px;
  gap: 12px;
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: #6b7280;
  margin-bottom: 8px;
  padding: 0 2px;
}

.actions {
  display: flex;
  gap: 8px;
  justify-content: flex-end;
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #f1f5f9;
}

.btn {
  padding: 10px 18px;
  font-size: 14px;
  font-weight: 500;
  font-family: inherit;
  border-radius: 8px;
  border: 1px solid transparent;
  cursor: pointer;
  transition: background 120ms ease, border-color 120ms ease, color 120ms ease, box-shadow 120ms ease;
}
.btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
.btn-primary {
  background: #2563eb;
  color: white;
}
.btn-primary:hover:not(:disabled) {
  background: #1d4ed8;
}
.btn-primary:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.35);
}
.btn-secondary {
  background: #ffffff;
  border-color: #d1d5db;
  color: #1f2937;
}
.btn-secondary:hover:not(:disabled) {
  background: #f9fafb;
  border-color: #9ca3af;
}
.btn-secondary .plus {
  color: #2563eb;
  font-weight: 700;
  margin-right: 2px;
}
</style>
