const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export const getToken = () => localStorage.getItem('token')

export const setToken = (token: string) => localStorage.setItem('token', token)

const request = async <T>(path: string, options: RequestInit = {}): Promise<T> => {
  const token = getToken()
  const headers = new Headers(options.headers)
  if (token) {
    headers.set('Authorization', `Bearer ${token}`)
  }
  if (!(options.body instanceof FormData)) {
    headers.set('Content-Type', 'application/json')
  }
  const response = await fetch(`${API_URL}${path}`, { ...options, headers })
  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Unknown error' }))
    throw new Error(error.detail || 'Request failed')
  }
  return response.json() as Promise<T>
}

export const login = (email: string, password: string) =>
  request<{ access_token: string }>('/auth/login', {
    method: 'POST',
    body: JSON.stringify({ email, password }),
  })

export const getWallet = () => request<{ balance_cents: number }>('/wallet')

export const getLedger = () => request<
  { amount_cents: number; entry_type: string; trace_id?: string; description?: string; created_at: string }[]
>('/wallet/ledger')

export const purchasePack = (pack_sku: string) =>
  request<{ pack_sku: string; amount_cents: number; provider_payment_id: string; balance_cents: number }>(
    '/wallet/purchase-pack',
    { method: 'POST', body: JSON.stringify({ pack_sku }) }
  )

export const runTile = (path: string, payload: Record<string, unknown>) =>
  request<{ trace_id: string; price_cents: number; output: Record<string, unknown>; receipt: any }>(path, {
    method: 'POST',
    body: JSON.stringify(payload),
  })

export const getReceipts = () =>
  request<
    {
      trace_id: string
      kind: string
      json_blob: any
      signature: string
      created_at: string
      dispute_status?: string
    }[]
  >('/receipts')

export const getReceipt = (trace_id: string) =>
  request<{ trace_id: string; kind: string; json_blob: any; signature: string; created_at: string }>(
    `/receipts/${trace_id}`
  )

export const getRecentRuns = () =>
  request<{ trace_id: string; tile_key: string; price_cents: number; created_at: string }[]>(
    '/runs/recent'
  )

export const createDispute = (trace_id: string, message: string) =>
  request<{ trace_id: string; status: string }>(`/disputes`, {
    method: 'POST',
    body: JSON.stringify({ trace_id, message }),
  })
