import { useState } from "react";
import { Link } from "react-router-dom";
import toast from "react-hot-toast";
import { getError } from "../api";
import { useAuth } from "../context/AuthContext";
import styles from "./AuthPage.module.css";

export default function AuthPage({ mode }) {
  const isRegister = mode === "register";
  const { login, register } = useAuth();

  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();
    try {
      if (isRegister) {
        await register(username, email, password);
      } else {
        await login(username, password);
      }
      // after this the user is saved, so App.jsx redirects to the right page
    } catch (error) {
      toast.error(getError(error));
    }
  }

  return (
    <div className={styles.box}>
      <h2>{isRegister ? "Register" : "Login"}</h2>

      <form onSubmit={handleSubmit}>
        <label>Username</label>
        <input
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          required
          minLength={isRegister ? 3 : 1}
          maxLength={30}
        />

        {isRegister && (
          <>
            <label>Email</label>
            <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
          </>
        )}

        <label>Password</label>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
          minLength={isRegister ? 6 : 1}
        />

        <button type="submit">{isRegister ? "Register" : "Login"}</button>
      </form>

      <p className={styles.switch}>
        {isRegister ? (
          <>Already have an account? <Link to="/login">Login</Link></>
        ) : (
          <>New user? <Link to="/register">Register</Link></>
        )}
      </p>
    </div>
  );
}
