import { useEffect, useState } from 'react'
import { getWallet } from '../lib/api'
import { useI18n } from '../lib/i18n'

const formatUsd = (cents: number) => `$${(cents / 100).toFixed(2)} USD`

export const WalletPill = () => {
  const [balance, setBalance] = useState(0)
  const { t } = useI18n()

  useEffect(() => {
    getWallet().then((data) => setBalance(data.balance_cents)).catch(() => setBalance(0))
  }, [])

  return <div className="pill">{t('walletBalance')}: {formatUsd(balance)}</div>
}
