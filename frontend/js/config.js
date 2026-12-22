const API_BASE = "http://127.0.0.1:8000/api";
const getToken = () => localStorage.getItem("needbridge_token");
const apiFetch = async (path, options = {}) => {
  const headers = { ...(options.headers || {}) };
  if (!(options.body instanceof FormData)) headers["Content-Type"] = "application/json";
  if (getToken()) headers["Authorization"] = `Token ${getToken()}`;
  const response = await fetch(`${API_BASE}${path}`, { ...options, headers });
  const data = response.status === 204 ? null : await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.detail || JSON.stringify(data) || `HTTP ${response.status}`);
  return data;
};
const showMessage = (element, message, type = "success") => {
  element.innerHTML = `<div class="alert alert-${type} py-2">${message}</div>`;
};
