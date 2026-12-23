import { login } from "./api.js";
import {
  getDemoUsers,
  getSession,
  hasDemoUser,
  saveDemoUsers,
  saveSession
} from "./services/auth-storage.js";
import "./common.js";

const message = document.querySelector("#auth-message");

const showMessage = (text, success = false) => {
  message.textContent = text;
  message.classList.toggle("is-success", success);
};

const getLoginRedirect = () => {
  const nextPage = new URLSearchParams(window.location.search).get("next");
  if (nextPage === "checkout-review") return "./checkout.html?review=1";
  if (nextPage === "checkout") return "./checkout.html";
  return "../index.html";
};

const hashPassword = async (password) => {
  if (!globalThis.crypto?.subtle) {
    throw new Error("Secure password hashing is unavailable in this browser context. Open this site via localhost.");
  }

  const passwordBytes = new TextEncoder().encode(password);
  const passwordHash = await crypto.subtle.digest("SHA-256", passwordBytes);
  return Array.from(new Uint8Array(passwordHash), (byte) => byte.toString(16).padStart(2, "0")).join("");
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

    if (password.length < 8) {
      showMessage("Choose a password with at least 8 characters.");
      return;
    }
    if (password !== confirmation) {
      showMessage("Your passwords do not match.");
      return;
    }

    const users = getDemoUsers();
    if (hasDemoUser(users, username, email)) {
      showMessage("That username or email is already registered in this browser.");
      return;
    }

    const submitButton = registerForm.querySelector("button");
    submitButton.disabled = true;
    try {
      const passwordHash = await hashPassword(password);
      users.push({ username, email, passwordHash });
      saveDemoUsers(users);
      showMessage("Account saved in this browser. Use a Fake Store demo account to sign in.", true);
      registerForm.reset();
    } catch (error) {
      showMessage(error.message || "We couldn't save your account. Please try again.");
    } finally {
      submitButton.disabled = false;
    }
  });
}

const loginForm = document.querySelector("#login-form");
if (loginForm) {
  if (getSession()) {
    window.location.href = getLoginRedirect();
  }

  loginForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    showMessage("");
    if (!loginForm.reportValidity()) return;

    const formData = new FormData(loginForm);
    const username = String(formData.get("username")).trim();
    const password = String(formData.get("password"));
    const submitButton = loginForm.querySelector("button");
    submitButton.disabled = true;

    try {
      const session = await login({ username, password });
      saveSession(session, username);
      showMessage("You're signed in. Taking you back to the shop…", true);
      window.setTimeout(() => {
        window.location.href = getLoginRedirect();
      }, 800);
    } catch (error) {
      const errorMessage = error.status === 401
        ? "Invalid username or password. Please try again."
        : "We couldn't sign you in right now. Please try again.";
      showMessage(errorMessage);
    } finally {
      submitButton.disabled = false;
    }
  });
}
