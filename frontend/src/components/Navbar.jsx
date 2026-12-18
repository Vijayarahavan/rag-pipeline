
import { NavLink } from "react-router-dom";

function Navbar() {
  return (
    <header className="navbar">
      <h2>RAG Assistant</h2>

      <nav>
        <NavLink to="/" end>
          Document Ingestion
        </NavLink>

        <NavLink to="/chatbot">
          Chatbot
        </NavLink>
      </nav>
    </header>
  );
}

export default Navbar;
