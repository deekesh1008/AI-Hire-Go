function AchievementCard({
  profile,
  setProfile,
  editing,
}) {

  const handleChange = (index, value) => {

    const updatedAchievements = [...profile.achievements];

    updatedAchievements[index] = value;

    setProfile({
      ...profile,
      achievements: updatedAchievements,
    });

  };

  const addAchievement = () => {

    setProfile({
      ...profile,
      achievements: [
        ...profile.achievements,
        "",
      ],
    });

  };

  const removeAchievement = (index) => {

    const updatedAchievements = profile.achievements.filter(
      (_, i) => i !== index
    );

    setProfile({
      ...profile,
      achievements: updatedAchievements,
    });

  };

  return (
    <div className="bg-white rounded-xl shadow border p-6">

      <h2 className="text-2xl font-semibold mb-6">
        Achievements
      </h2>

      <div className="space-y-4">

        {profile.achievements?.map((achievement, index) => (

          <div
            key={index}
            className="flex gap-2"
          >

            <input
              type="text"
              value={achievement}
              disabled={!editing}
              onChange={(e) =>
                handleChange(index, e.target.value)
              }
              className="w-full border rounded-lg p-2"
            />

            {editing && (
              <button
                onClick={() =>
                  removeAchievement(index)
                }
                className="bg-red-500 text-white px-3 rounded"
              >
                Delete
              </button>
            )}

          </div>

        ))}

        {editing && (
          <button
            onClick={addAchievement}
            className="bg-blue-600 text-white px-4 py-2 rounded-lg"
          >
            Add Achievement
          </button>
        )}

      </div>

    </div>
  );
}

export default AchievementCard;