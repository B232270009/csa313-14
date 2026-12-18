import { test, expect, type Locator } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

// demo файлыг file:// URL болгоно (зам дахь зай, кирилл үсгийг зөв кодлоно)
const pageUrl = (name: string) => pathToFileURL(path.resolve(__dirname, '..', name)).href;

// Аль хуудсыг шалгахаа орчны хувьсагчаар сольно:
//   DEMO=demo-v2.html npx playwright test
const DEMO = process.env.DEMO ?? 'demo-v1.html';

test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// Демо хуудсанд сервер байхгүй тул илгээлтийг ажиглаад навигацыг зогсооно.
async function expectLoginSubmit(button: Locator) {
  const form = button.page().locator('form');
  await expect(form).toHaveCount(1);
  await form.evaluate(element => {
    element.addEventListener('submit', event => {
      event.preventDefault();
      element.setAttribute('data-submitted', 'true');
    }, { once: true });
  });
  await button.click();
  await expect(form).toHaveAttribute('data-submitted', 'true');
}

test('healed — demo-v2.html', async ({ page }) => {
  await page.goto(pageUrl('demo-v2.html'));
  const button = page.locator('form.auth-form button[type="submit"]');
  await expect(button).toHaveText('Нэвтрэх');
  await expectLoginSubmit(button);
});

test(`семантик локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await expectLoginSubmit(page.getByRole('button', { name: 'Нэвтрэх' }));
});
