import { Navigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

// Only shows the page if the user is logged in with the right role.
// This is just for the UI. The real security check happens in the backend.
export default function ProtectedRoute({ role, children }) {
  const { user } = useAuth();

  if (!user) return <Navigate to="/login" />;
  if (user.role !== role) return <Navigate to="/" />;
  return children;
}
