import { NavLink } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import styles from "./Navbar.module.css";

const adminLinks = [
  ["/admin/lots", "Lots"],
  ["/admin/users", "Users"],
  ["/admin/records", "Records"],
  ["/admin/analytics", "Summary"],
];

const userLinks = [
  ["/book", "Book"],
  ["/active", "My Parking"],
  ["/history", "History"],
  ["/summary", "Summary"],
];

export default function Navbar() {
  const { user, logout } = useAuth();
  const links = user.role === "admin" ? adminLinks : userLinks;

  return (
    <nav className={styles.navbar}>
      <span className={styles.logo}>ParkEasy</span>

      <div className={styles.links}>
        {links.map(([path, label]) => (
          <NavLink
            key={path}
            to={path}
            className={({ isActive }) => (isActive ? styles.active : styles.link)}
          >
            {label}
          </NavLink>
        ))}
      </div>

      <span>{user.username}</span>
      <button className="gray" onClick={logout}>
        Logout
      </button>
    </nav>
  );
}
