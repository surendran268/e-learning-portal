module.exports = {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  }
}
const csrftoken = document.querySelector('[name=csrf-token]').content;

fetch("/chatbot/", {
  method: "POST",
  headers: {
    "X-CSRFToken": csrftoken,
    "Content-Type": "application/json"
  },
  body: JSON.stringify({ message: userMessage })
})
