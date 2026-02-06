import { API_URL } from "./config";

export const eventService = {
   async sendEvent(payload) {
    const response = await fetch(`${API_URL}/v1/event`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => null);
      const msg = errorData?.message ||
        (typeof errorData?.detail === "string" ? errorData.detail : null) ||
        `erro ${response.status}`;
      throw new Error(msg);
    }

    return response.json();
  },

  async getHistory({limit = 10, offset = 0, camera_id = null} = {}) {
    const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });
    if (camera_id) params.append("camera_id", camera_id);

    const response = await fetch(`${API_URL}/v1/history?${params.toString()}`);
    if (!response.ok) { 
      throw new Error("erro ao carregar historico");
    }
    return response.json();
  }
};