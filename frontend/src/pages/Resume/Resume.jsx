import { useEffect, useState } from "react";
import MainLayout from "../../layouts/MainLayout";
import UploadResumeCard from "./components/UploadResumeCard";
import ResumeStrengthCard from "./components/ResumeStrengthCard";
import RecommendedJobsCard from "./components/RecommendedJobsCard";
import {
  getResumeScore,
  getRecommendedJobs,
} from "../../services/resumeService";

function Resume() {
  const [resumeScore, setResumeScore] = useState(null);
  const [recommendedJobs, setRecommendedJobs] = useState([]);

  useEffect(() => {
    loadResumeScore();
    loadRecommendedJobs();
  }, []);

  const loadResumeScore = async () => {
    try {
      const response = await getResumeScore();

      if (response.success) {
        setResumeScore(response.resume_score);
      }
    } catch (error) {
      console.error(error);
    }
  };

  const loadRecommendedJobs = async () => {
    try {
      const response = await getRecommendedJobs();

      if (response.success) {
        setRecommendedJobs(
          response.recommended_jobs.recommended_jobs
        );
      }
    } catch (error) {
      console.error(error);
    }
  };

  const handleUploadSuccess = async () => {
    await loadResumeScore();
    await loadRecommendedJobs();
  };

  return (
    <MainLayout>
      <div className="max-w-7xl mx-auto p-8">
        <h1 className="text-4xl font-bold text-slate-800">
          Resume Analysis
        </h1>

        <p className="mt-2 text-slate-500">
          Upload your resume to begin AI analysis.
        </p>

        <div className="mt-8">
          <UploadResumeCard
            onUploadSuccess={handleUploadSuccess}
          />
        </div>

        <ResumeStrengthCard
          resumeScore={resumeScore}
        />

        <RecommendedJobsCard
          jobs={recommendedJobs}
        />
      </div>
    </MainLayout>
  );
}


export default Resume;