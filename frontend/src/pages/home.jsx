import { Link } from "react-router-dom";
import MainLayout from "../layouts/MainLayout";

function Home() {
  return (
    <MainLayout>
      <div className="max-w-7xl mx-auto p-8">
        <h1 className="text-4xl font-bold text-slate-800">
          Welcome to AI-Hire-Go
        </h1>

        <p className="mt-2 text-slate-500">
          Choose an option to continue.
        </p>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-10">
          <Link
            to="/profile"
            className="border rounded-xl p-6 shadow-sm hover:shadow-md transition"
          >
            <h2 className="text-2xl font-semibold">
              Candidate Profile
            </h2>

            <p className="mt-3 text-slate-500">
              View and update your profile information.
            </p>
          </Link>

          <Link
            to="/resume"
            className="border rounded-xl p-6 shadow-sm hover:shadow-md transition"
          >
            <h2 className="text-2xl font-semibold">
              Upload Resume
            </h2>

            <p className="mt-3 text-slate-500">
              Upload your resume for AI-powered analysis.
            </p>
          </Link>

          <Link
            to="/interview"
            className="border rounded-xl p-6 shadow-sm hover:shadow-md transition"
          >
            <h2 className="text-2xl font-semibold">
              Interview Prep
            </h2>

            <p className="mt-3 text-slate-500">
              Practice interviews and prepare for placements.
            </p>
          </Link>
        </div>
      </div>
    </MainLayout>
  );
}

export default Home;