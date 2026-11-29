import React from "react";
import { createRoot } from "react-dom/client";
import "./index.css";
import App from "./App";

const cont = document.getElementById("chart-container");
const root = createRoot(cont);
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
