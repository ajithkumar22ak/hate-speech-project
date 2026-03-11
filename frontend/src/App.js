import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [comment, setComment] = useState("");
  const [comments, setComments] = useState([]);
  const [warning, setWarning] = useState("");

  const handleSubmit = async () => {
    if (!comment) return;

    try {
      const response = await axios.post("http://127.0.0.1:8000/predict", {
        text: comment,
      });

      const severity = response.data.severity.toLowerCase();

      if (severity === "normal") {
        setComments([...comments, { text: comment, severity }]);
        setWarning("");
        setComment("");
      }

      else if (severity === "medium") {
        setWarning("⚠ Please edit your comment before posting.");
      }

      else if (severity === "offensive") {
        setWarning("🚫 Offensive comment removed.");
        setComment("");
      }

    } catch (error) {
      setWarning("Server Error");
    }
  };

  return (
    <div className="app">
      <div className="post">

        <div className="post-header">
          <div className="profile-pic"></div>
          <span className="username">ajith_official</span>
        </div>

        <img
          src="https://images.unsplash.com/photo-1507525428034-b723cf961d3e"
          alt="post"
          className="post-image"
        />

        <div className="icons">
          ❤️ 💬 📤
        </div>

        <div className="comments">
          {comments.map((c, index) => (
            <div key={index} className="comment">
              <strong>ajith_official</strong> {c.text}
            </div>
          ))}
        </div>

        {warning && <div className="warning">{warning}</div>}

        <div className="comment-box">
          <input
            type="text"
            placeholder="Add a comment..."
            value={comment}
            onChange={(e) => setComment(e.target.value)}
          />
          <button onClick={handleSubmit}>Post</button>
        </div>

      </div>
    </div>
  );
}

export default App;
