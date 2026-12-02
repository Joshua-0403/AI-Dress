import React from "react";
import { NavLink, useNavigate } from "react-router-dom";
import { useApp } from "../store.jsx";

export default function Navbar() {
  const { isAuthenticated, user, logout } = useApp();
  const navigate = useNavigate();

  return (
    <header className="navbar">
      <div className="container navbar-inner">
        <NavLink to="/" className="brand" style={{ textDecoration: "none" }}>
          AI <span>Dress</span>
        </NavLink>
        <nav className="nav-links">
          <NavLink to="/">Home</NavLink>
          <NavLink to="/categories">Categories</NavLink>
          {isAuthenticated && (
            <>
              <NavLink to="/tryon">AI Try-On</NavLink>
              <NavLink to="/profile">My Profile</NavLink>
            </>
          )}
        </nav>
        <div>
          {isAuthenticated ? (
            <button
              className="btn btn-outline"
              onClick={() => {
                logout();
                navigate("/");
              }}
            >
              Log out ({user?.name?.split(" ")[0]})
            </button>
          ) : (
            <button className="btn btn-rose" onClick={() => navigate("/register")}>
              Get Started
            </button>
          )}
        </div>
      </div>
    </header>
  );
}
