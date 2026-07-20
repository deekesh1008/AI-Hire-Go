function ResumeStrengthCard({ resumeScore }) {
  if (!resumeScore) return null;

  const overall_score = resumeScore.overall_score;
  const grade = resumeScore.grade;

  const strengths =
    typeof resumeScore.strengths === "string"
      ? JSON.parse(resumeScore.strengths)
      : resumeScore.strengths;

  const weaknesses =
    typeof resumeScore.weaknesses === "string"
      ? JSON.parse(resumeScore.weaknesses)
      : resumeScore.weaknesses;

  const suggestions =
    typeof resumeScore.suggestions === "string"
      ? JSON.parse(resumeScore.suggestions)
      : resumeScore.suggestions;

  return (
    <div className="mt-8 bg-white border rounded-xl shadow-sm p-6">
      <h2 className="text-2xl font-semibold text-slate-800">
        Resume Strength
      </h2>

      <div className="mt-6">
        <div className="flex items-center justify-between">
          <span className="text-lg font-medium">
            {overall_score} / 100
          </span>

          <span className="px-3 py-1 rounded-full bg-blue-100 text-blue-700 font-medium">
            {grade}
          </span>
        </div>

        <div className="w-full h-3 bg-slate-200 rounded-full mt-4 overflow-hidden">
          <div
            className="h-full bg-blue-600 rounded-full"
            style={{ width: `${overall_score}%` }}
          />
        </div>
      </div>

      <div className="mt-8">
        <h3 className="text-lg font-semibold text-green-700">
          Strengths
        </h3>

        <ul className="list-disc list-inside mt-3 space-y-2">
          {strengths.map((item, index) => (
            <li key={index}>{item}</li>
          ))}
        </ul>
      </div>

      <div className="mt-8">
        <h3 className="text-lg font-semibold text-red-700">
          Needs Improvement
        </h3>

        <ul className="list-disc list-inside mt-3 space-y-2">
          {weaknesses.map((item, index) => (
            <li key={index}>{item}</li>
          ))}
        </ul>
      </div>

      <div className="mt-8">
        <h3 className="text-lg font-semibold text-blue-700">
          AI Suggestions
        </h3>

        <ul className="list-disc list-inside mt-3 space-y-2">
          {suggestions.map((item, index) => (
            <li key={index}>{item}</li>
          ))}
        </ul>
      </div>
    </div>
  );
}

export default ResumeStrengthCard;