import React from "react";
import { useNavigate } from "react-router-dom";
import { useApp } from "../store.jsx";

export default function Summary() {
  const { selection } = useApp();
  const navigate = useNavigate();
  const items = Object.values(selection.selectedProducts);
  const total = (selection.outfit?.price || 0) + items.reduce((sum, p) => sum + p.price, 0);

  if (!selection.outfit) {
    return (
      <div className="container section">
        <div className="empty-state">
          <h3>Nothing to summarize yet</h3>
          <p>Pick an outfit and a few accessories first.</p>
          <button className="btn btn-rose" style={{ marginTop: 16 }} onClick={() => navigate("/categories")}>
            Browse categories
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="container section">
      <div className="section-head">
        <h2>Your complete look</h2>
      </div>

      <div className="grid">
        <div className="card">
          <div className="card-img"><img src={selection.outfit.image} alt={selection.outfit.outfit_name} /></div>
          <div className="card-body">
            <div className="card-title">{selection.outfit.outfit_name}</div>
            <div className="card-meta"><span className="card-price">${selection.outfit.price.toFixed(0)}</span></div>
          </div>
        </div>

        {items.map((p) => (
          <div className="card" key={p.product_id}>
            <div className="card-img"><img src={p.image} alt={p.product_name} /></div>
            <div className="card-body">
              <div className="card-title">{p.product_name}</div>
              <div className="card-desc">{p.product_type}</div>
              <div className="card-meta"><span className="card-price">${p.price.toFixed(0)}</span></div>
              <div className="card-actions">
                <a className="btn btn-outline" href={p.shopping_url} target="_blank" rel="noopener noreferrer">
                  Shop now
                </a>
              </div>
            </div>
          </div>
        ))}
      </div>

      {items.length === 0 && (
        <p style={{ color: "var(--muted)", marginTop: 16 }}>
          No accessories selected yet — head back to add a few.
        </p>
      )}

      <div className="summary-total">
        <span>Total estimated price</span>
        <span>${total.toFixed(0)}</span>
      </div>

      <div style={{ display: "flex", gap: 14, marginTop: 28, flexWrap: "wrap" }}>
        <button className="btn btn-rose" onClick={() => window.open(selection.outfit && items[0]?.shopping_url, "_blank")}>
          Shop all items
        </button>
        <button className="btn btn-outline" onClick={() => navigate(`/outfit/${selection.outfit.outfit_id}/components`)}>
          View individual products
        </button>
        <button className="btn btn-outline" onClick={() => navigate("/categories")}>
          Try another outfit
        </button>
        <button className="btn btn-outline" onClick={() => navigate("/")}>
          Start again
        </button>
      </div>
    </div>
  );
}
