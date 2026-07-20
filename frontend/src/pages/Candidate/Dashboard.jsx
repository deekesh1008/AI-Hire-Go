import { useEffect, useState } from "react";
import MainLayout from "../../layouts/MainLayout";
import { getProfile } from "../../services/profileService";

function Dashboard() {
  const [profile, setProfile] = useState(null);

  useEffect(() => {
    fetchProfile();
  }, []);

  const fetchProfile = async () => {
    try {
      const data = await getProfile();
      setProfile(data);
    } catch (error) {
      console.log(error);
    }
  };

  return (
    <MainLayout>
      <div className="max-w-7xl mx-auto p-8">
        <h1 className="text-4xl font-bold text-slate-800">
          Candidate Dashboard
        </h1>

        <p className="mt-2 text-slate-500">
          Welcome, {profile?.name || "User"}
        </p>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mt-10">

          <div className="border rounded-xl p-6 shadow-sm">
            <h2 className="text-lg font-semibold">
              Employability Score
            </h2>

            <p className="text-4xl font-bold mt-4">
              --
            </p>
          </div>

          <div className="border rounded-xl p-6 shadow-sm">
            <h2 className="text-lg font-semibold">
              Resume
            </h2>

            <p className="mt-4">
              --
            </p>
          </div>

          <div className="border rounded-xl p-6 shadow-sm">
            <h2 className="text-lg font-semibold">
              Applications
            </h2>

            <p className="text-4xl font-bold mt-4">
              0
            </p>
          </div>

          <div className="border rounded-xl p-6 shadow-sm">
            <h2 className="text-lg font-semibold">
              Recommended Jobs
            </h2>

            <p className="text-4xl font-bold mt-4">
              0
            </p>
          </div>

        </div>
      </div>
    </MainLayout>
  );
}

export default Dashboard;