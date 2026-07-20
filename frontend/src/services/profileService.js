import api from "./api";

export const getProfile = async () => {
  const response = await api.get("/profile");
  return response.data;
};

export const saveProfile = async (profile) => {

  const payload = {
    full_name: profile.user?.name || "",
    email: profile.user?.email || "",

    phone: profile.contact_info?.phone || "",
    linkedin: profile.contact_info?.linkedin || "",
    github: profile.contact_info?.github || "",
    portfolio: profile.contact_info?.portfolio || "",

    college: profile.profile?.college || "",
    branch: profile.profile?.branch || "",
    graduation_year: Number(profile.profile?.graduation_year) || 0,
    cgpa: Number(profile.profile?.cgpa) || 0,

    skills: profile.skills || [],
    projects: profile.projects || [],
    experiences: profile.experiences || [],
    internships: profile.internships || [],
    certifications: profile.certifications || [],
    achievements: profile.achievements || [],
  };

  const response = await api.post(
    "/profile",
    payload
  );

  return response.data;
};