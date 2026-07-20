import { Link } from "react-router-dom";
import MainLayout from "../../layouts/MainLayout";
import InputField from "../../components/forms/InputField";
import Button from "../../components/common/Button";

function ResetPassword() {
  return (
    <MainLayout>
      <div className="max-w-md mx-auto mt-20 space-y-4">
        <h1 className="text-3xl font-bold text-slate-800">
          Reset Password
        </h1>

        <InputField
          type="text"
          placeholder="Enter OTP"
        />

        <InputField
          type="password"
          placeholder="New Password"
        />

        <Button>
          Reset Password
        </Button>

        <p className="text-slate-600">
          Back to{" "}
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

export default ResetPassword;