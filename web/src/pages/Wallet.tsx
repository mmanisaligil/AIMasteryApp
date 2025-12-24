import { useEffect, useState } from 'react'
import { getLedger, purchasePack } from '../lib/api'
import { useI18n } from '../lib/i18n'

const formatUsd = (cents: number) => `$${(cents / 100).toFixed(2)} USD`

const packs = [
  { sku: 'pack_3', label: '$3' },
  { sku: 'pack_10', label: '$10' },
  { sku: 'pack_25', label: '$25' },
]

export const Wallet = () => {
  const [ledger, setLedger] = useState<
    { amount_cents: number; entry_type: string; description?: string; created_at: string }[]
  >([])
  const { t } = useI18n()

  const refreshLedger = () => {
    getLedger().then(setLedger).catch(() => setLedger([]))
  }

  useEffect(() => {
    refreshLedger()
  }, [])

  const handlePurchase = async (sku: string) => {
    await purchasePack(sku)
    refreshLedger()
  }

  return (
    <div className="main-content">
      <section className="card">
        <h2>{t('packPurchase')}</h2>
        <div style={{ display: 'flex', gap: '12px', marginTop: '16px' }}>
          {packs.map((pack) => (
            <button key={pack.sku} className="button" onClick={() => handlePurchase(pack.sku)}>
              {pack.label}
            </button>
          ))}
        </div>
      </section>

      <section>
        <h2>{t('ledgerTitle')}</h2>
        <div className="list" style={{ marginTop: '12px' }}>
          {ledger.length === 0 ? (
            <div className="card">Henüz hareket yok.</div>
          ) : (
            ledger.map((entry, index) => (
              <div key={index} className="card">
                <strong>{entry.entry_type}</strong> • {formatUsd(entry.amount_cents)}
                <div style={{ color: 'var(--text-secondary)', marginTop: '4px' }}>
                  {entry.description}
                </div>
              </div>
            ))
          )}
        </div>
      </section>
    </div>
  )
}
