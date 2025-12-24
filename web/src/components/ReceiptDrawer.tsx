import { useState } from 'react'
import { useI18n } from '../lib/i18n'

export const ReceiptDrawer = ({ receipt }: { receipt: any }) => {
  const [showJson, setShowJson] = useState(false)
  const { t } = useI18n()

  if (!receipt) return null

  const downloadJson = () => {
    const blob = new Blob([JSON.stringify(receipt.payload, null, 2)], { type: 'application/json' })
    const url = URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = `receipt-${receipt.payload.trace_id}.json`
    link.click()
    URL.revokeObjectURL(url)
  }

  return (
    <div className="receipt-drawer">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <strong>{t('receiptDrawer')}</strong>
        <div style={{ display: 'flex', gap: '8px' }}>
          <button className="button secondary" onClick={() => setShowJson(!showJson)}>
            JSON
          </button>
          <button className="button secondary" onClick={downloadJson}>
            Download
          </button>
        </div>
      </div>
      <pre style={{ whiteSpace: 'pre-wrap', marginTop: 12 }}>
        {JSON.stringify(showJson ? receipt.payload : receipt.payload, null, 2)}
      </pre>
      <div>
        <strong>Signature:</strong> {receipt.signature}
      </div>
    </div>
  )
}
