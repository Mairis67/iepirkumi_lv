import { ref } from 'vue'

const API = import.meta.env.VITE_API_BASE_URL ?? ''

export function useProducts() {
  const result = ref(null)
  const errors = ref([])
  const loading = ref(false)

  async function checkRows(rows) {
    loading.value = true
    errors.value = []
    result.value = null

    try {
      const res = await fetch(`${API}/api/products/check`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          rows: rows.map(r => ({
            article: String(r.article ?? '').trim(),
            quantity: String(r.quantity ?? '').trim(),
            price: String(r.price ?? '').trim(),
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
