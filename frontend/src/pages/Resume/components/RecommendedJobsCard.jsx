function RecommendedJobsCard({ jobs }) {
  if (!jobs || jobs.length === 0) return null;

  return (
    <div className="mt-8 bg-white border rounded-xl shadow-sm p-6">
      <h2 className="text-2xl font-semibold text-slate-800">
        AI Recommended Jobs
      </h2>

      <p className="text-slate-500 mt-2">
        Based on your uploaded resume, these are the roles you are closest to.
      </p>

      <div className="mt-6 space-y-5">
        {jobs.map((job, index) => (
          <div
            key={index}
            className="border rounded-lg p-5"
          >
            <div className="flex items-center justify-between">
              <h3 className="text-xl font-semibold">
                {job.role}
              </h3>

              <span className="font-semibold text-blue-600">
                {job.readiness}% Ready
              </span>
            </div>

            <div className="w-full h-2 bg-slate-200 rounded-full mt-3 overflow-hidden">
              <div
                className="h-full bg-blue-600"
                style={{
                  width: `${job.readiness}%`,
                }}
              />
            </div>

            <p className="mt-4 text-slate-600">
              {job.suggestion}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default RecommendedJobsCard;