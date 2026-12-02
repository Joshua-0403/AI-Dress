import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../api/client.js";
import { useApp } from "../store.jsx";

export default function Categories() {
  const { user, chooseCategory } = useApp();
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  useEffect(() => {
    const gender = user?.gender || undefined;
    api
      .categories(gender)
      .then(setCategories)
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, [user]);

  function select(category) {
    chooseCategory(category);
    navigate(`/outfits?category_id=${category.category_id}`);
  }

  return (
    <div className="container section">
      <div className="section-head">
        <h2>Choose an occasion</h2>
      </div>

      {error && <div className="banner-error">{error}</div>}
      {loading && <div className="spinner" />}

      {!loading && categories.length === 0 && (
        <div className="empty-state">
          <h3>No categories yet</h3>
          <p>Seed the database with `python seed_data.py` in the backend folder.</p>
        </div>
      )}

      <div className="grid">
        {categories.map((c) => (
          <div className="card" key={c.category_id} onClick={() => select(c)} style={{ cursor: "pointer" }}>
            <div className="card-img">
              <img src={c.image} alt={c.category_name} />
            </div>
            <div className="card-body">
              <div className="card-title">{c.category_name}</div>
              <div className="card-desc">{c.description}</div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
