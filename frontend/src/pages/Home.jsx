import React from "react";
import { useNavigate } from "react-router-dom";
import { useApp } from "../store.jsx";

export default function Home() {
  const navigate = useNavigate();
  const { isAuthenticated } = useApp();

  return (
    <>
      <section className="hero">
        <div className="container hero-grid">
          <div>
            <h1>Choose your style. Try it with AI. Shop your look.</h1>
            <p className="lead">
              AI Dress pairs a stylist's eye with a virtual fitting room —
              browse curated outfits for any occasion, see the full look on
              your own photo, and buy every piece from the brand that makes it.
            </p>
            <div className="hero-actions">
              <button
                className="btn btn-rose"
                onClick={() => navigate(isAuthenticated ? "/categories" : "/register")}
              >
                {isAuthenticated ? "Browse categories" : "Start styling"}
              </button>
              <button className="btn btn-outline" onClick={() => navigate("/categories")}>
                Explore looks
              </button>
            </div>
          </div>
          <div className="hero-image">
            <img
              src="https://images.unsplash.com/photo-1490114538077-0a7f8cb49891?w=900"
              alt="Editorial fashion look"
            />
          </div>
        </div>
      </section>

      <section className="section container">
        <div className="section-head">
          <h2>How it works</h2>
        </div>
        <div className="grid">
          {[
            ["1. Tell us about you", "Register with your gender, location and the occasion you're dressing for."],
            ["2. Browse full looks", "See complete outfit combinations, not just single items — filtered by price, size and style."],
            ["3. Try it on with AI", "Upload a photo and preview the outfit on yourself before you buy anything."],
            ["4. Shop the pieces", "Every item links straight to the retailer that sells it."],
          ].map(([title, desc]) => (
            <div className="card" key={title}>
              <div className="card-body">
                <div className="card-title">{title}</div>
                <div className="card-desc">{desc}</div>
              </div>
            </div>
          ))}
        </div>
      </section>

      <footer className="footer">
        <div className="container">AI Dress – AI Powered Fashion &amp; Virtual Try-On</div>
      </footer>
    </>
  );
}
