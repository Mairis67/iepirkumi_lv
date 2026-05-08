import { ref } from 'vue'

const API = import.meta.env.VITE_API_BASE_URL ?? ''

function validateRows(rows) {
  const errors = []
  rows.forEach((row, index) => {
    const quantity = Number(row.quantity)
    if (!Number.isInteger(quantity) || quantity <= 0) {
      errors.push({
        row: index,
        field: 'quantity',
        message: 'Daudzumam jābūt pozitīvam veselam skaitlim',
      })
    }
  })
  return errors
}

export function useProducts() {
  const result = ref(null)
  const errors = ref([])
  const loading = ref(false)

  async function checkRows(rows) {
    loading.value = true
    errors.value = []
    result.value = null

    const clientErrors = validateRows(rows)
    if (clientErrors.length) {
      errors.value = clientErrors
      loading.value = false
      return
    }

    try {
      const res = await fetch(`${API}/api/products/check`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          rows: rows.map(r => ({
            article: (r.article ?? '').trim(),
            quantity: Number(r.quantity),
            price: Number(r.price),
          })),
        }),
      })
      const data = await res.json()
      if (!res.ok) {
        errors.value = data.errors || [{ row: null, field: null, message: data.error || `HTTP ${res.status}` }]
      } else {
        result.value = data
      }
    } catch (e) {
      errors.value = [{ row: null, field: null, message: e.message }]
    } finally {
      loading.value = false
    }
  }

  function errorFor(rowIndex, field) {
    return errors.value.find(e => e.row === rowIndex && e.field === field)?.message
  }

  return { result, errors, loading, checkRows, errorFor }
}
