'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import Image from 'next/image';

interface UserProfile {
  id: string;
  email: string;
  first_name: string | null;
  phone_number: string | null;
  loyalty_card: {
    card_number: string;
    points_balance: number;
    barcode_format: string;
  };
}

export default function HomePage() {
  const [user, setUser] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchUser = async () => {
      try {
        // Sprawdzamy typowe klucze w localStorage, pod którymi login/page.tsx może zapisywać access_token
        const token =
          localStorage.getItem('access_token') ||
          localStorage.getItem('token');

        if (!token) {
          setUser(null);
          setLoading(false);
          return;
        }

        const response = await fetch('/users/me', {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        });

        if (response.ok) {
          const result = await response.json();
          if (result.success && result.data) {
            setUser(result.data);
          }
        } else {
          // Jeśli token wygasł lub jest nieprawidłowy (HTTP 401), czyścimy stan
          setUser(null);
        }
      } catch (error) {
        console.error('Błąd podczas pobierania danych użytkownika:', error);
        setUser(null);
      } finally {
        setLoading(false);
      }
    };

    fetchUser();
  }, []);

  // Jeśli użytkownik nie podał imienia przy rejestracji (first_name === null), wyświetlamy jego e-mail
  const displayName = user?.first_name || user?.email;

  return (
    <div className="min-h-screen bg-gray-50 text-gray-900">
      {/* Pasek górny */}
      <header className="fixed top-0 left-0 right-0 z-50 flex h-16 items-center justify-between border-b border-gray-200 bg-white px-6 shadow-sm">
        {/* Lewy górny róg: Logo + dynamiczne powitanie */}
        <div className="flex items-center gap-3">
          <Image
            src="/logo.png"
            alt="Logo aplikacji"
            width={36}
            height={36}
            className="object-contain"
          />
          {!loading && displayName && (
            <span className="text-sm font-medium text-gray-700">
              Witaj, <strong className="font-semibold text-gray-900">{displayName}</strong>
            </span>
          )}
        </div>

        {/* Prawy górny róg: Przycisk logowania widoczny tylko dla niezalogowanych */}
        <div>
          {!loading && !user && (
            <Link
              href="/login"
              className="rounded-lg bg-blue-600 px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-blue-700"
            >
              Logowanie
            </Link>
          )}
        </div>
      </header>

      {/* Pasek boczny po lewej stronie */}
      <aside className="fixed top-16 left-0 bottom-0 z-40 w-64 border-r border-gray-200 bg-white p-4">
        <nav className="flex flex-col space-y-2">
          <Link
            href="/"
            className="rounded-lg bg-blue-50 px-4 py-2.5 text-sm font-medium text-blue-700 transition-colors"
          >
            Pulpit
          </Link>

          <Link
            href="/lista"
            className="rounded-lg bg-blue-50 px-4 py-2.5 text-sm font-medium text-blue-700 transition-colors"
          >
            Lista Zakupów
          </Link>

          <Link
            href="/karta"
            className="rounded-lg bg-blue-50 px-4 py-2.5 text-sm font-medium text-blue-700 transition-colors"
          >
            Karta
          </Link>

          <Link
            href="/kupony"
            className="rounded-lg bg-blue-50 px-4 py-2.5 text-sm font-medium text-blue-700 transition-colors"
          >
            Kupony
          </Link>

          <Link
            href="/profil"
            className="rounded-lg bg-blue-50 px-4 py-2.5 text-sm font-medium text-blue-700 transition-colors"
          >
            Profil
          </Link>
        </nav>
      </aside>

      {/* Główna treść strony */}
      <main className="pt-16 pl-64">
        <div className="p-8">
          <h1 className="mb-4 text-2xl font-bold">Witaj w aplikacji Dino!</h1>
          <p className="mb-6 text-gray-600">
            Przewiń stronę w dół, aby zobaczyć, że górny oraz lewy pasek pozostają na swoim miejscu.
          </p>

          {/* Przykładowa zawartość generująca scrollowanie */}
          <div className="space-y-4">
            {Array.from({ length: 15 }).map((_, i) => (
              <div
                key={i}
                className="rounded-lg border border-gray-200 bg-white p-6 shadow-sm"
              >
                <h2 className="text-lg font-semibold">Sekcja {i + 1}</h2>
                <p className="mt-2 text-gray-600">
                  Przykładowa treść strony demonstracyjnej, dzięki której można przetestować
                  działanie stałych pasków nawigacyjnych.
                </p>
              </div>
            ))}
          </div>
        </div>
      </main>
    </div>
  );
}