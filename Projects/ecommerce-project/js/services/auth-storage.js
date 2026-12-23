const DEMO_USERS_KEY = "shoplyDemoUsers";
const TOKEN_KEY = "token";
const USERNAME_KEY = "shoplyUsername";
const AUTH_SOURCE_KEY = "shoplyAuthSource";
const LEGACY_SESSION_KEY = "shoplySession";

export const getDemoUsers = () => {
  try {
    const users = JSON.parse(localStorage.getItem(DEMO_USERS_KEY) || "[]");
    if (!Array.isArray(users)) return [];

    return users.filter((user) => (
      user &&
      typeof user.username === "string" &&
      typeof user.email === "string" &&
      typeof user.passwordHash === "string"
    ));
  } catch {
    return [];
  }
};

export const saveDemoUsers = (users) => {
  localStorage.setItem(DEMO_USERS_KEY, JSON.stringify(users));
};

export const hasDemoUser = (users, username, email) => {
  const normalizedUsername = username.toLowerCase();
  const normalizedEmail = email.toLowerCase();

  return users.some((user) => (
    user.username.toLowerCase() === normalizedUsername ||
    user.email.toLowerCase() === normalizedEmail
  ));
};

export const saveSession = (session, username) => {
  if (typeof session?.token !== "string" || !session.token) {
    throw new Error("The login response did not include a token.");
  }

  localStorage.setItem(TOKEN_KEY, session.token);
  localStorage.setItem(USERNAME_KEY, username);
  localStorage.setItem(AUTH_SOURCE_KEY, session.source || "fake-store-api");
  localStorage.removeItem(LEGACY_SESSION_KEY);
  sessionStorage.removeItem(LEGACY_SESSION_KEY);
};

export const getSession = () => {
  try {
    const token = localStorage.getItem(TOKEN_KEY);
    if (token) {
      return {
        token,
        username: localStorage.getItem(USERNAME_KEY) || "",
        source: localStorage.getItem(AUTH_SOURCE_KEY) || "fake-store-api"
      };
    }

    const savedSession = localStorage.getItem(LEGACY_SESSION_KEY)
      || sessionStorage.getItem(LEGACY_SESSION_KEY);
    const oldSession = JSON.parse(savedSession || "null");
    if (typeof oldSession?.token !== "string" || !oldSession.token) return null;

    localStorage.setItem(TOKEN_KEY, oldSession.token);
    localStorage.setItem(USERNAME_KEY, oldSession.username || "");
    localStorage.setItem(AUTH_SOURCE_KEY, oldSession.source || "fake-store-api");
    localStorage.removeItem(LEGACY_SESSION_KEY);
    sessionStorage.removeItem(LEGACY_SESSION_KEY);
    return oldSession;
  } catch {
    return null;
  }
};

export const clearSession = () => {
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(USERNAME_KEY);
  localStorage.removeItem(AUTH_SOURCE_KEY);
  localStorage.removeItem(LEGACY_SESSION_KEY);
  sessionStorage.removeItem(LEGACY_SESSION_KEY);
};

export const getToken = () => localStorage.getItem(TOKEN_KEY);
