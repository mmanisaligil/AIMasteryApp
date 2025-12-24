import { useI18n } from '../lib/i18n'

export const LanguageSwitcher = () => {
  const { lang, setLang } = useI18n()

  return (
    <select
      className="select"
      value={lang}
      onChange={(event) => setLang(event.target.value as 'tr' | 'en')}
    >
      <option value="tr">TR</option>
      <option value="en">EN</option>
    </select>
  )
}
