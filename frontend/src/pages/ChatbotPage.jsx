import { useState, useEffect,useRef } from "react";

function ChatbotPage() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [files, setFiles] = useState([]);
  const [selectedFile, setSelectedFile] = useState("");
  const [loading, setLoading] = useState(false);

  // Get uploaded documents
  useEffect(() => {
    const getDocuments = async () => {
      try {
        const response = await fetch(
          "http://localhost:8000/documents/get"
        );

        if (!response.ok) {
          throw new Error("Failed to fetch documents");
        }

        const data = await response.json();
        setFiles(data);

      } catch (error) {
        console.error(error.message);
      }
    };

    getDocuments();
  }, []);
  

  const chatEndRef = useRef(null);

  useEffect(() => {
  chatEndRef.current?.scrollIntoView({
    behavior: "smooth",
  });
  }, [messages, loading]);

  // Send question to backend
  const sendMessage = async () => {
    if (!question.trim() || !selectedFile || loading) return;

    const userQuestion = question;

    setMessages((prev) => [
      ...prev,
      { role: "user", text: userQuestion },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(
        "http://localhost:8000/chat/ask",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            filename: selectedFile,
            question: userQuestion,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Failed to get answer");
      }

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: data.answer,
        },
      ]);

    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: error.message,
        },
      ]);

    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-page">

      {/* Heading */}
      <div className="chat-heading">
        <div className="sparkle">✦</div>

        <h1>Ask your documents anything</h1>

        <p>
          Get answers from your uploaded documents using AI.
        </p>
      </div>

      {/* Chat messages */}
     <div className="chat-messages">

      {messages.map((message, index) => (
        <div
          key={index}
          className={`message ${message.role}`}
        >
          <p>{message.text}</p>
        </div>
      ))}

      {loading && (
        <div className="message assistant">
          <p>Generating answer... Please wait.</p>
        </div>
      )}

      {/* Auto scroll target */}
      <div ref={chatEndRef} />

    </div>

      {/* Bottom input area */}
      <div className="chat-input">

        {/* Document dropdown */}
        <select
          value={selectedFile}
          onChange={(e) => setSelectedFile(e.target.value)}
          disabled={loading}
        >
          <option value="">Select Document</option>

          {files.map((file) => (
            <option key={file.id} value={file.file_path}>
              {file.filename}
            </option>
          ))}

        </select>

        {/* Question input */}
        <input
          type="text"
          placeholder="Ask your question..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") sendMessage();
          }}
          disabled={!selectedFile || loading}
        />

        {/* Send button */}
        <button
          onClick={sendMessage}
          disabled={!selectedFile || loading || !question.trim()}
        >
          ➤
        </button>

      </div>

    </div>
  );
}

export default ChatbotPage;