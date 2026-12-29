import axios from "axios";

const api = axios.create({ baseURL: "/api" });

// add the token to every request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// if the token is expired or wrong, go back to the login page
api.interceptors.response.use(
  (response) => response,
  (error) => {
    const isLoginCall = error.config.url.startsWith("/auth/");
    if (error.response?.status === 401 && !isLoginCall) {
      localStorage.clear();
      window.location.href = "/login";
    }
    return Promise.reject(error);
  }
);

// gets a readable message out of an error
export function getError(error) {
  const detail = error.response?.data?.detail;
  if (Array.isArray(detail)) {
    return detail.map((d) => d.msg).join(", ");
  }
  return detail || "Something went wrong";
}

export default api;
