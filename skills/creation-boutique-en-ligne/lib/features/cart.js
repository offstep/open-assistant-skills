import { missingOptions } from "./variants.js";

const keyOf = (id, choices) => JSON.stringify([id, Object.entries(choices).sort()]);

function quantity(value) {
  if (!Number.isSafeInteger(value) || value < 1 || value > 99) {
    throw new RangeError("La quantité doit être un entier compris entre 1 et 99.");
  }
  return value;
}

export function addItem(cart, product, choices = {}, qty = 1) {
  if (!Array.isArray(cart)) throw new TypeError("Panier invalide.");
  if (!product || product.id == null || !Number.isFinite(product.price) || product.price < 0) {
    throw new TypeError("Produit invalide.");
  }
  qty = quantity(qty);
  const missing = missingOptions(product, choices);
  if (missing.length) throw new Error(`Choisis : ${missing.join(", ")}`);
  const key = keyOf(product.id, choices);
  const existing = cart.find((line) => line.key === key);
  if (existing) return cart.map((line) => line.key === key
    ? { ...line, qty: quantity(Math.min(99, line.qty + qty)) }
    : line);
  return [...cart, { key, id: product.id, name: product.name, price: product.price, choices: { ...choices }, qty }];
}
export const setQty = (cart, key, qty) => cart.map((line) => (
  line.key === key ? { ...line, qty: Math.max(1, Math.min(99, Math.trunc(Number(qty)) || 1)) } : line
));
export const removeItem = (cart, key) => cart.filter((line) => line.key !== key);
export const subtotal = (cart) => cart.reduce((sum, line) => sum + line.price * line.qty, 0);
