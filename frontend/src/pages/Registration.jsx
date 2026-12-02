import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../api/client.js";
import { useApp } from "../store.jsx";

const EMPTY = { name: "", gender: "male", location: "", address: "", contact: "", password: "" };

export default function Registration() {
  const [form, setForm] = useState(EMPTY);
  const [mode, setMode] = useState("register"); // register | login
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const { login } = useApp();
  const navigate = useNavigate();

  const set = (key) => (e) => setForm((f) => ({ ...f, [key]: e.target.value }));

  async function handleSubmit(e) {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      const result =
        mode === "register"
          ? await api.register(form)
          : await api.login({ contact: form.contact, password: form.password });
      login(result);
      navigate("/categories");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="container">
      <div className="form-card">
        <h2>{mode === "register" ? "Create your account" : "Welcome back"}</h2>
        <p style={{ color: "var(--muted)", marginBottom: 24, fontSize: "0.9rem" }}>
          {mode === "register"
            ? "Tell us a little about yourself so we can recommend the right looks."
            : "Log in to continue where you left off."}
        </p>

        {error && <div className="banner-error">{error}</div>}

        <form onSubmit={handleSubmit}>
          {mode === "register" && (
            <>
              <div className="field">
                <label>Full name</label>
                <input required value={form.name} onChange={set("name")} placeholder="Jordan Lee" />
              </div>

              <div className="field">
                <label>Gender</label>
                <div className="radio-row">
                  {["male", "female"].map((g) => (
                    <div
                      key={g}
                      className={`radio-chip ${form.gender === g ? "selected" : ""}`}
                      onClick={() => setForm((f) => ({ ...f, gender: g }))}
                    >
                      {g === "male" ? "Male" : "Female"}
                    </div>
                  ))}
                </div>
              </div>

              <div className="field">
                <label>Location / place</label>
                <input required value={form.location} onChange={set("location")} placeholder="Salem, Tamil Nadu" />
              </div>

              <div className="field">
                <label>Address (optional)</label>
                <input value={form.address} onChange={set("address")} placeholder="Street, city" />
              </div>
            </>
          )}

          <div className="field">
            <label>Mobile number or email</label>
            <input required value={form.contact} onChange={set("contact")} placeholder="you@example.com" />
          </div>

          <div className="field">
            <label>Password</label>
            <input required type="password" value={form.password} onChange={set("password")} minLength={6} />
          </div>

          <button className="btn btn-rose btn-block" type="submit" disabled={loading}>
            {loading ? "Please wait…" : mode === "register" ? "Continue" : "Log in"}
          </button>
        </form>

        <p style={{ marginTop: 18, fontSize: "0.88rem", textAlign: "center", color: "var(--muted)" }}>
          {mode === "register" ? "Already have an account?" : "New here?"}{" "}
          <a
            href="#"
            style={{ color: "var(--rose-deep)" }}
            onClick={(e) => {
              e.preventDefault();
              setMode(mode === "register" ? "login" : "register");
              setError("");
            }}
          >
            {mode === "register" ? "Log in" : "Create one"}
          </a>
        </p>
      </div>
    </div>
  );
}
