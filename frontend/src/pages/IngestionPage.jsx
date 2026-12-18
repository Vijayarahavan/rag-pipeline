
import { useState } from "react";

function IngestionPage() {
  const [files, setFiles] = useState([]);

  const uploadFiles = (event) => {
    const selectedFiles = Array.from(event.target.files);

    const newFiles = selectedFiles.map((file) => ({
      id: crypto.randomUUID(),
      name: file.name,
      date: new Date().toLocaleString(),
      status: "Pending",
    }));

    setFiles((previous) => [...newFiles, ...previous]);

    // Demo status changes only. Replace with FastAPI later.
    newFiles.forEach((file) => {
      setTimeout(() => {
        setFiles((previous) =>
          previous.map((item) =>
            item.id === file.id
              ? { ...item, status: "Processing" }
              : item
          )
        );
      }, 1000);

      setTimeout(() => {
        setFiles((previous) =>
          previous.map((item) =>
            item.id === file.id
              ? { ...item, status: "Completed" }
              : item
          )
        );
      }, 4000);
    });

    event.target.value = "";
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

        <p>Supported formats: PDF, DOCX, TXT</p>

        <label className="upload-button">
          Upload Document
          <input
            type="file"
            accept=".pdf,.docx,.txt"
            multiple
            onChange={uploadFiles}
            hidden
          />
        </label>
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
                  <th>Upload Date</th>
                  <th>Status</th>
                </tr>
              </thead>

              <tbody>
                {files.map((file) => (
                  <tr key={file.id}>
                    <td>{file.name}</td>
                    <td>{file.date}</td>
                    <td>
                      <span
                        className={`status ${file.status.toLowerCase()}`}
                      >
                        {file.status}
                      </span>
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
