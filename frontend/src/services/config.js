const base = import.meta.env.VITE_API_BASE ?? "http://localhost";
const port = import.meta.env.VITE_API_PORT ?? "8000";

export const API_URL = `${base.replace(/\/+$/, "")}:${port}`;
