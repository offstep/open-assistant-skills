import test from "node:test";
import assert from "node:assert/strict";
import * as S from "../lib/sections.js";
import { esc, safeUrl } from "../lib/shared/html.js";
import { money } from "../lib/shared/money.js";
import { selectProducts } from "../lib/features/catalog.js";
import { addItem, setQty, removeItem, subtotal } from "../lib/features/cart.js";
import { buildOrderRequest, deliveryFee } from "../lib/features/checkout.js";
import { toggleFavorite, readFavorites, saveFavorites } from "../lib/features/favorites.js";

const evil = `"><img src=x onerror=alert(1)>`;
const product = { id: "p", name: "Été", price: 100, options: [{ name: "Taille", values: ["S"] }] };

test("échappement et URL dangereuses", () => {
  assert.ok(!esc(evil).includes("<"));
  for (const u of ["javascript:alert(1)", " JaVa\tScript:alert(1)", "data:text/html,<b>"]) assert.equal(safeUrl(u), "");
  assert.equal(safeUrl("img/a.png"), "img/a.png");
});

test("aucune section ne laisse passer du HTML venu des données", () => {
  const p = { id: evil, name: evil, description: evil, price: 1, image: evil, options: [{ name: evil, values: [evil] }] };
  const out = [
    S.headerNav({ name: evil, variant: evil, links: [{ action: evil, label: evil }] }), S.hero({ title: evil, image: evil, video: evil }),
    S.productDetail({ product: p, error: evil }), S.productGrid({ products: [p], title: evil }), S.categorySection({ categories: [evil] }),
    S.faq({ items: [{ q: evil, a: evil }] }), S.editorial({ looks: [{ title: evil, image: evil, productId: evil }] }),
    S.footer({ name: evil, links: [{ url: "javascript:x", label: evil }] }), S.testimonials({ reviews: [{ verified: true, text: evil, author: evil }] }),
    S.promoBanner({ text: evil }), S.mediaCarousel({ items: [{ image: evil }] }),
  ].join("");
  assert.ok(!out.includes("<img src=x"));
  assert.ok(!out.includes("javascript:"));
});

test("sections vides, avis non vérifiés et promotion expirée masqués", () => {
  assert.equal(S.productGrid({ products: [] }), "");
  assert.equal(S.faq({}), "");
  assert.equal(S.testimonials({ reviews: [{ text: "x", verified: false }, { text: "y", verified: "true" }] }), "");
  assert.equal(S.promoBanner({ text: "x", ends_at: "2000-01-01" }), "");
});

test("montants, recherche, favoris", () => {
  assert.equal(money(1234567), "1 234 567 FCFA");
  const list = [{ name: "Été", price: 2 }, { name: "Autre", price: 1 }];
  assert.equal(selectProducts(list, { query: "ete" }).length, 1);
  assert.equal(selectProducts(list, { sort: "price-asc" })[0].name, "Autre");
  assert.deepEqual(toggleFavorite(toggleFavorite([], 1), 1), []);
});

test("panier : option obligatoire, fusion, bornes et retrait", () => {
  assert.throws(() => addItem([], product), /Taille/);
  const first = addItem([], product, { Taille: "S" });
  const merged = addItem(first, product, { Taille: "S" }, 2);
  assert.equal(merged.length, 1);
  assert.equal(merged[0].qty, 3);
  assert.equal(subtotal(merged), 300);
  assert.throws(() => addItem([], product, { Taille: "S" }, 0), /quantité/i);
  assert.throws(() => addItem([], product, { Taille: "S" }, -1), /quantité/i);
  assert.throws(() => addItem([], product, { Taille: "S" }, 1.5), /quantité/i);
  assert.throws(() => addItem([], product, { Taille: "S" }, 100), /quantité/i);
  assert.equal(setQty(merged, merged[0].key, -5)[0].qty, 1);
  assert.equal(removeItem(merged, merged[0].key).length, 0);
});

test("commande : aucun prix envoyé, paiement mobile à vérifier, retrait sans frais", () => {
  const zones = [{ id: "r", pickup: true, fee: 500 }, { id: "d", fee: 500 }];
  const cart = addItem([], product, { Taille: "S" });
  const base = { cart, zones, zoneId: "r", customer: { name: "A", phone: "00000000" }, payment: "mobile-money" };
  assert.equal(buildOrderRequest(base).ok, false);
  const { request } = buildOrderRequest({ ...base, proof: { reference: "X" } });
  assert.ok(!JSON.stringify(request).includes("price"));
  assert.equal(request.paymentStatus, "to-verify");
  assert.equal(buildOrderRequest({ ...base, zoneId: "d", payment: "cod" }).ok, false);
  assert.equal(deliveryFee(zones, "r"), 0);
});

test("favoris : persistance, données invalides et stockage indisponible", () => {
  const values = new Map();
  const storage = { getItem: (key) => values.get(key) ?? null, setItem: (key, value) => values.set(key, value) };
  assert.deepEqual(readFavorites(storage), []);
  const favorites = toggleFavorite([], "p1");
  assert.equal(saveFavorites(favorites, storage), true);
  assert.deepEqual(readFavorites(storage), ["p1"]);
  values.set("boutique:favorites", "{");
  assert.deepEqual(readFavorites(storage), []);
  assert.deepEqual(readFavorites(null), []);
  assert.equal(saveFavorites(["p1"], null), false);
});
