function ContactInfoCard({
  profile,
  setProfile,
  editing,
}) {

  const handleChange = (e) => {

    setProfile({
      ...profile,

      contact_info: {
        ...profile.contact_info,
        [e.target.name]: e.target.value,
      },
    });

  };

  return (
    <div className="bg-white rounded-xl shadow border p-6">

      <h2 className="text-2xl font-semibold mb-6">
        Contact Information
      </h2>

      <div className="space-y-4">

        <div>
          <label className="font-semibold">
            Phone
          </label>

          <input
            type="text"
            name="phone"
            value={profile.contact_info?.phone || ""}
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
            value={profile.contact_info?.email || ""}
            onChange={handleChange}
            disabled={!editing}
            className="w-full border rounded-lg p-2 mt-1"
          />
        </div>

        <div>
          <label className="font-semibold">
            LinkedIn
          </label>

          <input
            type="text"
            name="linkedin"
            value={profile.contact_info?.linkedin || ""}
            onChange={handleChange}
            disabled={!editing}
            className="w-full border rounded-lg p-2 mt-1"
          />
        </div>

        <div>
          <label className="font-semibold">
            GitHub
          </label>

          <input
            type="text"
            name="github"
            value={profile.contact_info?.github || ""}
            onChange={handleChange}
            disabled={!editing}
            className="w-full border rounded-lg p-2 mt-1"
          />
        </div>

        <div>
          <label className="font-semibold">
            Portfolio
          </label>

          <input
            type="text"
            name="portfolio"
            value={profile.contact_info?.portfolio || ""}
            onChange={handleChange}
            disabled={!editing}
            className="w-full border rounded-lg p-2 mt-1"
          />
        </div>

      </div>

    </div>
  );
}

export default ContactInfoCard;