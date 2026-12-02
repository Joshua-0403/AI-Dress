import React, { createContext, useContext, useState, useCallback } from "react";
import { api } from "./api/client.js";

const AppContext = createContext(null);

export function AppProvider({ children }) {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(() => localStorage.getItem("ai_dress_token"));
  const [selection, setSelection] = useState({
    category: null,
    outfit: null,
    selectedProducts: {}, // product_type -> product
  });

  const login = useCallback((tokenResponse) => {
    localStorage.setItem("ai_dress_token", tokenResponse.access_token);
    setToken(tokenResponse.access_token);
    setUser(tokenResponse.user);
  }, []);

  const logout = useCallback(() => {
    localStorage.removeItem("ai_dress_token");
    setToken(null);
    setUser(null);
    setSelection({ category: null, outfit: null, selectedProducts: {} });
  }, []);

  const restoreSession = useCallback(async () => {
    if (!token || user) return;
    try {
      const me = await api.me();
      setUser(me);
    } catch {
      logout();
    }
  }, [token, user, logout]);

  const chooseCategory = useCallback((category) => {
    setSelection((s) => ({ ...s, category, outfit: null, selectedProducts: {} }));
  }, []);

  const chooseOutfit = useCallback((outfit) => {
    setSelection((s) => ({ ...s, outfit, selectedProducts: {} }));
  }, []);

  const toggleProduct = useCallback((product) => {
    setSelection((s) => {
      const next = { ...s.selectedProducts };
      if (next[product.product_type]?.product_id === product.product_id) {
        delete next[product.product_type];
      } else {
        next[product.product_type] = product;
      }
      return { ...s, selectedProducts: next };
    });
  }, []);

  const value = {
    user,
    token,
    isAuthenticated: Boolean(token && user),
    login,
    logout,
    restoreSession,
    selection,
    chooseCategory,
    chooseOutfit,
    toggleProduct,
  };

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
}

export function useApp() {
  const ctx = useContext(AppContext);
  if (!ctx) throw new Error("useApp must be used within AppProvider");
  return ctx;
}
