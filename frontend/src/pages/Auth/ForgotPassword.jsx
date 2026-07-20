import { Link } from "react-router-dom";
import MainLayout from "../../layouts/MainLayout";
import InputField from "../../components/forms/InputField";
import Button from "../../components/common/Button";

function ForgotPassword() {
  return (
    <MainLayout>
      <div className="max-w-md mx-auto mt-20 space-y-4">
        <h1 className="text-3xl font-bold text-slate-800">
          Forgot Password
        </h1>

        <InputField
          type="email"
          placeholder="Enter email"
        />

        <Button>
          Send OTP
        </Button>

        <p className="text-slate-600">
          Remember your password?{" "}
          <Link
            to="/login"
            className="text-indigo-600"
          >
            Login
          </Link>
        </p>
      </div>
    </MainLayout>
  );
}

export default ForgotPassword;