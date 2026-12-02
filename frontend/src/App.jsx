import React, { useEffect } from "react";
import { Routes, Route, Navigate } from "react-router-dom";
import Navbar from "./components/Navbar.jsx";
import Home from "./pages/Home.jsx";
import Registration from "./pages/Registration.jsx";
import Categories from "./pages/Categories.jsx";
import Outfits from "./pages/Outfits.jsx";
import OutfitComponents from "./pages/OutfitComponents.jsx";
import ProductDetails from "./pages/ProductDetails.jsx";
import TryOn from "./pages/TryOn.jsx";
import Summary from "./pages/Summary.jsx";
import Profile from "./pages/Profile.jsx";
import { useApp } from "./store.jsx";

function RequireAuth({ children }) {
  const { isAuthenticated, token } = useApp();
  if (!token) return <Navigate to="/register" replace />;
  if (!isAuthenticated) return null; // session still restoring
  return children;
}

export default function App() {
  const { restoreSession } = useApp();

  useEffect(() => {
    restoreSession();
  }, [restoreSession]);

  return (
    <>
      <Navbar />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/register" element={<Registration />} />
        <Route path="/categories" element={<Categories />} />
        <Route path="/outfits" element={<Outfits />} />
        <Route path="/outfit/:outfitId/components" element={<OutfitComponents />} />
        <Route path="/product/:productId" element={<ProductDetails />} />
        <Route
          path="/tryon"
          element={
            <RequireAuth>
              <TryOn />
            </RequireAuth>
          }
        />
        <Route path="/summary" element={<Summary />} />
        <Route
          path="/profile"
          element={
            <RequireAuth>
              <Profile />
            </RequireAuth>
          }
        />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </>
  );
}
