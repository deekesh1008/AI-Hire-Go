function CertificationCard({
  profile,
  setProfile,
  editing,
}) {

  const handleChange = (index, field, value) => {

    const updatedCertifications = [...profile.certifications];

    updatedCertifications[index] = {
      ...updatedCertifications[index],
      [field]: value,
    };

    setProfile({
      ...profile,
      certifications: updatedCertifications,
    });

  };

  const addCertification = () => {

    setProfile({
      ...profile,
      certifications: [
        ...profile.certifications,
        {
          certification_name: "",
          issuer: "",
          certificate_id: "",
          certificate_link: "",
        },
      ],
    });

  };

  const removeCertification = (index) => {

    const updatedCertifications =
      profile.certifications.filter(
        (_, i) => i !== index
      );

    setProfile({
      ...profile,
      certifications: updatedCertifications,
    });

  };

  return (
    <div className="bg-white rounded-xl shadow border p-6">

      <h2 className="text-2xl font-semibold mb-6">
        Certifications
      </h2>

      <div className="space-y-6">

        {profile.certifications?.map(
          (certification, index) => (

            <div
              key={index}
              className="border rounded-lg p-4 space-y-3"
            >

              <input
                type="text"
                placeholder="Certification Name"
                value={certification.certification_name}
                disabled={!editing}
                onChange={(e) =>
                  handleChange(
                    index,
                    "certification_name",
                    e.target.value
                  )
                }
                className="w-full border rounded-lg p-2"
              />

              <input
                type="text"
                placeholder="Issuer"
                value={certification.issuer}
                disabled={!editing}
                onChange={(e) =>
                  handleChange(
                    index,
                    "issuer",
                    e.target.value
                  )
                }
                className="w-full border rounded-lg p-2"
              />

              <input
                type="text"
                placeholder="Certificate ID"
                value={certification.certificate_id}
                disabled={!editing}
                onChange={(e) =>
                  handleChange(
                    index,
                    "certificate_id",
                    e.target.value
                  )
                }
                className="w-full border rounded-lg p-2"
              />

              <input
                type="text"
                placeholder="Certificate Link"
                value={certification.certificate_link}
                disabled={!editing}
                onChange={(e) =>
                  handleChange(
                    index,
                    "certificate_link",
                    e.target.value
                  )
                }
                className="w-full border rounded-lg p-2"
              />

              {editing && (
                <button
                  onClick={() =>
                    removeCertification(index)
                  }
                  className="bg-red-500 text-white px-4 py-2 rounded-lg"
                >
                  Delete
                </button>
              )}

            </div>

          )
        )}

        {editing && (
          <button
            onClick={addCertification}
            className="bg-blue-600 text-white px-4 py-2 rounded-lg"
          >
            Add Certification
          </button>
        )}

      </div>

    </div>
  );
}

export default CertificationCard;