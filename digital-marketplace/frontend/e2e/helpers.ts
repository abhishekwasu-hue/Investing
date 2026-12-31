import { expect, Page } from "@playwright/test";

/** Opens an admin section the way staff do: the side menu on wide screens, the "Section" list on phones. */
export async function openTab(page: Page, name: string) {
  await expect(page.getByRole("heading", { name: "Admin control centre" })).toBeVisible();
  const list = page.getByLabel("Section", { exact: true });
  if (await list.isVisible()) await list.selectOption(name); else await page.getByRole("tab", { name }).click();
  await expect(page).toHaveURL(new RegExp(`tab=${name.toLowerCase()}`));
}
/** Our own confirmation window (never the browser's). */
export const answer = async (page: Page, button: string) => { await page.getByRole("dialog").getByRole("button", { name: button }).click(); };
