'use client';

import { FormEvent, useState } from 'react';
import Link from 'next/link';
import Image from 'next/image';

interface ShoppingItem {
  id: string;
  name: string;
  quantity: string;
  bought: boolean;
}

const INITIAL_ITEMS: ShoppingItem[] = [
  { id: '1', name: 'Mleko 1l', quantity: '2 szt.', bought: false },
  { id: '2', name: 'Chleb tostowy', quantity: '1 szt.', bought: false },
  { id: '3', name: 'Jabłka', quantity: '1 kg', bought: true },
];

export default function ShoppingListPage() {
  const [items, setItems] = useState<ShoppingItem[]>(INITIAL_ITEMS);
  const [name, setName] = useState('');
  const [quantity, setQuantity] = useState('');
  const [error, setError] = useState<string | null>(null);

  const handleAddItem = (e: FormEvent) => {
    e.preventDefault();
    const trimmedName = name.trim();

    if (!trimmedName) {
      setError('Podaj nazwę produktu.');
      return;
    }

    const newItem: ShoppingItem = {
      id: `${Date.now()}-${Math.random().toString(36).slice(2, 7)}`,
      name: trimmedName,
      quantity: quantity.trim() || '1 szt.',
      bought: false,
    };

    setItems((prev) => [newItem, ...prev]);
    setName('');
    setQuantity('');
    setError(null);
  };

  const handleToggleBought = (id: string) => {
    setItems((prev) =>
      prev.map((item) =>
        item.id === id ? { ...item, bought: !item.bought } : item
      )
    );
  };

  const handleDeleteItem = (id: string) => {
    setItems((prev) => prev.filter((item) => item.id !== id));
  };

  const handleClearBought = () => {
    setItems((prev) => prev.filter((item) => !item.bought));
  };

  const boughtCount = items.filter((item) => item.bought).length;
  const remainingCount = items.length - boughtCount;

  return (
    <div className="min-h-screen bg-gray-50 text-gray-900">
      {/* Pasek górny */}
      <header className="fixed top-0 left-0 right-0 z-50 flex h-16 items-center justify-between border-b border-gray-200 bg-white px-6 shadow-sm">
        <div className="flex items-center gap-3">
          <Image
            src="/logo.png"
            alt="Logo aplikacji"
            width={120}
            height={36}
            style={{ width: 'auto', height: 'auto' }}
            className="object-contain"
          />
        </div>

        <Link
          href="/login"
          className="rounded-lg bg-red-600 px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-red-700"
        >
          Logowanie
        </Link>
      </header>

      {/* Pasek boczny po lewej stronie */}
      <aside className="fixed top-16 left-0 bottom-0 z-40 w-64 border-r border-gray-200 bg-white p-4">
        <nav className="flex flex-col space-y-2">
          <Link
            href="/"
            className="rounded-lg bg-red-50 px-4 py-2.5 text-sm font-medium text-gray-900 transition-colors hover:bg-red-200"
          >
            Pulpit
          </Link>

          <Link
            href="/lista"
            className="rounded-lg bg-red-500 px-4 py-2.5 text-sm font-medium text-white transition-colors"
          >
            Lista Zakupów
          </Link>

          <Link
            href="/karta"
            className="rounded-lg bg-red-50 px-4 py-2.5 text-sm font-medium text-gray-900 transition-colors hover:bg-red-200"
          >
            Karta
          </Link>

          <Link
            href="/kupony"
            className="rounded-lg bg-red-50 px-4 py-2.5 text-sm font-medium text-gray-900 transition-colors hover:bg-red-200"
          >
            Kupony
          </Link>

          <Link
            href="/profil"
            className="rounded-lg bg-red-50 px-4 py-2.5 text-sm font-medium text-gray-900 transition-colors hover:bg-red-200"
          >
            Profil
          </Link>
        </nav>
      </aside>

      {/* Główna treść strony */}
      <main className="pt-16 pl-64">
        <div className="max-w-3xl p-8">
          <div className="mb-6 flex flex-wrap items-end justify-between gap-4">
            <div>
              <h1 className="mb-1 text-2xl font-bold">Lista zakupów</h1>
            </div>

            <div className="rounded-xl bg-red-50 px-4 py-2.5 text-right">
              <p className="text-xs font-medium uppercase tracking-wider text-red-700">
                Do kupienia
              </p>
              <p className="text-xl font-bold text-red-600">
                {remainingCount} / {items.length}
              </p>
            </div>
          </div>

          <div className="space-y-6">
            {/* Formularz dodawania nowej pozycji */}
            <section className="rounded-2xl border border-gray-200 bg-white p-6 shadow-sm">
              <h2 className="mb-4 text-base font-semibold text-gray-900">
                Dodaj nowy produkt
              </h2>

              <form
                onSubmit={handleAddItem}
                className="flex flex-col gap-3 sm:flex-row"
              >
                <input
                  type="text"
                  value={name}
                  onChange={(e) => {
                    setName(e.target.value);
                    if (error) setError(null);
                  }}
                  placeholder="Nazwa produktu (np. Masło)"
                  aria-label="Nazwa produktu"
                  className="flex-1 rounded-lg border border-gray-300 px-3.5 py-2 text-sm text-gray-900 placeholder:text-gray-400 focus:border-red-500 focus:outline-none"
                />

                <input
                  type="text"
                  value={quantity}
                  onChange={(e) => setQuantity(e.target.value)}
                  placeholder="Ilość (np. 1 szt.)"
                  aria-label="Ilość"
                  className="w-full rounded-lg border border-gray-300 px-3.5 py-2 text-sm text-gray-900 placeholder:text-gray-400 focus:border-red-500 focus:outline-none sm:w-40"
                />

                <button
                  type="submit"
                  className="rounded-lg bg-red-600 px-5 py-2 text-sm font-medium text-white transition-colors hover:bg-red-700"
                >
                  Dodaj
                </button>
              </form>

              {error && (
                <p className="mt-2 text-sm font-medium text-red-600">{error}</p>
              )}
            </section>

            {/* Lista produktów */}
            <section className="rounded-2xl border border-gray-200 bg-white p-6 shadow-sm">
              <div className="mb-4 flex items-center justify-between gap-4 border-b border-gray-100 pb-3">
                <h2 className="text-base font-semibold text-gray-900">
                  Pozycje na liście ({items.length})
                </h2>

                {boughtCount > 0 && (
                  <button
                    type="button"
                    onClick={handleClearBought}
                    className="rounded-lg border border-gray-300 bg-white px-3 py-1.5 text-xs font-medium text-gray-700 transition-colors hover:bg-gray-100"
                  >
                    Usuń kupione ({boughtCount})
                  </button>
                )}
              </div>

              {items.length === 0 ? (
                <p className="py-8 text-center text-sm text-gray-500">
                  Twoja lista zakupów jest pusta. Dodaj pierwszy produkt powyżej.
                </p>
              ) : (
                <ul className="divide-y divide-gray-100">
                  {items.map((item) => (
                    <li
                      key={item.id}
                      className="flex items-center justify-between gap-4 py-3"
                    >
                      <label className="flex flex-1 cursor-pointer items-center gap-3">
                        <input
                          type="checkbox"
                          checked={item.bought}
                          onChange={() => handleToggleBought(item.id)}
                          className="h-4 w-4 rounded border-gray-300 accent-red-600"
                        />
                        <span
                          className={`text-sm font-medium ${
                            item.bought
                              ? 'text-gray-400 line-through'
                              : 'text-gray-900'
                          }`}
                        >
                          {item.name}
                        </span>
                        <span className="rounded-md bg-gray-100 px-2 py-0.5 text-xs text-gray-600">
                          {item.quantity}
                        </span>
                      </label>

                      <button
                        type="button"
                        onClick={() => handleDeleteItem(item.id)}
                        className="rounded-lg px-2.5 py-1 text-xs font-medium text-red-600 transition-colors hover:bg-red-50"
                      >
                        Usuń
                      </button>
                    </li>
                  ))}
                </ul>
              )}
            </section>
          </div>
        </div>
      </main>
    </div>
  );
}