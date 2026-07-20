import { useEffect, useState } from "react";
import MainLayout from "../../layouts/MainLayout";
import {
  getProfile,
  saveProfile,
} from "../../services/profileService";

import BasicInfoCard from "./components/BasicInfoCard";
import ContactInfoCard from "./components/ContactInfoCard";
import EducationCard from "./components/EducationCard";
import SkillsCard from "./components/SkillsCard";
import ProjectsCard from "./components/ProjectsCard";
import ExperienceCard from "./components/ExperienceCard";
import InternshipCard from "./components/InternshipCard";
import CertificationCard from "./components/CertificationCard";
import AchievementCard from "./components/AchievementCard";
import ResumeCard from "./components/ResumeCard";

function Profile() {
  const [profile, setProfile] = useState(null);
  const [editing, setEditing] = useState(false);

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

  const handleSave = async () => {
    try {
      const response = await saveProfile(profile);

      console.log(response);

      setEditing(false);

      fetchProfile();
    } catch (error) {
      console.log(error);
      console.log(error.response?.data);
    }
  };

  if (!profile) {
    return (
      <MainLayout>
        <div className="max-w-6xl mx-auto p-8">
          <h1 className="text-3xl font-bold">
            Loading...
          </h1>
        </div>
      </MainLayout>
    );
  }

  return (
    <MainLayout>
      <div className="max-w-6xl mx-auto p-8 space-y-6">

        <div className="flex justify-between items-center">
          <h1 className="text-3xl font-bold text-slate-800">
            Candidate Profile
          </h1>

          {!editing ? (
            <button
              onClick={() => setEditing(true)}
              className="bg-blue-600 text-white px-5 py-2 rounded-lg"
            >
              Edit Profile
            </button>
          ) : (
            <div className="space-x-3">

              <button
                onClick={handleSave}
                className="bg-green-600 text-white px-5 py-2 rounded-lg"
              >
                Save
              </button>

              <button
                onClick={() => {
                  setEditing(false);
                  fetchProfile();
                }}
                className="bg-gray-500 text-white px-5 py-2 rounded-lg"
              >
                Cancel
              </button>

            </div>
          )}
        </div>

        <BasicInfoCard
          profile={profile}
          setProfile={setProfile}
          editing={editing}
        />

        <ContactInfoCard
          profile={profile}
          setProfile={setProfile}
          editing={editing}
        />

        <EducationCard
          profile={profile}
          setProfile={setProfile}
          editing={editing}
        />

        <SkillsCard
          profile={profile}
          setProfile={setProfile}
          editing={editing}
        />

        <ProjectsCard
          profile={profile}
          setProfile={setProfile}
          editing={editing}
        />

        <ExperienceCard
          profile={profile}
          setProfile={setProfile}
          editing={editing}
        />

        <InternshipCard
          profile={profile}
          setProfile={setProfile}
          editing={editing}
        />

        <CertificationCard
          profile={profile}
          setProfile={setProfile}
          editing={editing}
        />

        <AchievementCard
          profile={profile}
          setProfile={setProfile}
          editing={editing}
        />

        <ResumeCard
          profile={profile}
          editing={editing}
        />

      </div>
    </MainLayout>
  );
}

export default Profile;