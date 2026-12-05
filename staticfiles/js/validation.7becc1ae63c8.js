document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll("form").forEach(function (form) {
    form.querySelectorAll("input[type='number']").forEach(function (field) {
      field.addEventListener("input", function () {
        if (field.value !== "" && Number(field.value) < Number(field.min || 0)) {
          field.setCustomValidity("Please enter a value within the allowed range.");
        } else if (field.max && Number(field.value) > Number(field.max)) {
          field.setCustomValidity("Please enter a value within the allowed range.");
        } else {
          field.setCustomValidity("");
        }
      });
    });
    const isbn = form.querySelector("input[name='isbn']");
    if (isbn) {
      isbn.addEventListener("input", function () {
        const value = isbn.value.replace(/[\s-]/g, "");
        isbn.setCustomValidity(/^(\d{10}|\d{13})$/.test(value) ? "" : "Enter a 10-digit or 13-digit ISBN.");
      });
    }
  });
});
