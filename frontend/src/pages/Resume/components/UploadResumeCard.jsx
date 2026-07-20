import { useState } from "react";
import { uploadResume } from "../../../services/resumeService";

function UploadResumeCard({ onUploadSuccess }) {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);

  const handleUpload = async (e) => {
    e.preventDefault();

    if (!file) {
      alert("Please select a PDF resume.");
      return;
    }

    try {
      setUploading(true);

      const formData = new FormData();
      formData.append("file", file);

      const response = await uploadResume(formData);

      alert(response.message);

      if (response.success && onUploadSuccess) {
        await onUploadSuccess();
      }

      console.log(response);
    } catch (error) {
      console.error(error);
      alert("Resume upload failed.");
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="bg-white border rounded-xl shadow-sm p-6">
      <h2 className="text-2xl font-semibold mb-4">
        Upload Resume
      </h2>

      <form onSubmit={handleUpload}>
        <input
          type="file"
          accept=".pdf"
          onChange={(e) => setFile(e.target.files[0])}
          className="w-full border rounded-lg p-3"
        />

        <button
          type="submit"
          disabled={uploading}
          className="mt-6 bg-blue-600 text-white px-6 py-3 rounded-lg"
        >
          {uploading ? "Uploading..." : "Upload Resume"}
        </button>
      </form>
    </div>
  );
}

export default UploadResumeCard;