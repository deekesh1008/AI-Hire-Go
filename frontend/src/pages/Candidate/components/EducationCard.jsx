function EducationCard({
  profile,
  setProfile,
  editing,
}) {

  const education = profile.education?.[0] || {};

  const handleEducationChange = (field, value) => {

    const updatedEducation = [
      {
        ...education,
        [field]: value,
      },
    ];

    setProfile({
      ...profile,
      education: updatedEducation,
    });

  };

  const handleProfileChange = (field, value) => {

    setProfile({
      ...profile,
      profile: {
        ...profile.profile,
        [field]: value,
      },
    });

  };

  return (
    <div className="bg-white rounded-xl shadow border p-6">

      <h2 className="text-2xl font-semibold mb-6">
        Education
      </h2>

      <div className="space-y-4">

        <div>
          <label className="font-semibold">
            Degree
          </label>

          <input
            type="text"
            value={education.degree || ""}
            disabled={!editing}
            onChange={(e) =>
              handleEducationChange(
                "degree",
                e.target.value
              )
            }
            className="w-full border rounded-lg p-2 mt-1"
          />
        </div>

        <div>
          <label className="font-semibold">
            Branch
          </label>

          <input
            type="text"
            value={education.branch || ""}
            disabled={!editing}
            onChange={(e) =>
              handleEducationChange(
                "branch",
                e.target.value
              )
            }
            className="w-full border rounded-lg p-2 mt-1"
          />
        </div>

        <div>
          <label className="font-semibold">
            College
          </label>

          <input
            type="text"
            value={education.college || ""}
            disabled={!editing}
            onChange={(e) =>
              handleEducationChange(
                "college",
                e.target.value
              )
            }
            className="w-full border rounded-lg p-2 mt-1"
          />
        </div>

        <div>
          <label className="font-semibold">
            Graduation Year
          </label>

          <input
            type="number"
            value={profile.profile?.graduation_year || ""}
            disabled={!editing}
            onChange={(e) =>
              handleProfileChange(
                "graduation_year",
                e.target.value
              )
            }
            className="w-full border rounded-lg p-2 mt-1"
          />
        </div>

        <div>
          <label className="font-semibold">
            CGPA
          </label>

          <input
            type="number"
            step="0.01"
            value={profile.profile?.cgpa || ""}
            disabled={!editing}
            onChange={(e) =>
              handleProfileChange(
                "cgpa",
                e.target.value
              )
            }
            className="w-full border rounded-lg p-2 mt-1"
          />
        </div>

      </div>

    </div>
  );
}

export default EducationCard;