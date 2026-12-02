const BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

function authHeaders() {
  const token = localStorage.getItem("ai_dress_token");
  return token ? { Authorization: `Bearer ${token}` } : {};
}

async function handle(res) {
  if (!res.ok) {
    let detail = "Something went wrong. Please try again.";
    try {
      const body = await res.json();
      detail = body.detail || detail;
    } catch {
      /* ignore parse errors */
    }
    throw new Error(detail);
  }
  return res.json();
}

export const api = {
  register(payload) {
    return fetch(`${BASE_URL}/api/users/register`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }).then(handle);
  },

  login(payload) {
    return fetch(`${BASE_URL}/api/users/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }).then(handle);
  },

  me() {
    return fetch(`${BASE_URL}/api/users/me`, { headers: authHeaders() }).then(handle);
  },

  categories(gender) {
    const qs = gender ? `?gender=${gender}` : "";
    return fetch(`${BASE_URL}/api/categories${qs}`).then(handle);
  },

  outfits(params = {}) {
    const qs = new URLSearchParams(
      Object.entries(params).filter(([, v]) => v !== undefined && v !== "")
    ).toString();
    return fetch(`${BASE_URL}/api/outfits${qs ? `?${qs}` : ""}`).then(handle);
  },

  outfit(id) {
    return fetch(`${BASE_URL}/api/outfits/${id}`).then(handle);
  },

  products(outfitId) {
    return fetch(`${BASE_URL}/api/products?outfit_id=${outfitId}`).then(handle);
  },

  product(id) {
    return fetch(`${BASE_URL}/api/products/${id}`).then(handle);
  },

  createTryOn(outfitId, file) {
    const form = new FormData();
    form.append("photo", file);
    return fetch(`${BASE_URL}/api/tryon?outfit_id=${outfitId}`, {
      method: "POST",
      headers: authHeaders(),
      body: form,
    }).then(handle);
  },

  tryOnImageUrl(tryonId, which) {
    return `${BASE_URL}/api/tryon/${tryonId}/image/${which}`;
  },

  deleteTryOn(tryonId) {
    return fetch(`${BASE_URL}/api/tryon/${tryonId}`, {
      method: "DELETE",
      headers: authHeaders(),
    }).then(handle);
  },
};

export { BASE_URL };
