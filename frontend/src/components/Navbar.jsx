import { Link, useNavigate } from "react-router-dom";
import { useContext } from "react";
import { AuthContext } from "../context/AuthContext";

function Navbar() {
  const { isAuthenticated, setIsAuthenticated } =
    useContext(AuthContext);

  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");

    setIsAuthenticated(false);

    navigate("/login");
  };

  return (
    <nav className="border-b border-slate-200 px-8 py-4 flex justify-between items-center">
      <h1 className="text-2xl font-bold text-indigo-600">
        AI-Hire-Go
      </h1>

      <div className="flex gap-6 items-center">
        {!isAuthenticated ? (
          <>
            <Link to="/login">Login</Link>
            <Link to="/register">Register</Link>
          </>
        ) : (
          <>
            <Link to="/">Home</Link>

            <Link to="/profile">
              Candidate Profile
            </Link>

            <Link to="/resume">
              Upload Resume
            </Link>

            <Link to="/interview">
              Interview Prep
            </Link>

            <button
              onClick={handleLogout}
              className="text-red-600"
            >
              Logout
            </button>
          </>
        )}
      </div>
    </nav>
  );
}

export default Navbar;