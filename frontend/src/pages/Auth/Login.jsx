import { useState, useContext } from "react";
import { Link, useNavigate, Navigate } from "react-router-dom";

import MainLayout from "../../layouts/MainLayout";
import InputField from "../../components/forms/InputField";
import Button from "../../components/common/Button";

import { AuthContext } from "../../context/AuthContext";
import { loginUser } from "../../services/authService";

function Login() {
  const { isAuthenticated, setIsAuthenticated } =
    useContext(AuthContext);

  const navigate = useNavigate();

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  if (isAuthenticated) {
    return <Navigate to="/" replace />;
  }

  const handleLogin = async () => {
    console.log("Login button clicked");

    try {
      const response = await loginUser({
        email,
        password,
      });

      localStorage.setItem(
        "access_token",
        response.access_token
      );

      localStorage.setItem(
        "refresh_token",
        response.refresh_token
      );

      setIsAuthenticated(true);

      navigate("/");
    } catch (error) {
      console.error(error);
    }
  };

  return (
    <MainLayout>
      <div className="max-w-md mx-auto mt-20 space-y-4">
        <h1 className="text-3xl font-bold text-slate-800">
          Login
        </h1>

        <InputField
          type="email"
          placeholder="Enter email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />

        <InputField
          type="password"
          placeholder="Enter password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <div>
          <Link
            to="/forgot-password"
            className="text-indigo-600"
          >
            Forgot Password?
          </Link>
        </div>

        <Button onClick={handleLogin}>
          Login
        </Button>

        <p className="text-slate-600">
          Don't have an account?{" "}
          <Link
            to="/register"
            className="text-indigo-600"
          >
            Register
          </Link>
        </p>
      </div>
    </MainLayout>
  );
}

export default Login;