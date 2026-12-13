import { APIRequestContext, expect, test } from '@playwright/test';
import { API, apiGet, apiToken, bug, zalogujIPrzejdz } from './helpers';

// Numeracja wg zadań sprintu: US-08 = dodawanie, odznaczanie i usuwanie, US-09 = dodawanie z promocji
// (w GitHub Issues #8/#9 odwrotnie – opisane w raporcie E2E).

async function wyczyscListe(request: APIRequestContext, jwt: string) {
  const lista = await apiGet(request, '/shopping-list', jwt);
  for (const item of lista.items) {
    await request.delete(`${API}/shopping-list/${item.id}`, { headers: { Authorization: `Bearer ${jwt}` } });
  }
}

const nazwyWBazie = async (request: APIRequestContext, jwt: string) =>
  (await apiGet(request, '/shopping-list', jwt)).items.map((i: any) => i.name as string);

let jwt: string;
test.beforeEach(async ({ request }) => {
  jwt = await apiToken(request);
  await wyczyscListe(request, jwt);
});
test.afterEach(async ({ request }) => wyczyscListe(request, jwt));

test.describe('US-07 Wyświetlanie listy zakupów przypisanej do konta', () => {
  test('TC-US07-014 pusta lista konta → komunikat zachęcający do dodania pierwszej pozycji', async ({ page }) => {
    bug('BUG-E2E-10');
    await zalogujIPrzejdz(page, '/lista');
    await expect(page.getByText('Twoja lista zakupów jest pusta')).toBeVisible();
    await expect(page.getByRole('listitem').filter({ hasText: 'Usuń' })).toHaveCount(0);
  });
});

test.describe('US-08 Dodawanie, odznaczanie i usuwanie produktów', () => {
  test('TC-US08-004 dodany produkt pojawia się na liście i jest zapisany w bazie', async ({ page, request }) => {
    bug('BUG-E2E-10');
    const nazwa = `Masło PW ${Date.now()}`;
    await zalogujIPrzejdz(page, '/lista');
    await page.getByPlaceholder('Nazwa produktu (np. Masło)').fill(nazwa);
    await page.getByPlaceholder('Ilość (np. 1 szt.)').fill('2 szt.');
    await page.getByRole('button', { name: 'Dodaj', exact: true }).click();
    await expect(page.getByText(nazwa)).toBeVisible();

    await expect.poll(() => nazwyWBazie(request, jwt), { message: 'produkt w bazie' }).toContain(nazwa);
    await page.reload();
    await expect(page.getByText(nazwa), 'produkt po odświeżeniu').toBeVisible();
  });

  test('TC-US08-005 kliknięcie checkboxa przekreśla pozycję jako kupioną', async ({ page }) => {
    await zalogujIPrzejdz(page, '/lista');
    const nazwa = `Chleb PW ${Date.now()}`;
    await page.getByPlaceholder('Nazwa produktu (np. Masło)').fill(nazwa);
    await page.getByRole('button', { name: 'Dodaj', exact: true }).click();

    const pozycja = page.getByRole('listitem').filter({ hasText: nazwa });
    await pozycja.getByRole('checkbox').check();
    await expect(pozycja.getByText(nazwa)).toHaveCSS('text-decoration-line', 'line-through');
  });

  test('TC-US08-006 usunięcie produktu usuwa go z listy i z bazy', async ({ page, request }) => {
    bug('BUG-E2E-10');
    const nazwa = `Jogurt PW ${Date.now()}`;
    const res = await request.post(`${API}/shopping-list`, {
      headers: { Authorization: `Bearer ${jwt}` }, data: { name: nazwa, quantity: 1 },
    });
    expect(res.status()).toBe(201);

    await zalogujIPrzejdz(page, '/lista');
    const pozycja = page.getByRole('listitem').filter({ hasText: nazwa });
    await expect(pozycja, 'pozycja z bazy widoczna na liście').toBeVisible();
    await pozycja.getByRole('button', { name: 'Usuń' }).click();

    await expect(pozycja).toHaveCount(0);
    await expect.poll(() => nazwyWBazie(request, jwt), { message: 'produkt usunięty z bazy' }).not.toContain(nazwa);
  });
});

test.describe('US-09 Dodawanie produktu z promocji do listy', () => {
  test('TC-US09-007 „Dodaj do listy” na kafelku promocji dopisuje produkt i pokazuje potwierdzenie', async ({ page, request }) => {
    bug('BUG-E2E-11');
    await zalogujIPrzejdz(page, '/');
    const przycisk = page.getByRole('button', { name: /dodaj do listy/i }).first();
    await expect(przycisk, 'przycisk na kafelku promocji').toBeVisible();
    await przycisk.click();

    await expect(page.getByText(/dodano/i), 'krótkie potwierdzenie').toBeVisible();
    await expect
      .poll(async () => (await apiGet(request, '/shopping-list', jwt)).items.some((i: any) => i.promotion_id))
      .toBe(true);
  });
});
