import React, { useEffect, useState } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { api } from "../api/client.js";
import { useApp } from "../store.jsx";

export default function Outfits() {
  const [searchParams] = useSearchParams();
  const categoryId = searchParams.get("category_id");
  const { selection, chooseOutfit } = useApp();
  const [outfits, setOutfits] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [filters, setFilters] = useState({ min_price: "", max_price: "", style: "", size: "" });
  const navigate = useNavigate();

  function load() {
    setLoading(true);
    api
      .outfits({ category_id: categoryId, ...filters })
      .then(setOutfits)
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }

  useEffect(load, [categoryId]); // eslint-disable-line react-hooks/exhaustive-deps

  function select(outfit) {
    chooseOutfit(outfit);
    navigate(`/outfit/${outfit.outfit_id}/components`);
  }

  return (
    <div className="container section">
      <div className="section-head">
        <h2>{selection.category?.category_name || "Outfits"}</h2>
      </div>

      <div className="filters-bar">
        <div className="field">
          <label>Min price</label>
          <input type="number" value={filters.min_price} onChange={(e) => setFilters((f) => ({ ...f, min_price: e.target.value }))} />
        </div>
        <div className="field">
          <label>Max price</label>
          <input type="number" value={filters.max_price} onChange={(e) => setFilters((f) => ({ ...f, max_price: e.target.value }))} />
        </div>
        <div className="field">
          <label>Style</label>
          <input placeholder="e.g. Formal" value={filters.style} onChange={(e) => setFilters((f) => ({ ...f, style: e.target.value }))} />
        </div>
        <div className="field">
          <label>Size</label>
          <input placeholder="e.g. M" value={filters.size} onChange={(e) => setFilters((f) => ({ ...f, size: e.target.value }))} />
        </div>
        <div className="field" style={{ display: "flex", alignItems: "flex-end" }}>
          <button className="btn btn-outline btn-block" onClick={load}>Apply filters</button>
        </div>
      </div>

      {error && <div className="banner-error">{error}</div>}
      {loading && <div className="spinner" />}

      {!loading && outfits.length === 0 && (
        <div className="empty-state">
          <h3>No outfits match yet</h3>
          <p>Try clearing a filter, or seed more demo outfits in the backend.</p>
        </div>
      )}

      <div className="grid">
        {outfits.map((o) => (
          <div className="card" key={o.outfit_id}>
            <div className="card-img">
              <img src={o.image} alt={o.outfit_name} />
            </div>
            <div className="card-body">
              <div className="card-title">{o.outfit_name}</div>
              <div className="card-desc">{o.description}</div>
              <div className="card-meta">
                <span className="card-price">${o.price.toFixed(0)}</span>
                <span>{o.sizes}</span>
              </div>
              <div className="card-actions">
                <button className="btn btn-outline" onClick={() => select(o)}>View outfit</button>
                <button className="btn btn-rose" onClick={() => select(o)}>Try with my photo</button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
