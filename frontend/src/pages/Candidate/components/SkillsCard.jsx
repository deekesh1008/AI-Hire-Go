function SkillsCard({
  profile,
  setProfile,
  editing,
}) {

  const handleChange = (index, value) => {

    const updatedSkills = [...profile.skills];

    updatedSkills[index] = {
      ...updatedSkills[index],
      skill_name: value,
    };

    setProfile({
      ...profile,
      skills: updatedSkills,
    });

  };

  const addSkill = () => {

    setProfile({
      ...profile,
      skills: [
        ...profile.skills,
        {
          skill_name: "",
          skill_level: "Beginner",
        },
      ],
    });

  };

  const removeSkill = (index) => {

    const updatedSkills = profile.skills.filter(
      (_, i) => i !== index
    );

    setProfile({
      ...profile,
      skills: updatedSkills,
    });

  };

  return (
    <div className="bg-white rounded-xl shadow border p-6">

      <h2 className="text-2xl font-semibold mb-6">
        Skills
      </h2>

      <div className="space-y-3">

        {profile.skills?.map((skill, index) => (

          <div
            key={index}
            className="flex gap-2"
          >

            <input
              type="text"
              value={skill.skill_name}
              disabled={!editing}
              onChange={(e) =>
                handleChange(
                  index,
                  e.target.value
                )
              }
              className="flex-1 border rounded-lg p-2"
            />

            {editing && (
              <button
                onClick={() =>
                  removeSkill(index)
                }
                className="bg-red-500 text-white px-4 rounded-lg"
              >
                Delete
              </button>
            )}

          </div>

        ))}

        {editing && (
          <button
            onClick={addSkill}
            className="bg-blue-600 text-white px-4 py-2 rounded-lg"
          >
            Add Skill
          </button>
        )}

      </div>

    </div>
  );
}

export default SkillsCard;