import { useState } from 'react'

const themes = [
  { key: 'apple', label: 'Apple Clean' },
  { key: 'cyber', label: 'Cyber Minimal' },
  { key: 'zombies', label: 'COD Zombies' },
] as const

export const ThemeSwitcher = () => {
  const [theme, setTheme] = useState<string>(localStorage.getItem('theme') || 'apple')

  const handleThemeChange = (next: string) => {
    setTheme(next)
    document.documentElement.dataset.theme = next
    localStorage.setItem('theme', next)
  }

  return (
    <div className="theme-switcher">
      {themes.map((item) => (
        <button
          key={item.key}
          className={`button secondary`}
          type="button"
          onClick={() => handleThemeChange(item.key)}
        >
          {item.label}
        </button>
      ))}
    </div>
  )
}
