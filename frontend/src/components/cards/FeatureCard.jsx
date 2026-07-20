function FeatureCard({ title, description }) {
  return (
    <div className="rounded-2xl border border-slate-200 p-6 shadow-sm">
      <h2 className="text-xl font-semibold text-slate-800">
        {title}
      </h2>

      <p className="mt-3 text-slate-600">
        {description}
      </p>
    </div>
  );
}

export default FeatureCard;