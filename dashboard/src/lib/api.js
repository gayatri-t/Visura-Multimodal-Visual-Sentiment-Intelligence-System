/**
 * API client — thin wrappers around the FastAPI backend.
 * All functions return promises; use with @tanstack/react-query.
 */
import axios from "axios";

const BASE = import.meta.env.VITE_API_URL || "http://localhost:8000";
const api = axios.create({ baseURL: BASE });

export const fetchMetrics = (category) =>
  api.get(`/metrics${category ? `?category=${encodeURIComponent(category)}` : ''}`).then(r => r.data);
export const fetchAgentStatus = () => api.get("/agent/status").then(r => r.data);
export const fetchPredictions = (page = 1) =>
  api.get(`/predictions?page=${page}`).then(r => r.data);
export const predict = (product) => api.post("/predict/", product).then(r => r.data);
export const triggerAgent = (category) =>
  api.post(`/agent/trigger?category=${encodeURIComponent(category)}`).then(r => r.data);
