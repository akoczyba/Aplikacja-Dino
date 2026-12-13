import { expect, test } from '@playwright/test';
import { KONTO, bug, token, zaloguj, zalogujIPrzejdz } from './helpers';

test.describe('US-02 Logowanie i wylogowanie z aplikacji (JWT)', () => {
  test('TC-US02-003 poprawne dane – token JWT i przekierowanie na Pulpit', async ({ page }) => {
    await zaloguj(page);
    await expect(page).toHaveURL('/');
    expect(await token(page), 'token JWT w localStorage').toBeTruthy();
    await expect(page.getByText(`Cześć, ${KONTO.imie}`)).toBeVisible();
  });

  test('TC-US02-004 błędne hasło – komunikat o nieprawidłowych danych', async ({ page }) => {
    await zaloguj(page, KONTO.email, 'ZleHaslo-2026');
    await expect(page.getByText('Nieprawidłowy adres e-mail lub hasło')).toBeVisible();
    await expect(page).toHaveURL('/login');
    expect(await token(page)).toBeNull();
  });

  test('TC-US02-008 nieistniejący e-mail – komunikat o nieprawidłowych danych', async ({ page }) => {
    await zaloguj(page, 'nie.istnieje@dino-test.pl', KONTO.haslo);
    await expect(page.getByText('Nieprawidłowy adres e-mail lub hasło')).toBeVisible();
    expect(await token(page)).toBeNull();
  });

  test('TC-US02-005 „Wyloguj” w Profilu usuwa token i wraca do ekranu logowania', async ({ page }) => {
    bug('BUG-E2E-07');
    await zalogujIPrzejdz(page, '/profil');
    await page.getByRole('button', { name: 'Wyloguj' }).click();

    await expect.poll(() => token(page), { message: 'token usunięty' }).toBeNull();
    await expect(page, 'powrót do ekranu logowania').toHaveURL('/login');
  });

  test('TC-US02-006 Profil pokazuje dane zalogowanego użytkownika', async ({ page }) => {
    bug('BUG-E2E-03');
    await zalogujIPrzejdz(page, '/profil');
    await expect(page.getByText(KONTO.email).first()).toBeVisible();
    await expect(page.getByText('podgląd demo')).toHaveCount(0);
  });

  test('TC-US02-007 nagłówek odzwierciedla stan zalogowania na każdym ekranie', async ({ page }) => {
    bug('BUG-E2E-05');
    await zalogujIPrzejdz(page);
    for (const sciezka of ['/', '/karta', '/profil']) {
      await page.goto(sciezka);
      await expect(page.getByRole('banner').getByText(`Cześć, ${KONTO.imie}`), `nagłówek na ${sciezka}`).toBeVisible();
    }
  });
});
