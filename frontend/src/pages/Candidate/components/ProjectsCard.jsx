function ProjectsCard({
  profile,
  setProfile,
  editing,
}) {

  const handleChange = (index, field, value) => {

    const updatedProjects = [...profile.projects];

    updatedProjects[index] = {
      ...updatedProjects[index],
      [field]: value,
    };

    setProfile({
      ...profile,
      projects: updatedProjects,
    });

  };

  const addProject = () => {

    setProfile({
      ...profile,
      projects: [
        ...profile.projects,
        {
          project_name: "",
          project_description: "",
          project_level: "",
          project_link: "",
        },
      ],
    });

  };

  const removeProject = (index) => {

    const updatedProjects = profile.projects.filter(
      (_, i) => i !== index
    );

    setProfile({
      ...profile,
      projects: updatedProjects,
    });

  };

  return (
    <div className="bg-white rounded-xl shadow border p-6">

      <h2 className="text-2xl font-semibold mb-6">
        Projects
      </h2>

      <div className="space-y-6">

        {profile.projects?.map((project, index) => (

          <div
            key={index}
            className="border rounded-lg p-4 space-y-3"
          >

            <input
              type="text"
              placeholder="Project Name"
              value={project.project_name}
              disabled={!editing}
              onChange={(e) =>
                handleChange(
                  index,
                  "project_name",
                  e.target.value
                )
              }
              className="w-full border rounded-lg p-2"
            />

            <textarea
              placeholder="Project Description"
              value={project.project_description}
              disabled={!editing}
              onChange={(e) =>
                handleChange(
                  index,
                  "project_description",
                  e.target.value
                )
              }
              className="w-full border rounded-lg p-2"
            />

            <input
              type="text"
              placeholder="Project Level"
              value={project.project_level}
              disabled={!editing}
              onChange={(e) =>
                handleChange(
                  index,
                  "project_level",
                  e.target.value
                )
              }
              className="w-full border rounded-lg p-2"
            />

            <input
              type="text"
              placeholder="Project Link"
              value={project.project_link}
              disabled={!editing}
              onChange={(e) =>
                handleChange(
                  index,
                  "project_link",
                  e.target.value
                )
              }
              className="w-full border rounded-lg p-2"
            />

            {editing && (
              <button
                onClick={() =>
                  removeProject(index)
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
            onClick={addProject}
            className="bg-blue-600 text-white px-4 py-2 rounded-lg"
          >
            Add Project
          </button>
        )}

      </div>

    </div>
  );
}

export default ProjectsCard;