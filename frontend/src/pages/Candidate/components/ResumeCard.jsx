function ResumeCard({
  profile,
}) {
  return (
    <div className="bg-white rounded-xl shadow border p-6">

      <h2 className="text-2xl font-semibold mb-6">
        Resume
      </h2>

      <div className="space-y-3">

        <p>
          <strong>Resume Name:</strong>{" "}
          {profile?.resume?.resume_name || "--"}
        </p>

        <p>
          <strong>Resume Path:</strong>{" "}
          {profile?.resume?.resume_path || "--"}
        </p>

        <p className="text-sm text-gray-500 mt-4">
          Upload a new resume from the Resume page to replace the existing one.
        </p>

      </div>

    </div>
  );
}

export default ResumeCard;