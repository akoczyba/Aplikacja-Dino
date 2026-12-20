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

interface Promotion {
  id: string;
  title: string;
  description: string | null;
  category: string;
  regular_price: string | number;
  promo_price: string | number;
  discount_label: string | null;
  unit: string;
  image_url: string | null;
  requires_app_card: boolean;
  valid_from: string;
  valid_to: string;
}

function formatPrice(value: string | number): string {
  const num = typeof value === 'number' ? value : parseFloat(value);
  if (Number.isNaN(num)) return String(value);
  return num.toFixed(2).replace('.', ',');
}

export default function HomePage() {
  const [user, setUser] = useState<UserProfile | null>(null);
  const [loadingUser, setLoadingUser] = useState(true);

  const [categories, setCategories] = useState<string[]>([]);
  const [selectedCategory, setSelectedCategory] = useState<string>('Wszystkie');
  const [promotions, setPromotions] = useState<Promotion[]>([]);
  const [loadingPromotions, setLoadingPromotions] = useState(true);
  const [promotionsError, setPromotionsError] = useState<string | null>(null);
  const [brokenImages, setBrokenImages] = useState<Record<string, boolean>>({});

  useEffect(() => {
    const fetchUser = async () => {
      try {
        const token =
          localStorage.getItem('access_token') ||
          localStorage.getItem('token');

        if (!token) {
          setUser(null);
          setLoadingUser(false);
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
        setLoadingUser(false);
      }
    };

    fetchUser();
  }, []);

  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const response = await fetch(`${API_URL}/promotions/categories`);
        if (!response.ok) return;
        const result = await response.json();
        if (result.success && Array.isArray(result.data)) {
          setCategories(result.data);
        }
      } catch (error) {
        console.error('Błąd podczas pobierania kategorii promocji:', error);
      }
    };

    fetchCategories();
  }, []);

  useEffect(() => {
    const fetchPromotions = async () => {
      setLoadingPromotions(true);
      setPromotionsError(null);

      try {
        const params = new URLSearchParams({ only_valid: 'false' });
        if (selectedCategory !== 'Wszystkie') {
          params.set('category', selectedCategory);
        }

        const response = await fetch(
          `${API_URL}/promotions?${params.toString()}`
        );

        if (!response.ok) {
          throw new Error(`HTTP ${response.status}`);
        }

        const result = await response.json();
        if (result.success && Array.isArray(result.data)) {
          setPromotions(result.data);
        } else {
          setPromotions([]);
        }
      } catch (error) {
        console.error('Błąd podczas pobierania promocji:', error);
        setPromotionsError('Nie udało się pobrać promocji z bazy danych.');
        setPromotions([]);
      } finally {
        setLoadingPromotions(false);
      }
    };

    fetchPromotions();
  }, [selectedCategory]);

  const displayName = user?.first_name || user?.email;

  return (
    <div className="min-h-screen bg-gray-50 text-gray-900">

      <main className="pt-16 pl-48">
        <div className="p-8">
          <h1 className="mb-2 text-2xl font-bold">Witaj w aplikacji Dino!</h1>
          <p className="mb-6 text-gray-600">
            Sprawdź obecnie trwające promocje.
          </p>

          {/* Filtry kategorii */}
          <div className="mb-6 flex flex-wrap gap-2">
            {['Wszystkie', ...categories].map((category) => {
              const isActive = selectedCategory === category;
              return (
                <button
                  key={category}
                  type="button"
                  onClick={() => setSelectedCategory(category)}
                  className={`rounded-full px-4 py-1.5 text-sm font-medium transition-colors ${
                    isActive
                      ? 'bg-red-600 text-white'
                      : 'border border-gray-300 bg-white text-gray-700 hover:bg-red-50'
                  }`}
                >
                  {category}
                </button>
              );
            })}
          </div>

          {loadingPromotions ? (
            <p className="text-gray-600">Ładowanie promocji...</p>
          ) : promotionsError ? (
            <p className="rounded-lg border border-red-200 bg-red-50 p-4 text-red-700">
              {promotionsError}
            </p>
          ) : promotions.length === 0 ? (
            <p className="rounded-lg border border-gray-200 bg-white p-6 text-gray-600">
              Brak promocji dla wybranej kategorii.
            </p>
          ) : (
            <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
              {promotions.map((product) => {
                const imgSrc =
                  brokenImages[product.id] || !product.image_url
                    ? '/brak_obrazka.jpg'
                    : product.image_url;

                return (
                  <div
                    key={product.id}
                    className="flex flex-col overflow-hidden rounded-lg border border-gray-200 bg-white shadow-sm transition-shadow hover:shadow-md"
                  >
                    <div className="relative h-64 w-full bg-gray-100">
                      <Image
                        src={imgSrc}
                        alt={product.title}
                        fill
                        unoptimized
                        sizes="(max-width: 768px) 100vw, 50vw"
                        loading="eager"
                        className="object-cover"
                        onError={() =>
                          setBrokenImages((prev) => ({
                            ...prev,
                            [product.id]: true,
                          }))
                        }
                      />
                    </div>

                    <div className="flex flex-1 flex-col justify-between p-5">
                      <div>
                        <div className="flex flex-wrap items-center gap-2">
                          <span className="inline-block rounded-full bg-gray-100 px-3 py-1 text-xs font-medium text-gray-700">
                            {product.category}
                          </span>
                          {product.requires_app_card && (
                            <span className="inline-block rounded-full bg-amber-100 px-3 py-1 text-xs font-medium text-amber-800">
                              Karta Dino
                            </span>
                          )}
                        </div>

                        <h2 className="mt-3 text-lg font-semibold text-gray-900">
                          {product.title}
                        </h2>

                        {product.description && (
                          <p className="mt-1 text-sm text-gray-600">
                            {product.description}
                          </p>
                        )}
                      </div>

                      <div className="mt-4 flex items-center justify-between gap-3 border-t border-gray-100 pt-3">
                        <div className="flex items-baseline gap-2">
                          <span className="text-2xl font-bold text-red-600">
                            {formatPrice(product.promo_price)} zł
                          </span>
                          <span className="text-sm text-gray-400 line-through">
                            {formatPrice(product.regular_price)} zł
                          </span>
                          <span className="text-xs text-gray-500">
                            / {product.unit}
                          </span>
                        </div>

                        {product.discount_label && (
                          <span className="shrink-0 rounded-lg bg-red-600 px-3 py-1.5 text-lg font-extrabold text-white shadow-sm">
                            {product.discount_label}
                          </span>
                        )}
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      </main>
    </div>
  );
}