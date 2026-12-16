import { login } from "./api.js";
import "./common.js";

const message = document.querySelector("#auth-message");
const showMessage = (text, success = false) => {
  message.textContent = text;
  message.classList.toggle("is-success", success);
};

const readDemoUsers = () => {
  try {
    const users = JSON.parse(localStorage.getItem("shoplyDemoUsers") || "[]");
    return Array.isArray(users) ? users : [];
  } catch {
    return [];
  }
};

const hashPassword = async (password) => {
  if (!globalThis.crypto?.subtle) throw new Error("Secure password hashing is unavailable in this browser context. Open this site via localhost.");
  const bytes = new TextEncoder().encode(password);
  const digest = await crypto.subtle.digest("SHA-256", bytes);
  return Array.from(new Uint8Array(digest), (byte) => byte.toString(16).padStart(2, "0")).join("");
};

const registerForm = document.querySelector("#register-form");
if (registerForm) {
  registerForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    showMessage("");
    if (!registerForm.reportValidity()) return;

    const formData = new FormData(registerForm);
    const username = String(formData.get("username")).trim();
    const email = String(formData.get("email")).trim();
    const password = String(formData.get("password"));
    const confirmation = String(formData.get("confirmPassword"));
    if (password.length < 8) return showMessage("Choose a password with at least 8 characters.");
    if (password !== confirmation) return showMessage("Your passwords do not match.");
    const users = readDemoUsers();
    if (users.some((user) => user.username.toLowerCase() === username.toLowerCase() || user.email.toLowerCase() === email.toLowerCase())) {
      return showMessage("That username or email is already registered in this browser.");
    }

    const button = registerForm.querySelector("button");
    button.disabled = true;
    try {
      users.push({ username, email, passwordHash: await hashPassword(password) });
      localStorage.setItem("shoplyDemoUsers", JSON.stringify(users));
      showMessage("Account created in this browser. You can now sign in.", true);
      registerForm.reset();
    } catch (error) {
      showMessage(error.message || "We couldn't save your account. Please try again.");
    } finally {
      button.disabled = false;
    }
  });
}

const loginForm = document.querySelector("#login-form");
if (loginForm) {
  loginForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    showMessage("");
    if (!loginForm.reportValidity()) return;

    const formData = new FormData(loginForm);
    const username = String(formData.get("username")).trim();
    const password = String(formData.get("password"));
    const button = loginForm.querySelector("button");
    button.disabled = true;
    try {
      let session;
      try {
        session = await login({ username, password });
      } catch (apiError) {
        const demoUser = readDemoUsers().find((user) => user.username.toLowerCase() === username.toLowerCase());
        if (!demoUser || await hashPassword(password) !== demoUser.passwordHash) throw apiError;
        session = { token: `local-demo-${Date.now()}`, username: demoUser.username, source: "local-demo" };
      }
      sessionStorage.setItem("shoplySession", JSON.stringify({
        token: session.token,
        username,
        source: session.source || "fake-store-api"
      }));
      showMessage("You're signed in. Taking you back to the shop…", true);
      window.setTimeout(() => { window.location.href = "../index.html"; }, 800);
    } catch (error) {
      showMessage(error.message || "Those details didn't work. Check them and try again.");
    } finally {
      button.disabled = false;
    }
  });
}
