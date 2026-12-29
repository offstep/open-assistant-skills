export const toggleFavorite = (list, id) => (list.includes(id) ? list.filter((x) => x !== id) : [...list, id]);

export function readFavorites(storage, key = "boutique:favorites") {
  try {
    const value = JSON.parse(storage?.getItem(key) || "[]");
    return Array.isArray(value) ? value : [];
  } catch {
    return [];
  }
}

export function saveFavorites(list, storage, key = "boutique:favorites") {
  try {
    storage?.setItem(key, JSON.stringify(list));
    return true;
  } catch {
    return false;
  }
}
