module.exports = {
  content: [
    "../templates/**/*.html",
    "../templates/**/*.{html,js}",
    "./static_src/**/*.css",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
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
