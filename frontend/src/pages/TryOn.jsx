import React, { useState, useRef } from "react";
import { useNavigate } from "react-router-dom";
import { api, BASE_URL } from "../api/client.js";
import { useApp } from "../store.jsx";

export default function TryOn() {
  const { selection } = useApp();
  const [file, setFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState(null);
  const [resultUrl, setResultUrl] = useState(null);
  const [tryonId, setTryonId] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const inputRef = useRef(null);
  const navigate = useNavigate();

  if (!selection.outfit) {
    return (
      <div className="container section">
        <div className="empty-state">
          <h3>Pick an outfit first</h3>
          <p>Choose an outfit before starting a virtual try-on.</p>
          <button className="btn btn-rose" style={{ marginTop: 16 }} onClick={() => navigate("/categories")}>
            Browse categories
          </button>
        </div>
      </div>
    );
  }

  function handleFile(e) {
    const f = e.target.files?.[0];
    if (!f) return;
    setFile(f);
    setPreviewUrl(URL.createObjectURL(f));
    setResultUrl(null);
    setError("");
  }

  async function fetchPrivateImage(url) {
    const token = localStorage.getItem("ai_dress_token");
    const res = await fetch(url, { headers: { Authorization: `Bearer ${token}` } });
    if (!res.ok) throw new Error("Could not load image.");
    const blob = await res.blob();
    return URL.createObjectURL(blob);
  }

  async function runTryOn() {
    if (!file) return;
    setLoading(true);
    setError("");
    try {
      const record = await api.createTryOn(selection.outfit.outfit_id, file);
      setTryonId(record.tryon_id);
      if (record.status === "done") {
        const url = await fetchPrivateImage(api.tryOnImageUrl(record.tryon_id, "result"));
        setResultUrl(url);
      } else {
        setError("The AI try-on couldn't be generated this time. Please try again.");
      }
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  }

  async function removePhotos() {
    if (!tryonId) return;
    await api.deleteTryOn(tryonId);
    setFile(null);
    setPreviewUrl(null);
    setResultUrl(null);
    setTryonId(null);
  }

  return (
    <div className="container section">
      <div className="section-head">
        <h2>AI virtual try-on</h2>
      </div>
      <p style={{ color: "var(--muted)", marginBottom: 28, maxWidth: "60ch" }}>
        Trying on <strong>{selection.outfit.outfit_name}</strong>. Your photo is stored privately and
        you can delete it and the generated result at any time.
      </p>

      {error && <div className="banner-error">{error}</div>}

      {!previewUrl && (
        <div className="upload-drop" onClick={() => inputRef.current?.click()}>
          Click to upload a clear, front-facing photo (JPEG, PNG or WEBP, under 8MB)
          <input ref={inputRef} type="file" accept="image/jpeg,image/png,image/webp" hidden onChange={handleFile} />
        </div>
      )}

      {previewUrl && (
        <div className="tryon-layout" style={{ marginTop: 24 }}>
          <div className="tryon-panel">
            <h3>Original photo</h3>
            <div className="frame"><img src={previewUrl} alt="Your upload" /></div>
          </div>
          <div className="tryon-panel">
            <h3>Selected outfit</h3>
            <div className="frame"><img src={selection.outfit.image} alt={selection.outfit.outfit_name} /></div>
          </div>
          <div className="tryon-panel">
            <h3>AI try-on result</h3>
            <div className="frame">
              {loading && <div className="spinner" />}
              {!loading && resultUrl && <img src={resultUrl} alt="AI try-on result" />}
              {!loading && !resultUrl && "Click generate to preview"}
            </div>
          </div>
        </div>
      )}

      {previewUrl && (
        <div style={{ display: "flex", gap: 14, marginTop: 24, flexWrap: "wrap" }}>
          {!resultUrl && (
            <button className="btn btn-rose" onClick={runTryOn} disabled={loading}>
              {loading ? "Generating…" : "Try outfit"}
            </button>
          )}
          <button
            className="btn btn-outline"
            onClick={() => {
              setFile(null);
              setPreviewUrl(null);
              setResultUrl(null);
            }}
          >
            Change photo
          </button>
          <button className="btn btn-outline" onClick={() => navigate("/categories")}>
            Change dress
          </button>
          <button className="btn btn-outline" onClick={() => navigate(`/outfit/${selection.outfit.outfit_id}/components`)}>
            Change accessories
          </button>
          {resultUrl && (
            <button className="btn btn-outline" onClick={() => navigate("/summary")}>
              View product links
            </button>
          )}
          {tryonId && (
            <button className="btn btn-outline" onClick={removePhotos} style={{ borderColor: "var(--rose-deep)", color: "var(--rose-deep)" }}>
              Delete my photo &amp; result
            </button>
          )}
        </div>
      )}
    </div>
  );
}
