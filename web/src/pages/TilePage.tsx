import { useEffect, useMemo, useState } from 'react'
import { useParams } from 'react-router-dom'
import { runTile } from '../lib/api'
import { ReceiptDrawer } from '../components/ReceiptDrawer'
import { useI18n } from '../lib/i18n'
import { emailPrice, briefPrice, meetingPrice, decisionPrice, erPrice } from '../lib/pricing'

const tileConfig = {
  email: {
    titleKey: 'tileEmailTitle',
    endpoint: '/tiles/email/run',
  },
  brief: {
    titleKey: 'tileBriefTitle',
    endpoint: '/tiles/brief/run',
  },
  'meeting-followup': {
    titleKey: 'tileMeetingTitle',
    endpoint: '/tiles/meeting_followup/run',
  },
  'decision-memo': {
    titleKey: 'tileDecisionTitle',
    endpoint: '/tiles/decision_memo/run',
  },
  'entity-resolver': {
    titleKey: 'tileErTitle',
    endpoint: '/tiles/er/run',
  },
} as const

type TileKey = keyof typeof tileConfig

const formatUsd = (cents: number) => `$${(cents / 100).toFixed(2)} USD`

export const TilePage = () => {
  const { tileKey } = useParams()
  const config = tileKey ? tileConfig[tileKey as TileKey] : null
  const [content, setContent] = useState('')
  const [output, setOutput] = useState<Record<string, unknown> | null>(null)
  const [receipt, setReceipt] = useState<any>(null)
  const [reviewMode, setReviewMode] = useState(false)
  const [useCase, setUseCase] = useState('crm_dedup')
  const { t } = useI18n()

  useEffect(() => {
    setOutput(null)
    setReceipt(null)
    setContent('')
  }, [tileKey])

  const estimate = useMemo(() => {
    if (tileKey === 'email') return emailPrice()
    if (tileKey === 'brief') return briefPrice(content)
    if (tileKey === 'meeting-followup') return meetingPrice()
    if (tileKey === 'decision-memo') return decisionPrice(content)
    if (tileKey === 'entity-resolver') {
      const rows = content.split('\n').filter((row) => row.trim()).length - 1
      return erPrice(Math.max(rows, 0), reviewMode)
    }
    return 0
  }, [content, reviewMode, tileKey])

  if (!config) {
    return <div className="main-content">Bilinmeyen tile.</div>
  }

  const run = async () => {
    const payload =
      tileKey === 'entity-resolver'
        ? { csv_text: content, review_mode: reviewMode, use_case: useCase }
        : { content }
    const result = await runTile(config.endpoint, payload)
    setOutput(result.output)
    setReceipt(result.receipt)
  }

  const loadSample = async (path: string) => {
    const response = await fetch(path)
    setContent(await response.text())
  }

  return (
    <div className="main-content">
      <div className="card">
        <h2>{t(config.titleKey)}</h2>
        <p style={{ color: 'var(--text-secondary)', marginTop: '8px' }}>
          {t('estimate')}: {formatUsd(estimate)}
        </p>
      </div>

      <div className="tile-layout">
        <div className="card">
          <label>Girdi</label>
          <textarea rows={12} value={content} onChange={(event) => setContent(event.target.value)} />

          {tileKey === 'entity-resolver' && (
            <div style={{ marginTop: '12px', display: 'grid', gap: '8px' }}>
              <label>
                {t('useCase')}
                <select className="select" value={useCase} onChange={(event) => setUseCase(event.target.value)}>
                  <option value="crm_dedup">crm_dedup</option>
                  <option value="compliance_strict">compliance_strict</option>
                  <option value="lead_enrichment">lead_enrichment</option>
                </select>
              </label>
              <label style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
                <input type="checkbox" checked={reviewMode} onChange={(event) => setReviewMode(event.target.checked)} />
                {t('reviewMode')}
              </label>
              <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
                <button className="button secondary" onClick={() => loadSample('/samples/companies.csv')}>
                  {t('loadSample')} (Şirketler)
                </button>
                <button className="button secondary" onClick={() => loadSample('/samples/persons.csv')}>
                  {t('loadSample')} (Kişiler)
                </button>
                <button className="button secondary" onClick={() => loadSample('/samples/products.csv')}>
                  {t('loadSample')} (Ürünler)
                </button>
              </div>
            </div>
          )}

          <button className="button" style={{ marginTop: '16px' }} onClick={run}>
            {t('runButton')} — {formatUsd(estimate)}
          </button>
        </div>

        <div className="output-panel">
          <h3>Çıktı</h3>
          <pre style={{ whiteSpace: 'pre-wrap', marginTop: '12px' }}>
            {output ? JSON.stringify(output, null, 2) : 'Henüz sonuç yok.'}
          </pre>
          {receipt && (
            <div style={{ marginTop: '12px' }}>
              <span className="badge">{t('charged')}: {formatUsd(receipt.payload.price_cents || estimate)}</span>
            </div>
          )}
          <ReceiptDrawer receipt={receipt} />
        </div>
      </div>
    </div>
  )
}
