function InternshipCard({
  profile,
  setProfile,
  editing,
}) {

  const handleChange = (index, field, value) => {

    const updatedInternships = [...profile.internships];

    updatedInternships[index] = {
      ...updatedInternships[index],
      [field]: value,
    };

    setProfile({
      ...profile,
      internships: updatedInternships,
    });

  };

  const addInternship = () => {

    setProfile({
      ...profile,
      internships: [
        ...profile.internships,
        {
          company: "",
          role: "",
        },
      ],
    });

  };

  const removeInternship = (index) => {

    const updatedInternships =
      profile.internships.filter(
        (_, i) => i !== index
      );

    setProfile({
      ...profile,
      internships: updatedInternships,
    });

  };

  return (
    <div className="bg-white rounded-xl shadow border p-6">

      <h2 className="text-2xl font-semibold mb-6">
        Internships
      </h2>

      <div className="space-y-6">

        {profile.internships?.map((internship, index) => (

          <div
            key={index}
            className="border rounded-lg p-4 space-y-3"
          >

            <input
              type="text"
              placeholder="Company"
              value={internship.company}
              disabled={!editing}
              onChange={(e) =>
                handleChange(
                  index,
                  "company",
                  e.target.value
                )
              }
              className="w-full border rounded-lg p-2"
            />

            <input
              type="text"
              placeholder="Role"
              value={internship.role}
              disabled={!editing}
              onChange={(e) =>
                handleChange(
                  index,
                  "role",
                  e.target.value
                )
              }
              className="w-full border rounded-lg p-2"
            />

            {editing && (
              <button
                onClick={() =>
                  removeInternship(index)
                }
                className="bg-red-500 text-white px-4 py-2 rounded-lg"
              >
                Delete
              </button>
            )}

          </div>

        ))}

        {editing && (
          <button
            onClick={addInternship}
            className="bg-blue-600 text-white px-4 py-2 rounded-lg"
          >
            Add Internship
          </button>
        )}

      </div>

    </div>
  );
}

export default InternshipCard;