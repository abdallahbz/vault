import styles from "./SideBar.module.css";
import { useState, type ComponentType } from "react";
import {
  Book,
  Clapperboard,
  Gamepad2,
  Globe,
  Tv,
  ChevronLeft,
} from "lucide-react";
import { NavLink } from "react-router-dom";

interface NavItem {
  label: string;
  href: string;
  icon: ComponentType;
}

const NAV_ITEMS: NavItem[] = [
  { label: "Books", href: "/books", icon: Book },
  { label: "Movies", href: "/movies", icon: Clapperboard },
  { label: "TV Shows", href: "/tv-shows", icon: Tv },
  { label: "Websites", href: "/Websites", icon: Globe },
  { label: "Games", href: "/games", icon: Gamepad2 },
];

export default function SideBar() {
  const [isMinimized, setIsMinimized] = useState<boolean>(false);
  return (
    <aside
      className={styles.sidebar + (isMinimized ? " " + styles.minimized : "")}
    >
      <div className={styles.title}>
        <h1>Vault</h1>
        <ChevronLeft onClick={() => setIsMinimized(!isMinimized)} />
      </div>
      <nav>
        <ul>
          {NAV_ITEMS.map(({ label, href, icon: Icon }) => (
            <li key={label}>
              <NavLink
                to={href}
                className={({ isActive, isPending }) =>
                  isPending ? styles.pending : isActive ? styles.active : ""
                }
              >
                <Icon />
                <p>{label}</p>
              </NavLink>
            </li>
          ))}
        </ul>
      </nav>
    </aside>
  );
}
