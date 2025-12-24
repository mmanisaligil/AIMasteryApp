import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { tiles } from '../lib/tiles'
import { getRecentRuns } from '../lib/api'
import { useI18n } from '../lib/i18n'

export const Home = () => {
  const [runs, setRuns] = useState<{ trace_id: string; tile_key: string; price_cents: number }[]>([])
  const [pinned, setPinned] = useState<string[]>(() => {
    const stored = localStorage.getItem('pinned')
    return stored ? JSON.parse(stored) : []
  })
  const { t } = useI18n()

  useEffect(() => {
    getRecentRuns().then(setRuns).catch(() => setRuns([]))
  }, [])

  return (
    <div className="main-content">
      <section>
        <h2>{t('tilesTitle')}</h2>
        <div className="card-grid" style={{ marginTop: '16px' }}>
          {tiles.map((tile) => (
            <div key={tile.key} className="card">
              <h3>{t(tile.titleKey)}</h3>
              <p style={{ margin: '12px 0', color: 'var(--text-secondary)' }}>{t(tile.descriptionKey)}</p>
              <p className="pill">~15s • {tile.priceHint}</p>
              <Link className="button" to={tile.path} style={{ marginTop: '16px', display: 'inline-block' }}>
                {t('runButton')}
              </Link>
            </div>
          ))}
        </div>
      </section>

      <section>
        <h2>{t('recentRuns')}</h2>
        <div className="list" style={{ marginTop: '12px' }}>
          {runs.length === 0 ? (
            <div className="card">Henüz bir çalıştırma yok.</div>
          ) : (
            runs.map((run) => (
              <div key={run.trace_id} className="card">
                <strong>{run.tile_key}</strong> • ${(run.price_cents / 100).toFixed(2)}
              </div>
            ))
          )}
        </div>
      </section>

      <section>
        <h2>{t('pinnedOutputs')}</h2>
        <div className="list" style={{ marginTop: '12px' }}>
          {pinned.length === 0 ? (
            <div className="card">Henüz sabitlenen çıktı yok.</div>
          ) : (
            pinned.map((item, index) => (
              <div key={index} className="card">
                {item}
              </div>
            ))
          )}
        </div>
      </section>
    </div>
  )
}
