import api from "./api";

export const loginUser = async (data) => {
  const response = await api.post("/login", data);
  return response.data;
};

export const registerUser = async (data) => {
  const response = await api.post("/register", data);
  return response.data;
};

export const forgotPassword = async (data) => {
  const response = await api.post("/forgot-password", data);
  return response.data;
};

export const resetPassword = async (data) => {
  const response = await api.post("/reset-password", data);
  return response.data;
};

export const refreshAccessToken = async () => {
  const refreshToken = localStorage.getItem("refresh_token");

  const response = await fetch(
    "http://127.0.0.1:8000/refresh-token",
    {
      method: "POST",
      headers: {
        Authorization: `Bearer ${refreshToken}`,
      },
    }
  );

  if (!response.ok) {
    throw new Error("Failed to refresh token");
  }

  return await response.json();
};