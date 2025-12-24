import { useEffect, useState } from 'react'
import { getReceipts } from '../lib/api'
import { useI18n } from '../lib/i18n'

export const Receipts = () => {
  const [receipts, setReceipts] = useState<
    { trace_id: string; kind: string; json_blob: any; signature: string; created_at: string; dispute_status?: string }[]
  >([])
  const { t } = useI18n()

  useEffect(() => {
    getReceipts().then(setReceipts).catch(() => setReceipts([]))
  }, [])

  return (
    <div className="main-content">
      <h2>{t('receiptTimeline')}</h2>
      <div className="list" style={{ marginTop: '12px' }}>
        {receipts.length === 0 ? (
          <div className="card">Henüz makbuz yok.</div>
        ) : (
          receipts.map((receipt) => (
            <div key={receipt.trace_id} className="card">
              <strong>{receipt.kind}</strong>
              <div style={{ color: 'var(--text-secondary)', marginTop: '4px' }}>{receipt.trace_id}</div>
              {receipt.dispute_status && (
                <div className="badge">Dispute: {receipt.dispute_status}</div>
              )}
              <pre style={{ whiteSpace: 'pre-wrap', marginTop: '12px' }}>
                {JSON.stringify(receipt.json_blob, null, 2)}
              </pre>
            </div>
          ))
        )}
      </div>
    </div>
  )
}
