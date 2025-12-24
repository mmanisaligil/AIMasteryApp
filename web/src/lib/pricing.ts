export const emailPrice = () => 29
export const briefPrice = (content: string) => 19 + Math.ceil(Math.max(content.length - 2000, 0) / 500)
export const meetingPrice = () => 25
export const decisionPrice = (content: string) => 29 + Math.ceil(Math.max(content.length - 2000, 0) / 500)
export const erPrice = (rows: number, reviewMode: boolean) => {
  const base = Math.round((Math.max(rows, 1) / 1000) * 49)
  return reviewMode ? base + 19 : base
}
