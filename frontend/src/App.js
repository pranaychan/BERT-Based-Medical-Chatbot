import { useState, useRef, useEffect } from "react";

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [ended, setEnded] = useState(false);
  const [loading, setLoading] = useState(false);
  const chatRef = useRef(null);

  const scrollToBottom = () => {
    chatRef.current?.scrollTo({
      top: chatRef.current.scrollHeight,
      behaviour: "smooth"
    });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, loading]);

  const sendMessage = async () => {
    if (!input.trim() || ended || loading) return;

    const userText = input;
    setMessages(prev => [...prev, { sender: "user", text: userText }]);
    setInput("");
    setLoading(true);

    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: userText })
      });

      const data = await res.json();

      setMessages(prev => [
        ...prev,
        { sender: "bot", text: data.response }
      ]);

      if (data.exit) setEnded(true);
    } catch {
      setMessages(prev => [
        ...prev,
        { sender: "bot", text: "I'm having trouble connecting right now." }
      ]);
    }

    setLoading(false);
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter") sendMessage();
  };

  const restartChat = () => {
    setMessages([]);
    setEnded(false);
    setInput("");
  };

  return (
    <div
      style={{
        maxWidth: 600,
        margin: "40px auto",
        padding: 20,
        fontFamily: "system-ui, sans-serif"
      }}
    >
      <h2 style={{ textAlign: "center", marginBottom: 20 }}>
        Medical Assistant
      </h2>

      <div
        ref={chatRef}
        style={{
          height: 450,
          overflowY: "auto",
          borderRadius: 12,
          padding: 15,
          background: "#f5f5f5",
          display: "flex",
          flexDirection: "column",
          gap: 10
        }}
      >
        {messages.map((msg, i) => (
          <div
            key={i}
            style={{
              alignSelf: msg.sender === "user" ? "flex-end" : "flex-start",
              maxWidth: "75%",
              padding: "10px 14px",
              borderRadius: 16,
              background:
                msg.sender === "user" ? "#4CAF50" : "#ffffff",
              color: msg.sender === "user" ? "#fff" : "#000",
              boxShadow: "0 1px 4px rgba(0,0,0,0.1)"
            }}
          >
            {msg.text}
          </div>
        ))}

        {loading && (
          <div
            style={{
              alignSelf: "flex-start",
              padding: "10px 14px",
              borderRadius: 16,
              background: "#ffffff",
              boxShadow: "0 1px 4px rgba(0,0,0,0.1)"
            }}
          >
            typing...
          </div>
        )}
      </div>

      <div style={{ display: "flex", marginTop: 10 }}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyPress}
          placeholder="Describe your symptoms..."
          disabled={ended}
          style={{
            flex: 1,
            padding: 12,
            borderRadius: 10,
            border: "1px solid #ccc",
            outline: "none"
          }}
        />

        <button
          onClick={sendMessage}
          disabled={ended || loading}
          style={{
            marginLeft: 8,
            padding: "0 16px",
            borderRadius: 10,
            border: "none",
            background: "#4CAF50",
            color: "#fff",
            cursor: "pointer"
          }}
        >
          Send
        </button>
      </div>

      {ended && (
        <div style={{ marginTop: 12, textAlign: "center" }}>
          <button
            onClick={restartChat}
            style={{
              padding: "8px 16px",
              borderRadius: 8,
              border: "none",
              background: "#333",
              color: "#fff",
              cursor: "pointer"
            }}
          >
            Start New Chat
          </button>
        </div>
      )}
    </div>
  );
}

export default App;