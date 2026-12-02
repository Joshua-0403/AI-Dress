import React from "react";
import { useApp } from "../store.jsx";

export default function Profile() {
  const { user } = useApp();
  if (!user) return null;

  return (
    <div className="container section">
      <div className="section-head">
        <h2>My profile</h2>
      </div>
      <div className="form-card" style={{ margin: 0 }}>
        <div className="spec-row"><span>Name</span><span>{user.name}</span></div>
        <div className="spec-row"><span>Gender</span><span>{user.gender}</span></div>
        <div className="spec-row"><span>Location</span><span>{user.location}</span></div>
        <div className="spec-row"><span>Address</span><span>{user.address || "—"}</span></div>
        <div className="spec-row"><span>Contact</span><span>{user.contact}</span></div>
      </div>
    </div>
  );
}
