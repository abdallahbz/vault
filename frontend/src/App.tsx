// Sidebar, Topbar, Table StarRating, StatusBadge
import { Routes, Route } from "react-router-dom";
import SideBar from "./components/SideBar";
import BoooksPage from "./pages/BooksPage";

export default function App() {
  return (
    <>
      <SideBar />
      <main>
        <Routes>
          <Route path="/" element={<h2>Home</h2>} />
          <Route path="/books" element={<BoooksPage />} />
          <Route path="/movies" element={<h2>Movies</h2>} />
          <Route path="/tv-shows" element={<h2>TV Shows</h2>} />
          <Route path="/music" element={<h2>Music</h2>} />
          <Route path="/games" element={<h2>Games</h2>} />
        </Routes>
      </main>
    </>
  );
}
