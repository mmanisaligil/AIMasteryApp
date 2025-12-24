import { useEffect } from 'react'
import { Link, Route, Routes } from 'react-router-dom'
import { Home } from './pages/Home'
import { TilePage } from './pages/TilePage'
import { Wallet } from './pages/Wallet'
import { Receipts } from './pages/Receipts'
import { ThemeSwitcher } from './components/ThemeSwitcher'
import { WalletPill } from './components/WalletPill'
import { LanguageSwitcher } from './components/LanguageSwitcher'
import { login, setToken } from './lib/api'
import { useI18n } from './lib/i18n'

const DEV_EMAIL = import.meta.env.VITE_DEV_EMAIL || 'dev@aimastery.app'
const DEV_PASSWORD = import.meta.env.VITE_DEV_PASSWORD || 'devpassword'

export const App = () => {
  const { t } = useI18n()

  useEffect(() => {
    login(DEV_EMAIL, DEV_PASSWORD)
      .then((data) => setToken(data.access_token))
      .catch(() => null)
  }, [])

  return (
    <div className="app-shell">
      <header className="top-bar">
        <div className="nav-links">
          <h1>AI Mastery App</h1>
          <Link to="/">{t('navHome')}</Link>
          <Link to="/wallet">{t('navWallet')}</Link>
          <Link to="/receipts">{t('navReceipts')}</Link>
        </div>
        <div className="nav-links">
          <LanguageSwitcher />
          <ThemeSwitcher />
          <WalletPill />
        </div>
      </header>

      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/wallet" element={<Wallet />} />
        <Route path="/receipts" element={<Receipts />} />
        <Route path="/tiles/:tileKey" element={<TilePage />} />
      </Routes>
    </div>
  )
}
