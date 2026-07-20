function BasicInfoCard({
  profile,
  setProfile,
  editing,
}) {

  const handleChange = (e) => {

    setProfile({
      ...profile,

      user: {
        ...profile.user,
        [e.target.name]: e.target.value,
      },

      contact_info: {
        ...profile.contact_info,
        [e.target.name]: e.target.value,
      },
    });

  };

  return (
    <div className="bg-white rounded-xl shadow border p-6">

      <h2 className="text-2xl font-semibold mb-6">
        Basic Information
      </h2>

      <div className="space-y-4">

        <div>

          <label className="font-semibold">
            Full Name
          </label>

          <input
            type="text"
            name="name"
            value={profile.user?.name || ""}
            onChange={handleChange}
            disabled={!editing}
            className="w-full border rounded-lg p-2 mt-1"
          />

        </div>

        <div>

          <label className="font-semibold">
            Email
          </label>

          <input
            type="email"
            name="email"
            value={profile.user?.email || ""}
            onChange={handleChange}
            disabled={!editing}
            className="w-full border rounded-lg p-2 mt-1"
          />

        </div>

      </div>

    </div>
  );
}

export default BasicInfoCard;