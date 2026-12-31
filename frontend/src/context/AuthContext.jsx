import { createContext, useContext, useState } from "react";
import api from "../api";

const AuthContext = createContext();

export function useAuth() {
  return useContext(AuthContext);
}

export function AuthProvider({ children }) {
  // read the saved user from localStorage, so the user stays logged in after a refresh
  const [user, setUser] = useState(() => JSON.parse(localStorage.getItem("user")));

  function saveLogin(data) {
    localStorage.setItem("token", data.access_token);
    localStorage.setItem("user", JSON.stringify(data.user));
    setUser(data.user);
  }

  async function login(username, password) {
    const res = await api.post("/auth/login", { username, password });
    saveLogin(res.data);
  }

  async function register(username, email, password) {
    const res = await api.post("/auth/register", { username, email, password });
    saveLogin(res.data);
  }

  function logout() {
    localStorage.clear();
    setUser(null);
  }

  return (
    <AuthContext.Provider value={{ user, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  );
}
