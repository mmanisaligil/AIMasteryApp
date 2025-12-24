import { createContext, useContext, useMemo, useState } from 'react'

const translations = {
  tr: {
    navHome: 'Ana Sayfa',
    navWallet: 'Cüzdan',
    navReceipts: 'Makbuzlar',
    theme: 'Tema',
    walletBalance: 'Bakiye',
    tilesTitle: 'Hızlı Başlatıcılar',
    recentRuns: 'Son Çalıştırmalar',
    pinnedOutputs: 'Sabitlenen Çıktılar',
    runButton: 'Çalıştır',
    receiptDrawer: 'Makbuz',
    loadSample: 'Örnek CSV yükle',
    language: 'Dil',
    estimate: 'Tahmini',
    charged: 'Ücret',
    reviewMode: 'İnceleme modu',
    useCase: 'Kullanım senaryosu',
    packPurchase: 'Paket satın al',
    ledgerTitle: 'Hareketler',
    receiptTimeline: 'Makbuz zaman çizelgesi',
    tileEmailTitle: 'Anında İş E-postası',
    tileEmailDesc: 'Kısa notlardan net bir e-posta oluşturur.',
    tileBriefTitle: 'Tek Sayfalık Özet',
    tileBriefDesc: 'Metni özet, risk ve aksiyonlara böler.',
    tileMeetingTitle: 'Toplantı Takip Notu',
    tileMeetingDesc: 'Toplantı notlarından aksiyon ve karar çıkarır.',
    tileDecisionTitle: 'Karar Notu',
    tileDecisionDesc: 'Seçenekleri ve öneriyi tek sayfada sunar.',
    tileErTitle: 'Varlık Çözümleyici',
    tileErDesc: 'CSV verisini eşleştirir ve güven skorları verir.',
  },
  en: {
    navHome: 'Home',
    navWallet: 'Wallet',
    navReceipts: 'Receipts',
    theme: 'Theme',
    walletBalance: 'Balance',
    tilesTitle: 'Quick Launchers',
    recentRuns: 'Recent Runs',
    pinnedOutputs: 'Pinned Outputs',
    runButton: 'Run',
    receiptDrawer: 'Receipt',
    loadSample: 'Load sample CSV',
    language: 'Language',
    estimate: 'Estimate',
    charged: 'Charged',
    reviewMode: 'Review mode',
    useCase: 'Use case',
    packPurchase: 'Purchase pack',
    ledgerTitle: 'Ledger',
    receiptTimeline: 'Receipt timeline',
    tileEmailTitle: 'Instant Business Email',
    tileEmailDesc: 'Turns brief notes into a clear business email.',
    tileBriefTitle: 'One-Page Brief',
    tileBriefDesc: 'Summarizes text into risks and next actions.',
    tileMeetingTitle: 'Meeting Follow-Up',
    tileMeetingDesc: 'Turns notes into recap and action items.',
    tileDecisionTitle: 'Decision Memo',
    tileDecisionDesc: 'Presents options, tradeoffs, and recommendation.',
    tileErTitle: 'Entity Resolver',
    tileErDesc: 'Matches CSV entities with confidence scores.',
  },
}

type Language = keyof typeof translations

type I18nContextValue = {
  lang: Language
  setLang: (lang: Language) => void
  t: (key: keyof typeof translations.tr) => string
}

const I18nContext = createContext<I18nContextValue | null>(null)

export const I18nProvider = ({ children }: { children: React.ReactNode }) => {
  const [lang, setLang] = useState<Language>('tr')

  const value = useMemo(() => {
    const t = (key: keyof typeof translations.tr) => translations[lang][key]
    return { lang, setLang, t }
  }, [lang])

  return <I18nContext.Provider value={value}>{children}</I18nContext.Provider>
}

export const useI18n = () => {
  const context = useContext(I18nContext)
  if (!context) {
    throw new Error('useI18n must be used inside provider')
  }
  return context
}
