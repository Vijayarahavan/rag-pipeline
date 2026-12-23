
import { useState, useEffect } from "react";

function IngestionPage() {
  const [files, setFiles] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  // Get all documents from database
  const getDocuments = async () => {
    try {
      const response = await fetch(
        "http://localhost:8000/documents/get"
      );

      if (!response.ok) {
        throw new Error("Failed to fetch documents");
      }

      const data = await response.json();
      console.log("Documents received:", data);
      setFiles(data);

    } catch (err) {
      setError(err.message);
    }
  };
  // Load documents when page opens
  useEffect(() => {
    getDocuments();
  }, []);

  // Upload document
  const uploadFiles = async (event) => {
    const file = event.target.files[0];
    console.log(file)
    if (!file) return;

    setLoading(true);
    setError("");
    setSuccess("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch(
        "http://localhost:8000/documents/upload",
        {
          method: "POST",
          body: formData,
        }
      );
      console.log("API response received");
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Upload failed");
      }

      setSuccess(`${file.name} uploaded successfully`);

      await getDocuments();

    } catch (err) {
      setError(`${file.name}: ${err.message}`);

    } finally {
      setLoading(false);
      event.target.value = "";
    }
  };
  //delete document
  const deleteDocument = async (id) => {
  setError("");
  setSuccess("");

  try {
    const response = await fetch(
      `http://localhost:8000/documents/${id}`,
      {
        method: "DELETE"
      }
    );

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Failed to delete document");
    }

    setSuccess(data.message);
    await getDocuments();

  } catch (err) {
    setError(err.message);
  }
};
  return (
    <div className="page">

      <div className="page-heading">
        <h1>Document Ingestion</h1>
        <p>Upload and monitor your documents.</p>
      </div>

      <div className="upload-card">

        <div className="upload-icon">↑</div>

        <h3>Upload your documents</h3>

        <p>Supported formats: PDF, DOC, DOCX, TXT</p>

        <label className="upload-button">

          {loading ? "Uploading..." : "Upload Document"}

          <input
            type="file"
            accept=".pdf,.doc,.docx,.txt"
            onChange={uploadFiles}
            disabled={loading}
            hidden
          />

        </label>

        {/* Error message */}
        {error && (
          <p className="error-message">
            {error}
          </p>
        )}

        {/* Success message */}
        {success && (
          <p className="success-message">
            {success}
          </p>
        )}

      </div>

      <div className="documents-card">

        <h3>Uploaded Documents</h3>

        {files.length === 0 ? (

          <p className="empty-message">
            No documents uploaded yet.
          </p>

        ) : (

          <div className="table-wrapper">

            <table>

              <thead>
                <tr>
                  <th>File Name</th>
                  <th>Created At</th>
                  <th>Updated At</th>
                </tr>
              </thead>

              <tbody>

                {files.map((file) => (

                  <tr key={file.id}>

                    <td>{file.filename}</td>

                    <td>
                      {new Date(file.created_at).toLocaleString()}
                    </td>

                    <td>
                      {new Date(file.updated_at).toLocaleString()}
                    </td>
                    <td>
                      <button className="delete-button" onClick={() => deleteDocument(file.id)}>Delete</button>
                    </td>
                    
                  </tr>

                ))}

              </tbody>

            </table>

          </div>

        )}

      </div>

    </div>
  );
}

export default IngestionPage;
