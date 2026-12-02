import React, { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { api } from "../api/client.js";

export default function ProductDetails() {
  const { productId } = useParams();
  const [product, setProduct] = useState(null);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  useEffect(() => {
    api.product(productId).then(setProduct).catch((e) => setError(e.message));
  }, [productId]);

  if (error) return <div className="container section"><div className="banner-error">{error}</div></div>;
  if (!product) return <div className="container section"><div className="spinner" /></div>;

  return (
    <div className="container section">
      <button className="btn btn-outline" style={{ marginBottom: 24 }} onClick={() => navigate(-1)}>
        ← Back
      </button>
      <div className="product-detail">
        <div className="card-img">
          <img src={product.image} alt={product.product_name} />
        </div>
        <div>
          <h2>{product.product_name}</h2>
          <p style={{ color: "var(--muted)" }}>{product.brand}</p>
          <p style={{ fontFamily: "var(--font-display)", fontSize: "1.6rem", color: "var(--rose-deep)" }}>
            ${product.price.toFixed(0)}
          </p>
          <p>{product.description}</p>

          <div style={{ margin: "20px 0" }}>
            <div className="spec-row"><span>Type</span><span>{product.product_type}</span></div>
            <div className="spec-row"><span>Size</span><span>{product.size}</span></div>
            <div className="spec-row"><span>Color</span><span>{product.color}</span></div>
            <div className="spec-row"><span>Rating</span><span>★ {product.rating}</span></div>
          </div>

          <a
            className="btn btn-rose btn-block"
            href={product.shopping_url}
            target="_blank"
            rel="noopener noreferrer"
          >
            Shop now
          </a>
        </div>
      </div>
    </div>
  );
}
