import { Navigate, Route, Routes } from "react-router-dom";
import { useAuth } from "./context/AuthContext";
import Navbar from "./components/Navbar";

// where to send a user after login
function homePath(user) {
  if (!user) return "/login";
  return user.role === "admin" ? "/admin/lots" : "/book";
}

export default function App() {
  const { user } = useAuth();

  return <>{user && <Navbar />}</>;
}
