import React, { useState, useEffect, useCallback } from "react";
import { eventService } from "./services/api";

const InputField = ({ label, ...props }) => (
  <div className="space-y-1">
    <label className="text-sm font-medium text-gray-600">{label}</label>
    <input 
      {...props} 
      className="w-full p-2 border rounded shadow-sm focus:ring-2 focus:ring-blue-400 outline-none" 
    />
  </div>
);

export default function App() {
  const [formData, setFormData] = useState({
    camera_id: "cam01",
    event_type: "queda",
    timestamp: String(Math.floor(Date.now() / 1000))
  });

  const [status, setStatus] = useState({ loading: false, data: null, error: null });
  const [history, setHistory] = useState([]);
  const [historyError, setHistoryError] = useState(null);
  const [historyLoading, setHistoryLoading] = useState(false);
  const [lastAlert, setLastAlert] = useState(null);

  const fetchHistory = useCallback(async () => {
    setHistoryError(null);
    setHistoryLoading(true);
    try {
      const data = await eventService.getHistory({limit : 10});
      setHistory(data);
    } catch (err) {
      console.error(err);
      setHistoryError(err?.message || "Erro ao carregar historico");
    } finally {
      setHistoryLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchHistory();
  }, [fetchHistory]);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const updateTimestamp = () => {
    setFormData((prev) => ({ 
      ...prev, 
      timestamp: String(Math.floor(Date.now() / 1000)) 
    }));
  };

  const handleFormSubmit = async (e) => {
    e.preventDefault();
    setStatus({ loading: true, data: null, error: null });
    setLastAlert(null);

    try {
      const response = await eventService.sendEvent({
        ...formData,
        timestamp: Number(formData.timestamp)
      });
      setStatus({ loading: false, data: "Evento registrado", error: null });
      setLastAlert(Boolean(response?.alert));
      await fetchHistory();
    } catch (err) {
      setStatus({ loading: false, data: null, error: err.message });
    }
  };

  return (
    <div className="max-w-4xl mx-auto p-8 font-sans text-gray-800">
      <header className="mb-8 border-b pb-4">
        <h1 className="text-2xl font-light">cam-track <span className="font-bold text-blue-600">events</span></h1>
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-12">
        
        <form onSubmit={handleFormSubmit} className="space-y-4">
          <h2 className="font-medium text-lg mb-4">Novo Registro</h2>
          
          <InputField label="Camera" name="camera_id" value={formData.camera_id} onChange={handleChange} />
          <InputField label="Evento" name="event_type" value={formData.event_type} onChange={handleChange} />
          
          <div className="space-y-1">
            <label className="text-sm font-medium text-gray-500">Timestamp</label>
            <div className="flex gap-2">
              <input
                type="number"
                name="timestamp"
                value={formData.timestamp} 
                onChange={handleChange}
                className="flex-1 p-2 border rounded shadow-sm focus:ring-2 focus:ring-blue-400 outline-none"
              />
              <button type="button" onClick={updateTimestamp} className="px-3 bg-gray-100 hover:bg-gray-200 rounded text-sm transition">
                Agora
              </button>
            </div>
          </div>

          <button type="submit" disabled={status.loading} className="w-full bg-blue-600 hover:bg-blue-700 text-white p-3 rounded font-medium shadow-lg transition-transform active:scale-95 disabled:opacity-50">
            {status.loading ? "Enviando..." : "Registrar Evento"}
          </button>

        {lastAlert != null && !status.error && (
            <div
                className={`text-2xl p-2 rounded border ${
                    lastAlert
                    ? "bg-red-50 border-red-200 text-red-700"
                    : "bg-green-50 border-green-200 text-green-700"
                }`}
            >
                {lastAlert ? "Alerta: Sim ": "Alerta: Não"}
            </div>
        )}

          {status.error && <p className="text-red-500 text-sm">{status.error}</p>}
        </form>

        <div className="lg:col-span-2 space-y-4">
          <div className="flex justify-between items-end mb-4">
            <h2 className="font-medium text-lg text-gray-400 italic">Historico Recente</h2>
            <div className="text-right">
            <button
              onClick={fetchHistory}
              className="text-blue-500 text-sm hover:underline disabled:opacity-50"
              disabled={historyLoading}
            >
              {historyLoading ? "carregando..." : "Atualizar"}
            </button>
            {historyError && <p className="mt-1 text-xs text-red-500">{historyError}</p>}
            </div>
          </div>

          <div className="divide-y border-t border-b">
            {history.length > 0 ? (
              history.map((event, idx) => (
                <div key={`${idx}-${event.camera_id}-${event.timestamp}-${event.event_type}`}
                    className="py-3 flex justify-between items-center group hover:bg-gray-50 px-2 transition">
                  <div>
                    <p className="font-bold text-gray-700">{event.event_type}</p>
                    <p className="text-xs text-gray-400 font-mono">ID: {event.camera_id}</p>
                  </div>
                  <div className="text-right">
                    <p className="text-sm text-gray-500">
                      {new Date(event.timestamp * 1000).toLocaleTimeString()}
                    </p>
                  </div>
                </div>
              ))
            ) : (
              <p className="py-8 text-center text-gray-400 italic">Nenhum evento na lista.</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}