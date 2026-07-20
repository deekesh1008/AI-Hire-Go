import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

import MainLayout from "../../layouts/MainLayout";
import InputField from "../../components/forms/InputField";
import Button from "../../components/common/Button";

import { registerUser } from "../../services/authService";

function Register() {
  const navigate = useNavigate();

  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const handleRegister = async () => {
    try {
      const response = await registerUser({
        full_name: fullName,
        email,
        password,
      });

      console.log(response);

      navigate("/login");
    } catch (error) {
      console.log(error);
    }
  };

  return (
    <MainLayout>
      <div className="max-w-md mx-auto mt-20 space-y-4">
        <h1 className="text-3xl font-bold text-slate-800">
          Register
        </h1>

        <InputField
          type="text"
          placeholder="Full Name"
          value={fullName}
          onChange={(e) => setFullName(e.target.value)}
        />

        <InputField
          type="email"
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />

        <InputField
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <Button onClick={handleRegister}>
        Register
        </Button>

        <p className="text-slate-600">
          Already have an account?{" "}
          <Link to="/login" className="text-indigo-600">
            Login
          </Link>
        </p>
      </div>
    </MainLayout>
  );
}

export default Register;