
import { useState } from "react";

function ChatbotPage() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);

  const suggestions = [
    "Summarize the uploaded document.",
    "Explain the table on page 5.",
    "Find the key information in this PDF.",
  ];

  const sendMessage = (text = question) => {
    if (!text.trim()) return;

    setMessages((previous) => [
      ...previous,
      { role: "user", text },
      {
        role: "assistant",
        text: "This is a demo response. Connect the FastAPI chat endpoint to get answers from your RAG pipeline.",
        source: "Employee_Handbook.pdf - Page 2",
      },
    ]);

    setQuestion("");
  };

  return (
    <div className="chat-page">
      <div className="chat-heading">
        <div className="sparkle">✦</div>
        <h1>Ask your documents anything</h1>
        <p>Get answers from your uploaded documents using AI.</p>
      </div>

      {messages.length === 0 ? (
        <div className="suggestions">
          <h3>Suggested questions</h3>

          {suggestions.map((item, index) => (
            <button
              key={index}
              onClick={() => sendMessage(item)}
            >
              {item}
            </button>
          ))}
        </div>
      ) : (
        <div className="chat-messages">
          {messages.map((message, index) => (
            <div
              key={index}
              className={`message ${message.role}`}
            >
              <p>{message.text}</p>

              {message.source && (
                <div className="source">
                  Source: {message.source}
                </div>
              )}
            </div>
          ))}
        </div>
      )}

      <div className="chat-input">
        <input
          type="text"
          placeholder="Ask your question..."
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          onKeyDown={(event) =>
            event.key === "Enter" && sendMessage()
          }
        />

        <button onClick={() => sendMessage()}>
          ➤
        </button>
      </div>
    </div>
  );
}

export default ChatbotPage;
