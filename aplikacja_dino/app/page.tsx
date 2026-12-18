'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import Image from 'next/image';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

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

interface PromotionalProduct {
  id: number;
  name: string;
  image: string;
  promo: string;
}

const promotionalProducts: PromotionalProduct[] = [
  {
    id: 1,
    name: 'Kawa ziarnista Arabica 1kg',
    image: '/brak_obrazka.jpg',
    promo: '-25% z kartą lojalnościową',
  },
  {
    id: 2,
    name: 'Oliwa z oliwek Extra Virgin 750ml',
    image: '/brak_obrazka.jpg',
    promo: 'Drugi produkt 50% taniej',
  },
  {
    id: 3,
    name: 'Miód wielokwiatowy naturalny 400g',
    image: '/brak_obrazka.jpg',
    promo: 'Cena specjalna: 19,99 zł',
  },
  {
    id: 4,
    name: 'Herbata zielona liściasta 200g',
    image: '/brak_obrazka.jpg',
    promo: '2 + 1 gratis',
  },
  {
    id: 5,
    name: 'Masło ekstra 82% 200g',
    image: '/brak_obrazka.jpg',
    promo: '3 + 1 gratis z aplikacją',
  },
  {
    id: 6,
    name: 'Sok pomarańczowy 100% 1L',
    image: '/brak_obrazka.jpg',
    promo: '-30% przy zakupie 2 szt.',
  },
];

export default function HomePage() {
  const [user, setUser] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchUser = async () => {
      try {
        const token =
          localStorage.getItem('access_token') ||
          localStorage.getItem('token');

        if (!token) {
          setUser(null);
          setLoading(false);
          return;
        }

        const response = await fetch(`${API_URL}/users/me`, {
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

  const displayName = user?.first_name || user?.email;

  return (
    <div className="min-h-screen bg-gray-50 text-gray-900">
      
      <main className="pt-16 pl-64">
        <div className="p-8">
          <h1 className="mb-4 text-2xl font-bold">Witaj w aplikacji Dino!</h1>
          <p className="mb-6 text-gray-600">
            Sprawdź aktualne promocje przygotowane specjalnie dla Ciebie.
          </p>

          <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
            {promotionalProducts.map((product) => (
              <div
                key={product.id}
                className="flex flex-col overflow-hidden rounded-lg border border-gray-200 bg-white shadow-sm transition-shadow hover:shadow-md"
              >
                <div className="relative h-48 w-full bg-gray-100">
                  <Image
                    src={product.image}
                    alt={product.name}
                    fill
                    sizes="(max-width: 768px) 100vw, 50vw"
                    loading="eager"
                    className="object-cover"
                  />
                </div>

                <div className="flex flex-1 flex-col justify-between p-5">
                  <div>
                    <span className="inline-block rounded-full bg-red-100 px-3 py-1 text-xs font-semibold text-red-700">
                      {product.promo}
                    </span>
                    <h2 className="mt-3 text-lg font-semibold text-gray-900">
                      {product.name}
                    </h2>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </main>
    </div>
  );
}