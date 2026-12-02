import React, { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { api } from "../api/client.js";
import { useApp } from "../store.jsx";

export default function OutfitComponents() {
  const { outfitId } = useParams();
  const { selection, chooseOutfit, toggleProduct } = useApp();
  const [outfit, setOutfit] = useState(selection.outfit);
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  useEffect(() => {
    setLoading(true);
    Promise.all([
      outfit && outfit.outfit_id === Number(outfitId) ? outfit : api.outfit(outfitId),
      api.products(outfitId),
    ])
      .then(([o, p]) => {
        setOutfit(o);
        chooseOutfit(o);
        setProducts(p);
      })
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [outfitId]);

  const isSelected = (p) => selection.selectedProducts[p.product_type]?.product_id === p.product_id;

  return (
    <div className="container section">
      <div className="section-head">
        <h2>{outfit?.outfit_name || "Outfit components"}</h2>
      </div>

      {error && <div className="banner-error">{error}</div>}
      {loading && <div className="spinner" />}

      {!loading && products.length === 0 && (
        <div className="empty-state">
          <h3>No components listed for this outfit yet</h3>
          <p>Add products in the database for this outfit_id.</p>
        </div>
      )}

      <div className="grid">
        {products.map((p) => (
          <div className="card" key={p.product_id}>
            <div className="card-img">
              <img src={p.image} alt={p.product_name} />
            </div>
            <div className="card-body">
              <div className="card-title">{p.product_name}</div>
              <div className="card-desc">
                {p.product_type} · {p.brand} · ★ {p.rating}
              </div>
              <div className="card-meta">
                <span className="card-price">${p.price.toFixed(0)}</span>
                <span>{p.size} / {p.color}</span>
              </div>
              <div className="card-actions">
                <button className="btn btn-outline" onClick={() => navigate(`/product/${p.product_id}`)}>
                  View product
                </button>
                <button
                  className={isSelected(p) ? "btn btn-rose" : "btn btn-outline"}
                  onClick={() => toggleProduct(p)}
                >
                  {isSelected(p) ? "Selected" : "Select"}
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>

      {products.length > 0 && (
        <div style={{ marginTop: 32, display: "flex", gap: 14, justifyContent: "flex-end" }}>
          <button className="btn btn-outline" onClick={() => navigate(`/tryon`)}>
            Upload photo &amp; try on
          </button>
          <button className="btn btn-rose" onClick={() => navigate(`/summary`)}>
            View complete look
          </button>
        </div>
      )}
    </div>
  );
}
