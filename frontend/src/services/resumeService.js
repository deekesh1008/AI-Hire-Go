import api from "./api";

export const uploadResume = async (formData) => {
  const response = await api.post("/resumes", formData, {
    headers: {
      "Content-Type": "multipart/form-data",
    },
  });

  return response.data;
};

export const getResumeScore = async () => {
  const response = await api.get("/resume-score");
  return response.data;
};

export const getRecommendedJobs = async () => {
  const response = await api.get("/recommended-jobs");
  return response.data;
};